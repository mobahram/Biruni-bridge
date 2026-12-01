# -*- coding: utf-8 -*-
"""Place Biruni Hospital materials (Dec 2026 slides + physiotherapy video). Idempotent via <!--hm:...--> markers."""
import os,re,html,urllib.parse,sys
sys.path.insert(0,os.path.dirname(__file__))
from hm_text import *
os.chdir(os.path.join(os.path.dirname(__file__),'..'))
E=html.escape
IMG='/assets/img/hospital-slides/'
def wa(text): return 'https://wa.me/905368425597?text='+urllib.parse.quote(text+' (Biruni Bridge)')
def btn(l,text,topic=''): return f'<p class="hm-cta"><a class="btn" data-wa href="{wa(text+(" : "+topic if topic else ""))}">{E(text)}</a></p>'
def fig(src,alt,w,h,cls=''): return f'<figure class="hm-fig{cls}"><img src="{IMG}{src}" alt="{E(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"></figure>'
SIZES={'dbs-less-med':(900,1305),'dbs-procedure-stay':(900,1276),'dbs-movement-disorders':(900,1310),'nova-vita-male':(900,1280),'nova-vita-woman':(900,1194),'executive-checkup-woman':(900,1194),'executive-checkup-man':(900,1194),'bmt-rebuilding-blood':(900,1305),'oncology-therapies-en':(900,1336),'oncology-medical-ar':(900,1280),'oncology-tumor-guided-fr':(900,1328),'oncology-journey-ru':(900,1252),'endoscopic-lumbar-en':(900,1309),'oncology-medical-en':(900,1280),'oncology-medical-fr-wide':(1200,1242)}
def F(k,alt,cls=''): w,h=SIZES[k]; return fig(k+'.webp',alt,w,h,cls)
changed=set()
def put(path,key,block,anchor,before=True):
    s=open(path,encoding='utf-8').read()
    m=re.search(r'<!--hm:%s-->.*?<!--/hm:%s-->'%(key,key),s,re.S)
    blk=f'<!--hm:{key}-->{block}<!--/hm:{key}-->'
    if m:
        s2=s[:m.start()]+blk+s[m.end():]
    else:
        i=s.find(anchor) if isinstance(anchor,str) else anchor(s)
        assert i>=0,(path,key)
        if not before: i+=len(anchor)
        s2=s[:i]+blk+s[i:]
    if s2!=s:
        open(path,'w',encoding='utf-8').write(s2); changed.add(path)
def video(l):
    cap=PHYSIO[l][2]
    return (f'<figure class="vid hm-vid"><div class="vf" style="aspect-ratio:720/1280"><video controls preload="none" playsinline width="720" height="1280" '
            f'data-poster="/media/posters/physiotherapy-rehab.webp" aria-label="{E(cap)}"><source src="/media/physiotherapy-rehab.mp4" type="video/mp4"></video></div>'
            f'<figcaption><b>{E(cap)}</b><span class="ltr">0:19</span></figcaption></figure>')
SPEC='<div class="specblock">'
# 1) physiotherapy video: orthopedics (9) + treatment portfolio rehab section (where it exists)
for l in L9:
    h,p,cap=PHYSIO[l]
    put(f'{l}/medical-centers/orthopedics/index.html','physio',f'<div class="hm"><h2>{E(h)}</h2><p class="lead">{E(p)}</p>{video(l)}</div>',SPEC)
    pf=f'{l}/treatment-portfolio/index.html'
    if os.path.exists(pf):
        def anc(s):
            i=s.find('<section id="physical-medicine-rehabilitation">'); j=s.find('</section>',i); return j
        put(pf,'physio',video(l),anc)
# 2) DBS on neurosurgery (9 languages text; English slides on en)
ALT={'dbs1':'DBS can mean less daily medication','dbs3':'DBS: the procedure and hospital stay','dbs11':'Deep brain stimulation for movement disorders'}
for l in L9:
    h,p1,p2=DBS[l]
    imgs=''
    if l=='en': imgs='<div class="hm-grid">'+F('dbs-movement-disorders',ALT['dbs11'])+F('dbs-procedure-stay',ALT['dbs3'])+F('dbs-less-med',ALT['dbs1'])+'</div>'
    put(f'{l}/medical-centers/neurosurgery/index.html','dbs',f'<div class="hm"><h2>{E(h)}</h2><p>{E(p1)}</p><p>{E(p2)}</p>{imgs}{btn(l,FREE[l],"DBS")}</div>',SPEC)
