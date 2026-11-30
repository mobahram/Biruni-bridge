/* Biruni Bridge cost pages: count-up and row entrance. Final figures stay in the HTML. */
(function () {
  "use strict";

  var DURATION = 900;
  var NUM_RE = /\d{1,3}(?:,\d{3})*(?:\.\d+)?/g;
  var PRICE_SEL = ".pc-price, .pc-sval, .pc-equiv, .pc-table td, .pc-card p";
  var ROW_SEL = ".pc-row, .pc-card, .pc-summary, .pc-table tbody tr";
  var reduce = false;
  try {
    reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  } catch (e) {}

  var shot = "";
  try {
    if (location.hostname === "127.0.0.1" || location.hostname === "localhost") {
      shot = new URLSearchParams(location.search).get("pcShot") || "";
    }
  } catch (e) {}

  function easeOutCubic(t) {
    return 1 - Math.pow(1 - t, 3);
  }

  function formatNumber(value, decimals) {
    var parts = value.toFixed(decimals).split(".");
    parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, ",");
    return decimals ? parts.join(".") : parts[0];
  }

  function parseNumber(str) {
    var dot = str.indexOf(".");
    var decimals = dot >= 0 ? str.length - dot - 1 : 0;
    return { value: parseFloat(str.replace(/,/g, "")), decimals: decimals };
  }

  function collectTextNodes(root) {
    var skipEquiv = !root.classList.contains("pc-equiv");
    var nodes = [];
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: function (node) {
        var p = node.parentNode;
        while (p && p !== root) {
          if (p.nodeType === 1) {
            if (p.classList.contains("pc-count")) return NodeFilter.FILTER_REJECT;
            if (skipEquiv && p.classList.contains("pc-equiv")) return NodeFilter.FILTER_REJECT;
          }
          p = p.parentNode;
        }
        if (!node.nodeValue) return NodeFilter.FILTER_REJECT;
        NUM_RE.lastIndex = 0;
        if (!NUM_RE.test(node.nodeValue)) {
          NUM_RE.lastIndex = 0;
          return NodeFilter.FILTER_REJECT;
        }
        NUM_RE.lastIndex = 0;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    var n;
    while ((n = walker.nextNode())) nodes.push(n);
    return nodes;
  }

  function wrapTextNode(textNode) {
    var text = textNode.nodeValue;
    NUM_RE.lastIndex = 0;
    var frag = document.createDocumentFragment();
    var last = 0;
    var m;
    while ((m = NUM_RE.exec(text))) {
      if (m.index > last) frag.appendChild(document.createTextNode(text.slice(last, m.index)));
      var parsed = parseNumber(m[0]);
      if (!isFinite(parsed.value)) {
        frag.appendChild(document.createTextNode(m[0]));
        last = m.index + m[0].length;
        continue;
      }
      var span = document.createElement("span");
      span.className = "pc-count";
      var sizer = document.createElement("span");
      sizer.className = "pc-count-sizer";
      sizer.setAttribute("aria-hidden", "true");
      sizer.textContent = m[0];
      var live = document.createElement("span");
      live.className = "pc-count-live";
      live.textContent = m[0];
      live.setAttribute("data-pc-to", String(parsed.value));
      live.setAttribute("data-pc-decimals", String(parsed.decimals));
      span.appendChild(sizer);
      span.appendChild(live);
      frag.appendChild(span);
      last = m.index + m[0].length;
    }
    if (last < text.length) frag.appendChild(document.createTextNode(text.slice(last)));
    textNode.parentNode.replaceChild(frag, textNode);
  }

  function setLives(root, progress) {
    var lives = root.querySelectorAll(".pc-count-live");
    for (var i = 0; i < lives.length; i++) {
      var live = lives[i];
      var to = parseFloat(live.getAttribute("data-pc-to"));
      var d = parseInt(live.getAttribute("data-pc-decimals"), 10) || 0;
      if (!isFinite(to)) continue;
      var current = progress >= 1 ? to : to * progress;
      if (d === 0 && progress < 1) current = Math.round(current);
      live.textContent = formatNumber(progress >= 1 ? to : current, d);
    }
    return lives;
  }

  function animateLives(root, delay) {
    var lives = root.querySelectorAll(".pc-count-live");
    if (!lives.length) return;
    var startAt = performance.now() + (delay || 0);
    function frame(now) {
      if (now < startAt) {
        requestAnimationFrame(frame);
        return;
      }
      var t = Math.min(1, (now - startAt) / DURATION);
      setLives(root, easeOutCubic(t));
      if (t < 1) requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }

  function init() {
    var roots = document.querySelectorAll(PRICE_SEL);
    for (var i = 0; i < roots.length; i++) {
      collectTextNodes(roots[i]).forEach(wrapTextNode);
    }

    var rows = Array.prototype.slice.call(document.querySelectorAll(ROW_SEL));
    if (!rows.length) return;

    if (reduce) {
      rows.forEach(function (row) { row.classList.add("is-in"); });
      return;
    }

    if (shot === "mid" || shot === "final") {
      rows.forEach(function (row, idx) {
        setLives(row, shot === "mid" ? 0.45 : 1);
        row.style.transitionDelay = Math.min(idx, 8) * 70 + "ms";
        row.classList.add("is-in");
      });
      return;
    }

    rows.forEach(function (row) { setLives(row, 0); });

    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var row = entry.target;
        io.unobserve(row);
        if (row.classList.contains("is-in")) return;
        var siblings = [];
        if (row.parentElement) {
          siblings = Array.prototype.slice.call(row.parentElement.children).filter(function (el) {
            return el.matches && el.matches(ROW_SEL);
          });
        }
        var idx = Math.max(0, siblings.indexOf(row));
        var delay = Math.min(idx, 8) * 70;
        row.style.transitionDelay = delay + "ms";
        row.classList.add("is-in");
        animateLives(row, delay);
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -6% 0px" });

    rows.forEach(function (row) { io.observe(row); });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
