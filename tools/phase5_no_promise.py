"""Phase 5: remove every treatment result promise, no promise, guarantee and no guarantee wording
(Mohamed, 1 December 2026). Run LAST, after the src build and tools/phase2_violations.py.
Idempotent. Usage: python3 tools/phase5_no_promise.py          (apply)
                   python3 tools/phase5_no_promise.py --check  (report only)
Deletes the clause; where a bullet loses its whole sentence it ends with the standing line
(every step is carried out scientifically according to what the treating doctor requests).
Payment guarantee (garantia de pago) and ordinary 'ensure' logistics wording are not touched.
"""
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import re,glob,sys,collections
ZW='\u200c'
def mk(old):
    o=old.replace(ZW,'')
    return re.compile(''.join(re.escape(ch)+ZW+'?' for ch in o))
STAND={
'en':"Every step is carried out scientifically according to what the treating doctor requests.",
'ar':"وننفّذ كل خطوة بطريقة علمية وفق ما يطلبه الطبيب.",
'fr':"Chaque étape est réalisée de manière scientifique selon ce que demande le médecin traitant.",
'es':"Cada paso se realiza de forma científica según lo que indique el médico tratante.",
'pt':"Cada etapa é realizada de forma científica conforme o que o médico responsável solicitar.",
'ru':"Каждый этап выполняется научным методом в соответствии с тем, что назначает лечащий врач.",
'tr':"Her adım, tedavi eden hekimin istediği doğrultusunda bilimsel olarak yürütülür.",
'fa':"هر گام به شیوهٔ علمی و مطابق خواستهٔ پزشک معالج انجام می‌شود.",
'ur':"ہر قدم سائنسی طریقے سے اور علاج کرنے والے ڈاکٹر کی ہدایت کے مطابق اٹھایا جاتا ہے۔",
}
R={ # lang: list of (old,new)
'en':[
("No promise of cure: results vary and treatment carries serious risks, explained by the physician before any decision.","Treatment carries serious risks, explained by the physician before any decision. "+STAND['en']),
("A cure cannot be promised. ",""),
(" A general summary, with no treatment promises."," A general summary."),
(" No result is promised.",""),
("We do not promise any specific outcome. ",""),
],
'ar':[
("لا نعد بالشفاء: النتائج تختلف، وللعلاج مخاطر جدية يشرحها الطبيب قبل أي قرار.","للعلاج مخاطر جدية يشرحها الطبيب قبل أي قرار، "+STAND['ar']),
("لا يمكن الوعد بالشفاء. ",""),
(" ملخص عام بلا وعود علاجية."," ملخص عام."),
(" لا يُوعد بنتيجة.",""),
("، ولا نعد بنتيجة بعينها.","."),
],
'fr':[
("Aucune promesse de guérison : les résultats varient et le traitement comporte des risques graves, expliqués par le médecin avant toute décision.","Le traitement comporte des risques graves, expliqués par le médecin avant toute décision. "+STAND['fr']),
("Une guérison ne peut pas être promise. ",""),
(" Sans prix ni promesse de résultat."," Sans prix."),
(" Résumé général, sans promesse de traitement."," Résumé général."),
(" Aucun résultat n'est promis.",""),
("Nous ne promettons aucun résultat précis. ",""),
],
'es':[
("No prometemos curación: los resultados varían y el tratamiento conlleva riesgos graves que el médico explica antes de cualquier decisión.","El tratamiento conlleva riesgos graves que el médico explica antes de cualquier decisión. "+STAND['es']),
("No se puede prometer una curación. ",""),
(" Sin precios ni promesa de resultado."," Sin precios."),
(" Resumen general, sin promesas de tratamiento."," Resumen general."),
(" No se promete un resultado.",""),
("No prometemos ningún resultado concreto. ",""),
],
'pt':[
("Sem promessa de cura: os resultados variam e o tratamento traz riscos graves, explicados pelo médico antes de qualquer decisão.","O tratamento traz riscos graves, explicados pelo médico antes de qualquer decisão. "+STAND['pt']),
("Não é possível prometer a cura. ",""),
("Não se pode prometer uma cura. ",""),
("Não é possível prometer uma cura. ",""),
(" Sem promessa de resultado.",""),
(" Sem preço publicado e sem promessa de resultado."," Sem preço publicado."),
(" Não há promessa de resultado.",""),
(" Nenhum resultado é prometido.",""),
("Não é diagnóstico e não há promessa de resultado.","Não é diagnóstico."),
("Não prometemos um resultado específico. ",""),
(" A análise à distância não garante a elegibilidade, a disponibilidade do tratamento nem um resultado concreto.",""),
],
'ru':[
("Мы не обещаем излечения: результаты различаются, а лечение связано с серьёзными рисками, которые врач объясняет до любого решения.","Лечение связано с серьёзными рисками, которые врач объясняет до любого решения. "+STAND['ru']),
("Излечение нельзя обещать. ",""),
("Излечение обещать нельзя. ",""),
(" Без цен и без обещания результата."," Без цен."),
(" Общий обзор без обещаний лечения."," Общий обзор."),
(" Результат не обещают.",""),
("Мы не обещаем конкретный результат. ",""),
],
'tr':[
("İyileşme sözü yoktur: sonuçlar değişir ve tedavi, herhangi bir karardan önce hekimin açıkladığı ciddi riskler taşır.","Tedavi, herhangi bir karardan önce hekimin açıkladığı ciddi riskler taşır. "+STAND['tr']),
("İyileşme sözü verilemez. ",""),
("Kür vaat edilemez. ",""),
("İyileşme vaat edilemez. ",""),
(" Sonuç sözü verilmez.",""),
(" Tedavi vaadi içermeyen genel bir özet."," Genel bir özet."),
(" Bir sonuç vaat edilmez.",""),
("Belirli bir sonuç vaat etmeyiz. ",""),
("; ödeme sözü vermeyiz.","."),
(" Ödeme sözü vermeyiz.",""),
],
'fa':[
("هیچ وعدهٔ درمان قطعی نمی‌دهیم: نتایج متفاوت است و درمان خطرات جدی دارد که پزشک پیش از هر تصمیمی توضیح می‌دهد.","درمان خطرات جدی دارد که پزشک پیش از هر تصمیمی توضیح می‌دهد. "+STAND['fa']),
("نمی‌توان وعدهٔ درمان قطعی داد. ",""),
("درمان قطعی را نمی‌توان وعده داد. ",""),
("درمان کامل را نمی‌توان وعده داد. ",""),
(" بدون قیمت و بدون وعدهٔ نتیجه."," بدون قیمت."),
(" خلاصهٔ عمومی، بدون وعدهٔ درمان."," خلاصهٔ عمومی."),
(" نتیجه‌ای وعده داده نمی‌شود.",""),
("ما وعدهٔ نتیجهٔ مشخصی نمی‌دهیم. ",""),
],
'ur':[
("شفا کا کوئی وعدہ نہیں: نتائج مختلف ہوتے ہیں اور علاج کے سنگین خطرات ہیں، جو ڈاکٹر کسی بھی فیصلے سے پہلے سمجھاتا ہے۔","علاج کے سنگین خطرات ہیں، جو ڈاکٹر کسی بھی فیصلے سے پہلے سمجھاتا ہے۔ "+STAND['ur']),
("شفا کا وعدہ نہیں اور نتیجہ یقینی نہیں: انجام ہر شخص میں مختلف ہوتا ہے۔",STAND['ur']),
("شفا کا وعدہ نہیں کیا جا سکتا۔ ",""),
(" بغیر قیمت اور بغیر نتیجے کے وعدے۔"," بغیر قیمت۔"),
(" عمومی خلاصہ، علاج کے وعدوں کے بغیر۔"," عمومی خلاصہ۔"),
(" کسی نتیجے کا وعدہ نہیں کیا جاتا۔",""),
("ہم کسی مخصوص نتیجے کا وعدہ نہیں کرتے۔ ",""),
("کسی وعدے سے پہلے","کسی فیصلے سے پہلے"),
]}
apply='--check' not in sys.argv
tot=collections.Counter(); files=collections.Counter()
for l,pairs in R.items():
    pr=[(mk(o),n,o) for o,n in pairs]
    for f in glob.glob(l+'/**/*.html',recursive=True):
        s=open(f,encoding='utf-8').read(); o0=s
        for rx,n,o in pr:
            s,k=rx.subn(lambda m:n,s)
            if k: tot[(l,o[:40])]+=k; files[(l,o[:40])]+=1
        if apply and s!=o0: open(f,'w',encoding='utf-8').write(s)
for k,v in sorted(tot.items()): print(v,files[k],k)