# 3) Organ transplant (9 languages)
for l in L9:
    t=TX[l]
    rows=''.join(f'<tr><td>{a}</td><td>{E(b)}</td></tr>' for a,b in t[4])
    items=''.join(f'<li>{E(x)}</li>' for x in t[7])
    kit=''.join(f'<li><b>{E(a)}:</b> {E(b)}</li>' for a,b in t[11])
    blk=(f'<div class="hm"><h2>{E(t[0])}</h2><p>{E(t[1])}</p><div class="hm-table"><table class="ptable"><thead><tr><th>{E(t[2])}</th><th>{E(t[3])}</th></tr></thead><tbody>{rows}</tbody></table></div>'
         f'<p>{E(t[5])}</p><h3>{E(t[6])}</h3><ul class="hm-list">{items}</ul><p>{E(t[8])}</p>'
         f'<h2>{E(t[9])}</h2><p>{E(t[10])}</p><ul class="hm-list">{kit}</ul><p>{E(t[12])}</p>{btn(l,t[13])}</div>')
    put(f'{l}/medical-centers/organ-transplant/index.html','tx',blk,SPEC)
# 4) Oncology, language matched slides
ONC={
'en':('Medical oncology at Biruni University Hospital','Chemotherapy, immunotherapy, cancer vaccines and targeted therapy are matched to each cancer and planned around the patient, and are combined with radiotherapy, surgery or hormone therapy when needed.',[('oncology-medical-en','Medical oncology: personalized cancer care'),('oncology-therapies-en','Therapies matched to your cancer')]),
'ar':('الأورام الطبية في مستشفى بيروني الجامعي','العلاج الكيميائي والعلاج المناعي ولقاحات السرطان والعلاجات الموجّهة، يُختار كل منها وفق نوع السرطان وحالة المريض الصحية، ويُخطَّط بما يناسب احتياجاته.',[('oncology-medical-ar','الأورام الطبية: رعاية سرطانية مخصّصة لك')]),
'fr':("Oncologie médicale à l'hôpital universitaire Biruni","Des traitements systémiques comme la chimiothérapie, l'immunothérapie, les vaccins anticancéreux, la thérapie ciblée et l'hormonothérapie, adaptés à chaque cancer grâce aux tests moléculaires et à une réunion de concertation pluridisciplinaire, et administrés dans une unité de jour confortable.",[('oncology-medical-fr-wide','Oncologie médicale : votre parcours de soins'),('oncology-tumor-guided-fr','Le bon médicament, guidé par votre tumeur')]),
'ru':('Лекарственная онкология в университетской больнице Бируни','Каждый этап тщательно спланирован: диагностика и стадирование, молекулярные тесты и консилиум, персональный план, курсы лечения в дневном стационаре, контроль ответа и наблюдение на годы вперёд.',[('oncology-journey-ru','Каждый этап тщательно спланирован')]),
}
for l,(h,p,ims) in ONC.items():
    wide=[F(k,a,' hm-wide') for k,a in ims if k.endswith('wide')]
    tall=[F(k,a) for k,a in ims if not k.endswith('wide')]
    g=''.join(wide)+('<div class="hm-grid">'+''.join(tall)+'</div>' if tall else '')
    put(f'{l}/medical-centers/oncology/index.html','onc',f'<div class="hm"><h2>{E(h)}</h2><p>{E(p)}</p>{g}{btn(l,FREE[l])}</div>',SPEC)
# 4b) Zulola Boboeva patient story video on oncology pages only (9 languages)
def zulola_video(l):
    cap=ZULOLA[l][2]
    return (f'<figure class="vid hm-vid"><div class="vf" style="aspect-ratio:1080/1920"><video controls preload="none" playsinline width="1080" height="1920" '
            f'data-poster="/media/posters/uzbek-face-tumor-poster.webp" aria-label="{E(cap)}"><source src="/media/uzbek-face-tumor-short-scrubbed.mp4" type="video/mp4"></video></div>'
            f'<figcaption><b>{E(cap)}</b><span class="ltr">0:58</span></figcaption></figure>')
for l in L9:
    h,p,cap=ZULOLA[l]
    put(f'{l}/medical-centers/oncology/index.html','zulola',f'<div class="hm"><h2>{E(h)}</h2><p class="lead">{E(p)}</p>{zulola_video(l)}{btn(l,FREE_ZULOLA[l])}</div>',SPEC)
