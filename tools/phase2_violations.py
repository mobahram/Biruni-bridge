"""Phase 2 follow up: clean live rule violations. Idempotent.
1. Hospital website (birunihospital.com, birunihastanesi.com.tr) out of sources and schema.
2. Guarantee wording rephrased in all 9 languages.
3. Medical disclaimer box removed from patient-journey, contact and embryo-freezing.
4. treatment-portfolio: hospital node gets its own @id (Biruni Bridge stays the organization), Arabic intro fixed.
"""
import re, json, glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
LANGS = ['ar', 'en', 'ru', 'fr', 'fa', 'ur', 'es', 'tr', 'pt']
HOSP = re.compile(r'https?://(?:www\.)?biruni(?:hospital\.com|hastanesi\.com\.tr)[^"]*')
changed = set()

def rw(f, fn):
    s = open(f, encoding='utf-8').read(); n = fn(s)
    if n != s:
        open(f, 'w', encoding='utf-8').write(n); changed.add(f)

# 1a. embryo-freezing: drop hospital sources, renumber the rest
DIG = {'fa': '۰۱۲۳۴۵۶۷۸۹'}
def num(l, n):
    d = DIG.get(l); return ''.join(d[int(c)] for c in str(n)) if d else str(n)
def embryo(l):
    def fn(s):
        lis = re.findall(r'<li id="src(\d+)"><a href="([^"]*)"', s)
        drop = [int(i) for i, u in lis if HOSP.match(u)]
        if not drop: return s
        keep = [int(i) for i, u in lis if int(i) not in drop]
        mp = {o: k + 1 for k, o in enumerate(keep)}
        for i in drop:
            s = re.sub(r'<li id="src%d">.*?</li>' % i, '', s, count=1, flags=re.S)
            s = re.sub(r'\s?<a href="#src%d">\[[^\]<]*\]</a>' % i, '', s)
        s = re.sub(r'<li id="src(\d+)">', lambda m: '<li id="s__%d">' % mp[int(m.group(1))], s)
        s = re.sub(r'<a href="#src(\d+)">\[[^\]<]*\]</a>', lambda m: '<a href="#s__%d">[%s]</a>' % (mp[int(m.group(1))], num(l, mp[int(m.group(1))])), s)
        s = s.replace('id="s__', 'id="src').replace('href="#s__', 'href="#src')
        # schema citations
        s = re.sub(r',?\{"@type":"CreativeWork","name":"[^"]*","url":"https?://(?:www\.)?biruni(?:hospital\.com|hastanesi\.com\.tr)[^"]*"\}', '', s)
        s = s.replace('"citation":[,', '"citation":[')
        return s
    rw(f'{l}/news/embryo-freezing/index.html', fn)

# 1b. surgical-oncology physician schema: no hospital url / sameAs
def surg(s):
    s = s.replace(',"url":"https://www.birunihastanesi.com.tr/"', '')
    s = re.sub(r',"sameAs":\["https://www\.birunihastanesi\.com\.tr/[^"]*"\]', '', s)
    return s

