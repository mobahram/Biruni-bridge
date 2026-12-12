#!/usr/bin/env python3
"""SEO audit checker for the Biruni Bridge static site (Ahrefs audit 2026-12-12).
Usage: python3 tools/seo_audit_check.py [--vocab PATH] [--json]
Checks hreflang, JSON-LD (parse + schema.org vocabulary + required fields), meta description length,
internal links that hit a redirect, and AI bot policy (robots.txt vs meta robots)."""
import json, os, re, sys, glob, html
from collections import defaultdict, Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://birunibridge.com"
LANGS = ["ar","en","ru","es","fr","ur","fa","tr","pt"]
CODE_RE = re.compile(r"^(x-default|[a-z]{2,3}(-([A-Z]{2}|[0-9]{3}|[A-Z][a-z]{3}))?)$")
SKIP_DIRS = ("unavailable/",)

def pages():
    out = {}
    for f in glob.glob(os.path.join(ROOT, "**/*.html"), recursive=True):
        rel = os.path.relpath(f, ROOT).replace(os.sep, "/")
        if rel.startswith(("node_modules/", ".git/")) or rel.startswith(SKIP_DIRS): continue
        if rel.endswith("index.html"): url = "/" + rel[:-10]
        else: url = "/" + rel
        out[url] = f
    return out

def attrs(tag):
    return {k.lower(): html.unescape(v) for k, v in re.findall(r'([\w:-]+)="([^"]*)"', tag)}

def load_vocab(path):
    if not path or not os.path.exists(path): return None
    g = json.load(open(path))["@graph"]
    types, props, sub = set(), {}, defaultdict(set)
    enum_members = set()
    for n in g:
        t = n.get("@type"); t = t if isinstance(t, list) else [t]
        nid = n["@id"].replace("schema:", "")
        if "rdfs:Class" in t:
            types.add(nid)
            for s in (n.get("rdfs:subClassOf") or []) if isinstance(n.get("rdfs:subClassOf"), list) else [n.get("rdfs:subClassOf")] if n.get("rdfs:subClassOf") else []:
                sub[nid].add(s["@id"].replace("schema:", ""))
        if "rdf:Property" in t:
            dom = n.get("schema:domainIncludes") or []
            dom = dom if isinstance(dom, list) else [dom]
            props[nid] = {d["@id"].replace("schema:", "") for d in dom}
        for x in t:
            if x and x.startswith("schema:") and x not in ("schema:DataType",):
                enum_members.add(nid); types.add(nid) if False else None
    def ancestors(t, seen=None):
        seen = seen or set()
        for s in sub.get(t, ()):
            if s not in seen: seen.add(s); ancestors(s, seen)
        return seen | {t}
    return types, props, ancestors

REQUIRED = {
    "Article": ["headline", "datePublished", "author", "image"],
    "BlogPosting": ["headline", "datePublished", "author", "image"],
    "MedicalScholarlyArticle": ["headline", "datePublished", "author", "image"],
    "FAQPage": ["mainEntity"],
    "Question": ["name", "acceptedAnswer"],
    "Answer": ["text"],
    "BreadcrumbList": ["itemListElement"],
    "ListItem": ["position", "name"],
    "Organization": ["name"], "MedicalOrganization": ["name"], "Hospital": ["name"],
    "Product": ["name"],
    "HowTo": ["name", "step"],
}

def walk(node, fn, path="$"):
    if isinstance(node, dict):
        fn(node, path)
        for k, v in node.items(): walk(v, fn, path + "." + k)
    elif isinstance(node, list):
        for i, v in enumerate(node): walk(v, fn, f"{path}[{i}]")