# 5) Bone marrow transplant: en slide 12; ar Trustpilot reviews from the BMT brochure p.11
put('en/medical-centers/bone-marrow-transplant/index.html','bmt','<div class="hm"><h2>Rebuilding healthy blood</h2><p>A transplant replaces diseased or damaged bone marrow with healthy blood forming stem cells, restoring the body\'s ability to make normal blood and immune cells. It is used for leukaemia, lymphoma, multiple myeloma, aplastic anaemia and thalassaemia, with the patient\'s own cells (autologous) or a matched donor (allogeneic).</p><div class="hm-grid hm-one">'+F('bmt-rebuilding-blood','Rebuilding healthy blood: what a bone marrow transplant treats')+'</div>'+btn('en',FREE['en'],'bone marrow transplant')+'</div>',SPEC)
TP=[('امتنان وتقدير','«استجابت بيروني لاستفسارنا فورًا، حتى يوم الأحد، وأبقتنا على اطلاع في كل خطوة. الفريق بأكمله من الاختصاصيين المتفانين ذوي الكفاءة العالية.»','Kalin S.','بلغاريا'),
    ('خدمة متميزة','«كان كل شيء ممتازًا، من التنسيق الأول عبر واتساب إلى التنقلات من المطار والرعاية في المستشفى. كان الجميع لطفاء للغاية وعلى قدر كبير من المعرفة.»','Alegra H.','الولايات المتحدة'),
    ('خدمة طبية بتقييم <span class="ltr">A++</span>','«رافقني مترجم في كل مرحلة، مما سهّل التواصل كثيرًا، وتوفرت حافلة وسيارة لتوصيلي إلى جميع مواعيدي. <span class="ltr">A++</span>.»','Marcus M.','الولايات المتحدة')]
stars='<span class="tp-stars" aria-label="5/5">★★★★★</span>'
cards=''.join(f'<blockquote class="tp-card">{stars}<h3>{t}</h3><p>{q}</p><footer><b class="ltr">{n}</b>، {c}</footer></blockquote>' for t,q,n,c in TP)
put('ar/medical-centers/bone-marrow-transplant/index.html','tp',f'<div class="hm"><h2>آراء المرضى على Trustpilot</h2><p>تقييم «ممتاز» على Trustpilot، كما ورد في كتيّب مركز زراعة نخاع العظم بمستشفى بيروني.</p><div class="tp-grid">{cards}</div></div>',SPEC)
# 6) Check-up (en slides)
def ck(s):
    i=s.find('<table class="ptable">'); return s.rfind('<section',0,i)
put('en/check-up/index.html','ck','<section class="s"><div class="wrap"><h2>Nova Vita and Executive programs at Biruni</h2><p class="lead">Both programs are run by expert doctors at a university hospital, with full support for international patients. Nova Vita is a comprehensive, noninvasive screening of metabolism, vitamins, hormones, heart and cancer markers in one to two comfortable days.</p><div class="hm-grid hm-four">'+F('nova-vita-male','Nova Vita male check-up')+F('nova-vita-woman','Nova Vita check-up at Biruni')+F('executive-checkup-man','Executive check-up at Biruni, men')+F('executive-checkup-woman','Executive check-up at Biruni, women')+'</div></div></section>',ck)
# 7) Endoscopic disc surgery cost page (en)
put('en/cost-of-treatment/endoscopic-disc-surgery/index.html','endo','<div class="wrap hm"><h2>A minimally invasive approach to lumbar disc herniation</h2><p>Endoscopic spine surgery means less pain, a smaller scar and faster recovery. Send your MRI to the Biruni team for a free assessment.</p><div class="hm-grid hm-one">'+F('endoscopic-lumbar-en','Endoscopic spine surgery for lumbar disc herniation')+'</div><p class="hm-cta"><a class="btn" data-wa href="'+wa('Send your MRI for a free assessment : endoscopic disc surgery')+'">Send your MRI for a free assessment</a></p></div>','<section class="faq"')
# dates on medical pages that carry the last-updated date
for p in sorted(changed):
    l=p.split('/')[0]; s=open(p,encoding='utf-8').read()
    s2=re.sub(r'<time datetime="2026-1[01]-\d\d">[^<]*</time>',f'<time datetime="2026-12-01">{DATE[l]}</time>',s,count=1)
    s2=re.sub(r'"dateModified":\s?"2026-1[01]-\d\d"','"dateModified":"2026-12-01"',s2)
    if s2!=s: open(p,'w',encoding='utf-8').write(s2)
# sitemap lastmod
sm=open('sitemap.xml',encoding='utf-8').read()
for p in changed:
    u='https://birunibridge.com/'+p[:-len('index.html')]
    sm=re.sub(r'(<loc>%s</loc>\s*<lastmod>)[^<]*'%re.escape(u),r'\g<1>2026-12-01',sm)
open('sitemap.xml','w',encoding='utf-8').write(sm)
print(len(changed),'pages'); print('\n'.join(sorted(changed)))