# 2. guarantee wording: (old, new) per exact text
G = {
 'ar': [
  ('ولا يمكن ضمان نتيجة بعينها.', 'ويشرح الفريق قبل الزراعة ما ينطبق منها على حالتك.'),
  ('ليس كل مريض مرشحًا، ولا يمكن ضمان أي نتيجة.', 'ليس كل مريض مرشحًا، ويشرح الفريق النتائج المتوقعة في حالتك.'),
  ('بعد خطاب ضمان الدفع.', 'بعد صدور موافقة الدفع.'),
  ('<h4>خطاب ضمان الدفع</h4>', '<h4>موافقة الدفع</h4>'),
  ('نتائج أي علاج تختلف من مريض لآخر، ولا نعد بأي نتيجة ولا نضمنها.', 'نتائج أي علاج تختلف من مريض لآخر، ولا نعد بنتيجة بعينها.'),
  ('والمراجعة عن بُعد لا تضمن الأهلية أو إتاحة العلاج أو نتيجة معيّنة، وسيوضح', 'ويحدّد الفريق المعالج الأهلية وإتاحة العلاج بعد هذه المراجعة، وسيوضح'),
  ('لا نعد بالشفاء ولا نضمن أي نتيجة: النتائج تختلف من مريض لآخر.', 'يشرح الفريق الطبي لكل مريض النتائج المتوقعة في حالته بعد مراجعة ملفه.'),
  ('يُستخدم ضمن مسار علاجي مدروس، والنتائج تختلف من مريض لآخر، ولا يمكن ضمان نتائجه مسبقًا.', 'يُستخدم ضمن مسار علاجي مدروس، ويشرح الفريق النتائج المتوقعة لكل مريض.'),
  ('بعد تقييم طبي يضمن سلامته.', 'بعد تقييم طبي يتأكد من سلامته.'),
  ('، لكن النجاح ليس مضمونًا أبدًا', ''),
 ],
 'en': [
  ('No specific outcome can be guaranteed.', 'The team explains which of these apply to your case before the transplant.'),
  ('not every patient is a candidate and no result can be guaranteed.', 'not every patient is a candidate, and the team explains the expected results for your case.'),
  ('after a guarantee of payment.', 'after payment approval.'),
  ('<h4>Guarantee of payment</h4>', '<h4>Payment approval</h4>'),
  ('We do not promise or guarantee any outcome.', 'We do not promise any specific outcome.'),
  ('Remote review does not guarantee eligibility, treatment availability, or a particular outcome.', 'The treating team confirms eligibility and treatment availability after this review.'),
  ('No promise of cure and no guaranteed result: outcomes vary from patient to patient.', 'The medical team explains the expected results to each patient after reviewing the file.'),
  ('It is used within a planned treatment pathway, results vary from patient to patient, and it is not a guaranteed cure.', 'It is used within a planned treatment pathway, and the team explains the expected results for each patient.'),
 ],
 'es': [
  ('No puede garantizarse ningún resultado concreto.', 'El equipo explica antes del trasplante cuáles se aplican a su caso.'),
  ('pero los resultados varían entre pacientes y no puede garantizarse ninguno.', 'y los resultados varían entre pacientes.'),
  ('y sus resultados no pueden garantizarse de antemano: el equipo', ': el equipo'),
  ('no todo paciente es candidato y no se puede garantizar un resultado.', 'no todo paciente es candidato, y el equipo explica los resultados esperados en su caso.'),
  ('No prometemos ni garantizamos ningún resultado.', 'No prometemos ningún resultado concreto.'),
  ('La revisión a distancia no garantiza la idoneidad, la disponibilidad del tratamiento ni un resultado concreto.', 'El equipo tratante confirma la idoneidad y la disponibilidad del tratamiento tras esta revisión.'),
  ('No hay promesa de curación ni resultado garantizado: el desenlace varía de una persona a otra.', 'El equipo médico explica a cada paciente los resultados esperados tras revisar su expediente.'),
  ('los resultados varían de un paciente a otro y no es una curación garantizada.', 'y el equipo explica los resultados esperados para cada paciente.'),
  ('estudiado; y el equipo explica', 'estudiado, y el equipo explica'),
  ('tras una valoración médica que garantiza su seguridad.', 'tras una valoración médica que confirma su seguridad.'),
 ],
 'fa': [
  ('هیچ نتیجه مشخصی قابل تضمین نیست.', 'تیم پیش از پیوند توضیح می\u200cدهد کدام\u200cیک در مورد شما صدق می\u200cکند.'),
  ('اما نتایج در هر بیمار متفاوت است و هیچ نتیجه\u200cای تضمین نمی\u200cشود.', 'و نتایج در هر بیمار متفاوت است.'),
  ('و نتیجهٔ آن را نمی\u200cتوان از پیش تضمین کرد: تیم', ': تیم'),
  ('هر بیماری نامزد نیست و نتیجه\u200cای تضمین نمی\u200cشود.', 'هر بیماری نامزد نیست و تیم نتایج مورد انتظار در مورد شما را توضیح می\u200cدهد.'),
  ('پس از ضمانت پرداخت صورتحساب', 'پس از تأیید پرداخت صورتحساب'),
  ('>ضمانت پرداخت<', '>تأیید پرداخت<'),
  ('ما وعده یا تضمینی برای هیچ نتیجه\u200cای نمی\u200cدهیم.', 'ما وعدهٔ نتیجهٔ مشخصی نمی\u200cدهیم.'),
  ('بررسی از راه دور تضمین نمی\u200cکند که نامزد هستید، درمان در دسترس است، یا نتیجهٔ مشخصی خواهد بود.', 'تیم درمان پس از این بررسی، مناسب\u200cبودن و در دسترس بودن درمان را تأیید می\u200cکند.'),
  ('درمان قطعی وعده نمی\u200cشود و نتیجه تضمین نمی\u200cشود: پیامد از فردی به فرد دیگر فرق می\u200cکند.', 'تیم پزشکی پس از بررسی پرونده، نتایج مورد انتظار را برای هر بیمار توضیح می\u200cدهد.'),
  ('نتایج از بیماری به بیمار دیگر متفاوت است و درمان قطعی تضمین نمی\u200cشود.', 'تیم نتایج مورد انتظار را برای هر بیمار توضیح می\u200cدهد.'),
 ],
 'fr': [
  ('Aucun résultat précis ne peut être garanti.', 'L’équipe explique avant la greffe lesquels concernent votre cas.'),
  ("mais les résultats varient d'un patient à l'autre et aucun résultat ne peut être garanti.", "et les résultats varient d'un patient à l'autre."),
  (', et ses résultats ne peuvent pas être garantis à l’avance : l’équipe', ' : l’équipe'),
  ('tout le monde n’est pas candidat et aucun résultat ne peut être garanti.', 'tout le monde n’est pas candidat, et l’équipe explique les résultats attendus dans votre cas.'),
  ('après une garantie de paiement.', 'après l’accord de paiement.'),
  ('>Garantie de paiement<', '>Accord de paiement<'),
  ('réfléchi ; et l’équipe explique', 'réfléchi, et l’équipe explique'),
  ('Nous ne promettons ni ne garantissons aucun résultat.', 'Nous ne promettons aucun résultat précis.'),
  ('L’examen à distance ne garantit pas que vous êtes candidat, que le traitement est disponible ou qu’il y aura un résultat précis.', 'L’équipe soignante confirme l’éligibilité et la disponibilité du traitement après cet examen.'),
  ('Aucune guérison n’est promise et aucun résultat n’est garanti : l’issue varie d’une personne à l’autre.', 'L’équipe médicale explique à chaque patient les résultats attendus après examen du dossier.'),
  ('les résultats varient d’un patient à l’autre et la guérison n’est pas garantie.', 'et l’équipe explique les résultats attendus pour chaque patient.'),
 ],
 'pt': [
  ('Nenhum resultado específico pode ser garantido.', 'A equipe explica antes do transplante quais se aplicam ao seu caso.'),
  ('mas os resultados diferem entre pacientes e nenhum desfecho pode ser garantido.', 'e os resultados diferem entre pacientes.'),
  (', e seus resultados não podem ser garantidos de antemão: a equipe', ': a equipe'),
  ('nem todos os pacientes são candidatos e nenhum resultado pode ser garantido.', 'nem todos os pacientes são candidatos, e a equipe explica os resultados esperados no seu caso.'),
  ('após uma garantia de pagamento.', 'após a aprovação do pagamento.'),
  ('>Garantia de pagamento<', '>Aprovação do pagamento<'),
  ('Não prometemos nem garantimos qualquer resultado.', 'Não prometemos um resultado específico.'),
  ('Não há promessa de cura nem resultado garantido: os resultados variam de paciente para paciente.', 'A equipe médica explica a cada paciente os resultados esperados após analisar o prontuário.'),
  ('os resultados variam de paciente para paciente e não é uma cura garantida.', 'e a equipe explica os resultados esperados para cada paciente.'),
  (', mas o sucesso nunca é garantido', ''),
  ('É usada em um jornada de tratamento planejado, e a equipe', 'É usada em uma jornada de tratamento planejada, e a equipe'),
 ],
 'ru': [
  ('Конкретный результат гарантировать нельзя.', 'До трансплантации команда объясняет, что из этого относится к вашему случаю.'),
  ('но результаты у разных пациентов различаются, и гарантировать их нельзя.', 'и результаты у разных пациентов различаются.'),
  (', а его результат нельзя гарантировать заранее: мультидисциплинарная', ': мультидисциплинарная'),
  ('кандидат не каждый, и результат гарантировать нельзя.', 'кандидат не каждый, и команда объясняет ожидаемый результат в вашем случае.'),
  ('счёт уходит ему после гарантии оплаты.', 'счёт уходит ему после одобрения оплаты.'),
  ('>Гарантия оплаты<', '>Одобрение оплаты<'),
  ('Мы не обещаем и не гарантируем результат.', 'Мы не обещаем конкретный результат.'),
  ('Удалённый разбор не гарантирует, что вы кандидат, что лечение доступно или что будет определённый результат.', 'После этого разбора лечащая команда подтверждает, подходит ли вам лечение и доступно ли оно.'),
  ('Излечение не обещают и результат не гарантируют: исход у разных пациентов разный.', 'Медицинская команда объясняет каждому пациенту ожидаемые результаты после изучения документов.'),
  ('результаты у разных пациентов различаются, и излечение не гарантируется.', 'команда объясняет ожидаемые результаты каждому пациенту.'),
  (', но успех никогда не гарантирован', ''),
 ],
 'tr': [
  ('Belirli bir sonuç garanti edilemez.', 'Ekip, nakilden önce bunlardan hangilerinin sizin durumunuzla ilgili olduğunu açıklar.'),
  (', ancak sonuçlar hastalar arasında farklılık gösterir ve hiçbir sonuç garanti edilemez.', ' ve sonuçlar hastalar arasında farklılık gösterir.'),
  (' ve sonuçları önceden garanti edilemez: multidisipliner', ': multidisipliner'),
  ('her hasta aday değildir ve hiçbir sonuç garanti edilemez.', 'her hasta aday değildir ve ekip sizin durumunuzda beklenen sonuçları açıklar.'),
  ('Kapsamı garanti etmeyiz;', 'Kapsam kararını sigortacınız verir;'),
  ('ödeme garantisinden sonra fatura', 'ödeme onayından sonra fatura'),
  ('>Ödeme garantisi<', '>Ödeme onayı<'),
  ('Hiçbir sonucu vaat veya garanti etmeyiz.', 'Belirli bir sonuç vaat etmeyiz.'),
  ('Uzaktan inceleme uygunluğu, tedavinin varlığını veya belirli bir sonucu garanti etmez.', 'Tedavi ekibi bu incelemeden sonra uygunluğu ve tedavinin varlığını teyit eder.'),
  ('Kür vaadi ve garanti edilen bir sonuç yoktur: sonuçlar hastadan hastaya değişir.', 'Tıbbi ekip dosyayı inceledikten sonra her hastaya beklenen sonuçları açıklar.'),
  ('Krankenkasse veya NHS ödemesini biz garanti etmeyiz.', 'Krankenkasse veya NHS ödemesine ilgili kurum karar verir.'),
  (', sonuçlar hastadan hastaya değişir ve garantili bir iyileşme değildir.', ' ve ekip her hasta için beklenen sonuçları açıklar.'),
 ],
 'ur': [
  ('کسی مخصوص نتیجے کی ضمانت نہیں دی جا سکتی۔', 'ٹرانسپلانٹ سے پہلے ٹیم بتاتی ہے کہ ان میں سے کون سی باتیں آپ کے کیس پر لاگو ہوتی ہیں۔'),
  ('مگر نتائج ہر مریض میں مختلف ہوتے ہیں اور کوئی نتیجہ ضمانت نہیں۔', 'اور نتائج ہر مریض میں مختلف ہوتے ہیں۔'),
  ('، اور اس کے نتائج کی پیشگی ضمانت نہیں دی جا سکتی: رپورٹس', ': رپورٹس'),
  ('ہر مریض امیدوار نہیں ہوتا اور نتیجہ کی ضمانت نہیں دی جا سکتی۔', 'ہر مریض امیدوار نہیں ہوتا، اور ٹیم آپ کے کیس میں متوقع نتائج بتاتی ہے۔'),
  ('ادائیگی کی ضمانت کے بعد بل', 'ادائیگی کی منظوری کے بعد بل'),
  ('>ادائیگی کی ضمانت<', '>ادائیگی کی منظوری<'),
  ('ہم کسی نتیجے کا وعدہ یا ضمانت نہیں دیتے۔', 'ہم کسی مخصوص نتیجے کا وعدہ نہیں کرتے۔'),
  ('دور سے جائزہ اس بات کی ضمانت نہیں کہ آپ امیدوار ہیں، علاج دستیاب ہے، یا کوئی خاص نتیجہ ہوگا۔', 'اس جائزے کے بعد علاج کرنے والی ٹیم اہلیت اور علاج کی دستیابی کی تصدیق کرتی ہے۔'),
  ('نتائج ہر مریض میں مختلف ہوتے ہیں اور شفا کی ضمانت نہیں۔', 'ٹیم ہر مریض کے لیے متوقع نتائج بتاتی ہے۔'),
 ],
}
def guar(l):
    for f in glob.glob(f'{l}/**/index.html', recursive=True):
        def fn(s):
            for o, n in G[l]: s = s.replace(o, n)
            return s
        rw(f, fn)