def main():
    vocab_path = None
    if "--vocab" in sys.argv: vocab_path = sys.argv[sys.argv.index("--vocab") + 1]
    vocab = load_vocab(vocab_path)
    P = pages()
    redirects = parse_redirects()
    issues = defaultdict(set); detail = defaultdict(list)
    hl = {}
    canon = {}
    for url, f in P.items():
        s = open(f, encoding="utf-8").read()
        head = s.split("</head>")[0]
        noindex = bool(re.search(r'<meta[^>]+name="robots"[^>]+noindex', head))
        links = [attrs(t) for t in re.findall(r"<link\b[^>]*>", head)]
        alts = [(a.get("hreflang"), a.get("href")) for a in links if a.get("rel") == "alternate" and "hreflang" in a]
        c = [a.get("href") for a in links if a.get("rel") == "canonical"]
        canon[url] = c[0] if c else None
        hl[url] = alts
        if noindex: issues["noindex_page"].add(url)
        # meta robots AI directives
        for m in re.findall(r'<meta[^>]+name="(GPTBot|CCBot|Google-Extended|ClaudeBot|robots)"[^>]+content="([^"]*)"', head, re.I):
            if re.search(r"noai|noimageai", m[1], re.I): issues["meta_noai"].add(url)
        # description
        d = [attrs(t).get("content", "") for t in re.findall(r"<meta\b[^>]*>", head) if attrs(t).get("name") == "description"]
        if not noindex and not url.endswith("404.html"):
            if not d: issues["meta_desc_missing"].add(url); detail["meta_desc_missing"].append(url)
            else:
                L = len(html.unescape(d[0]))
                if L < 110: issues["meta_desc_short(<110)"].add(url); detail["meta_desc_short(<110)"].append((url, L))
                elif L > 160: issues["meta_desc_long(>160)"].add(url)
        # JSON-LD
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)<\/script>', s, re.S)
        types_on_page = set()
        for b in blocks:
            try: data = json.loads(b)
            except Exception as e:
                issues["jsonld_parse_error"].add(url); detail["jsonld_parse_error"].append((url, str(e)[:80])); continue
            def chk(n, path):
                t = n.get("@type")
                if not t: return
                ts = t if isinstance(t, list) else [t]
                for ty in ts:
                    types_on_page.add(ty)
                    for r in REQUIRED.get(ty, []):
                        if r not in n and not (r == "name" and ty == "ListItem" and "item" in n and isinstance(n["item"], dict)):
                            issues["jsonld_missing_required"].add(url); detail["jsonld_missing_required"].append((url, ty, r))
                    if vocab:
                        vt, vp, anc = vocab
                        if ty not in vt:
                            issues["schema_unknown_type"].add(url); detail["schema_unknown_type"].append((url, ty)); continue
                if vocab:
                    vt, vp, anc = vocab
                    allanc = set()
                    for ty in ts: allanc |= anc(ty)
                    for k in n:
                        if k.startswith("@"): continue
                        if k not in vp:
                            issues["schema_unknown_property"].add(url); detail["schema_unknown_property"].append((url, "/".join(ts), k)); continue
                        if vp[k] and not (vp[k] & allanc):
                            issues["schema_property_wrong_type"].add(url); detail["schema_property_wrong_type"].append((url, "/".join(ts), k))
            walk(data, chk)
        og = re.search(r'<meta property="og:type" content="article"', head)
        if og and not noindex and not (types_on_page & {"Article", "BlogPosting", "NewsArticle", "MedicalScholarlyArticle", "Report"}):
            issues["article_without_Article_schema"].add(url)
        # internal links to redirects
        body = s
        for href in re.findall(r'<a\b[^>]*\shref="([^"#?]*)[^"]*"', body):
            h = href
            if h.startswith(SITE): h = h[len(SITE):] or "/"
            if not h.startswith("/") or h.startswith("//"): continue
            if re.search(r"\.[a-z0-9]{2,4}$", h, re.I) and not h.endswith(".html"): continue
            r = redirect_for(h, P, redirects)
            if r: issues["link_to_redirect"].add(url); detail["link_to_redirect"].append((url, h, r))
    # hreflang analysis
    for url, alts in hl.items():
        if url.endswith("404.html") or url in issues["noindex_page"]: continue
        if not alts: issues["hreflang_missing"].add(url); continue
        codes = Counter(c for c, _ in alts)
        hrefs = Counter(h for _, h in alts if True)
        nonx = Counter(h for c, h in alts if c != "x-default")
        if any(v > 1 for v in codes.values()): issues["hreflang_duplicate_code"].add(url)
        if any(v > 1 for v in nonx.values()): issues["hreflang_url_for_multiple_langs"].add(url)
        for c, h in alts:
            if not CODE_RE.match(c or ""): issues["hreflang_invalid_code"].add(url); detail["hreflang_invalid_code"].append((url, c))
            p = h[len(SITE):] if h.startswith(SITE) else None
            if p is None or p not in P: issues["hreflang_target_missing"].add(url); detail["hreflang_target_missing"].append((url, h)); continue
            if canon.get(p) and canon[p] != h: issues["hreflang_target_not_canonical"].add(url)
            back = [x for _, x in hl.get(p, [])]
            if SITE + url not in back: issues["hreflang_not_reciprocal"].add(url); detail["hreflang_not_reciprocal"].append((url, h))
        if SITE + url not in [h for c, h in alts if c != "x-default"]: issues["hreflang_no_self"].add(url)
        if "x-default" not in codes: issues["hreflang_no_x_default"].add(url)
        if canon.get(url) != SITE + url: issues["canonical_not_self"].add(url)
    # robots.txt AI policy
    rb = open(os.path.join(ROOT, "robots.txt")).read()
    blocked = []
    for grp in re.split(r"\n\s*\n", rb):
        uas = re.findall(r"User-agent:\s*(\S+)", grp, re.I)
        if re.search(r"^Disallow:\s*/\s*$", grp, re.M): blocked += uas
    if blocked: issues["robots_blocks_bots:" + ",".join(blocked)].add("/robots.txt")
    nt = open(os.path.join(ROOT, "netlify.toml")).read()
    summary = {k: len(v) for k, v in sorted(issues.items())}
    summary["_pages_checked"] = len(P)
    print(json.dumps(summary, indent=1, ensure_ascii=False))
    if "--detail" in sys.argv:
        k = sys.argv[sys.argv.index("--detail") + 1]
        for x in detail[k][:int(os.environ.get("N", "40"))]: print(x)

def parse_redirects():
    nt = open(os.path.join(ROOT, "netlify.toml")).read()
    out = []
    for blk in re.findall(r"\[\[redirects\]\](.*?)(?=\n\[\[|\n\[|\Z)", nt, re.S):
        fr = re.search(r'from\s*=\s*"([^"]+)"', blk); to = re.search(r'to\s*=\s*"([^"]+)"', blk)
        st = re.search(r"status\s*=\s*(\d+)", blk)
        if "conditions" in blk and "Language" not in blk: continue
        if fr and to and st and st.group(1) in ("301", "302", "307", "308") and fr.group(1).startswith("/"):
            out.append((fr.group(1), to.group(1), st.group(1)))
    return out

def redirect_for(h, P, redirects):
    for fr, to, st in redirects:
        if fr == h or (fr.endswith("/*") and h.startswith(fr[:-1])) or (fr.endswith("*") and h.startswith(fr[:-1])):
            return f"{st} -> {to}"
    if h in P: return None
    if not h.endswith("/") and (h + "/") in P: return "301 -> " + h + "/ (trailing slash)"
    if h.endswith("/index.html") and h[:-10] in P: return None
    return "404"

if __name__ == "__main__": main()