# 3. disclaimer box
DISC = re.compile(r'\s*<div class="disc">.*?</div>', re.S)
# 4. treatment-portfolio
HID = 'https://birunibridge.com/#biruni-university-hospital'
def portfolio(l):
    def fn(s):
        def fix(m):
            body = m.group(1)
            if '"@graph"' not in body or '"Hospital"' not in body: return m.group(0)
            d = json.loads(body)
            for n in d['@graph']:
                if n.get('@type') == 'Hospital':
                    n['@id'] = HID; n.pop('url', None)
                if n.get('about') == {'@id': 'https://birunibridge.com/#hospital'}:
                    n['about'] = {'@id': HID}
                if n.get('@type') == 'MedicalWebPage':
                    n['publisher'] = {'@id': 'https://birunibridge.com/#hospital'}
            return '<script type="application/ld+json">\n' + json.dumps(d, ensure_ascii=False, indent=2) + '\n</script>'
        s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', fix, s, flags=re.S)
        if l == 'ar':
            s = s.replace('<p>Biruni Bridge هي بالتنسيق مع مستشفى بيروني الجامعي بإسطنبول. تعرض هذه الصفحة',
                          '<p>نحن في بيروني بريدج، بالتنسيق مع فريق مستشفى بيروني الجامعي بإسطنبول، نعرض في هذه الصفحة')
        return s
    f = f'{l}/treatment-portfolio/index.html'
    if os.path.exists(f): rw(f, fn)

for l in LANGS:
    embryo(l)
    f = f'{l}/medical-centers/surgical-oncology/index.html'
    if os.path.exists(f): rw(f, surg)
    guar(l)
    for slug in ('patient-journey', 'contact', 'news/embryo-freezing'):
        f = f'{l}/{slug}/index.html'
        if os.path.exists(f): rw(f, lambda s: DISC.sub('', s))
    portfolio(l)
print(len(changed), 'files changed'); [print(' ', f) for f in sorted(changed)]
