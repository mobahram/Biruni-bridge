"""Phase 2 follow up 2: no disclaimers or hedging, entity wording. Idempotent.
1. Remove the medical disclaimer box (div.disc) from every page except the legal pages.
2. Rewrite hedging sentences (general information, only your treating physician decides) into direct wording that ends with the step to contact the team.
3. Entity wording: we at Biruni Bridge, in coordination with the Biruni Hospital team.
"""
import re, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
changed = {}
L9 = ['ar', 'en', 'es', 'fr', 'fa', 'ur', 'ru', 'tr', 'pt']

CT = {  # contact step
 'ar': 'ولمراجعة حالتك، أرسل تقاريرك إلى فريق بيروني.',
 'en': 'To have your case reviewed, send your reports to the Biruni team.',
 'es': 'Para que revisemos su caso, envíe sus informes al equipo de Biruni.',
 'fr': 'Pour faire examiner votre dossier, envoyez vos comptes rendus à l’équipe Biruni.',
 'fa': 'برای بررسی پرونده‌تان، گزارش‌های خود را برای تیم بیرونی بفرستید.',
 'ur': 'اپنے کیس کے جائزے کے لیے اپنی رپورٹس بیرونی ٹیم کو بھیجیں۔',
 'ru': 'Чтобы мы рассмотрели ваш случай, отправьте документы команде Biruni.',
 'tr': 'Durumunuzun incelenmesi için raporlarınızı Biruni ekibine gönderin.',
 'pt': 'Para que seu caso seja avaliado, envie seus laudos para a equipe Biruni.',
}
TA = {  # team assesses
 'ar': 'ويقيّم الفريق ذلك بعد قراءة تقاريرك.',
 'en': 'The team assesses this after reading your reports.',
 'es': 'El equipo lo valora tras leer sus informes.',
 'fr': 'L’équipe l’évalue après lecture de vos comptes rendus.',
 'fa': 'تیم پس از خواندن گزارش‌های شما این را ارزیابی می‌کند.',
 'ur': 'ٹیم آپ کی رپورٹس پڑھ کر اس کا جائزہ لیتی ہے۔',
 'ru': 'Команда оценивает это после изучения ваших документов.',
 'tr': 'Ekip bunu raporlarınızı okuduktan sonra değerlendirir.',
 'pt': 'A equipe avalia isso após ler seus laudos.',
}
AP = r"(?:'|&#x27;|’)"
# regex rules per language: (pattern, replacement)
R = {
 'ar': [(r'المعلومات للتثقيف العام وليست نصيحة طبية؛ [^<"]*?\.', CT['ar']),
        (r'(هذا الموقع موجَّه للمرضى الدوليين[^<".]*\.) [^<"]+', r'\1 ' + CT['ar'])],
 'en': [(r'It is general education, not medical advice; [^<"]*?\.', CT['en']),
        (r'(This website is intended for international patients[^<".]*\.) [^<"]+', r'\1 ' + CT['en'])],
 'es': [(r'Es información general, no consejo médico; [^<"]*?\.', CT['es']),
        (r'(Este sitio está (?:destinado|dirigido) a pacientes internacionales[^<".]*\.) [^<"]+', r'\1 ' + CT['es'])],
 'fr': [(r'Il s' + AP + r'agit d' + AP + r'une information générale et non d' + AP + r'un avis médical ; [^<"]*?\.', CT['fr']),
        (r'(Ce site s’adresse aux patients internationaux[^<".]*\.) [^<"]+', r'\1 ' + CT['fr'])],
 'fa': [(r'این مطالب جنبه آموزشی عمومی دارد و جایگزین مشاوره پزشکی نیست؛ [^<"]*?\.', CT['fa']),
        (r'(این وب‌سایت (?:برای بیماران بین‌المللی|در چارچوب گردشگری)[^<".]*\.) [^<"]+', r'\1 ' + CT['fa'])],
 'ur': [(r'یہ عمومی معلومات ہیں، طبی مشورہ نہیں؛ [^<"]*?۔', CT['ur']),
        (r'(یہ ویب سائٹ ترکی سے باہر رہنے والے بین الاقوامی مریضوں[^<"۔]*۔) [^<"]+', r'\1 ' + CT['ur'])],
 'ru': [(r'Материал носит общеобразовательный характер и не заменяет консультацию врача; [^<"]*?\.', CT['ru']),
        (r'((?:Этот с|С)айт предназначен для иностранных пациентов[^<".]*\.) [^<"]+', r'\1 ' + CT['ru'])],
 'tr': [(r'Genel eğitim amaçlıdır, tıbbi tavsiye değildir; [^<"]*?\.', CT['tr']),
        (r'(Bu web sitesi, uluslararası sağlık turizmi kapsamında[^<".]*\.) [^<"]+', r'\1 ' + CT['tr'])],
 'pt': [(r'Tem fins de educação geral, não é aconselhamento médico; [^<"]*?\.', CT['pt']),
        (r'(Este site é destinado a pacientes internacionais[^<".]*\.) [^<"]+', r'\1 ' + CT['pt'])],
}
HOME = {'ar': 'لمناقشة حالتك، تواصل مع فريق بيروني.', 'en': 'To discuss your own case, contact the Biruni team.',
        'es': 'Para hablar de su caso, contacte con el equipo de Biruni.', 'fr': 'Pour parler de votre cas, contactez l’équipe Biruni.',
        'fa': 'برای گفت‌وگو دربارهٔ وضعیت خود با تیم بیرونی تماس بگیرید.', 'ur': 'اپنے کیس پر بات کرنے کے لیے بیرونی ٹیم سے رابطہ کریں۔',
        'ru': 'Чтобы обсудить ваш случай, свяжитесь с командой Biruni.', 'tr': 'Durumunuzu konuşmak için Biruni ekibiyle iletişime geçin.',
        'pt': 'Para conversar sobre o seu caso, fale com a equipe Biruni.'}
EMB = {
 'ar': 'لا. تشرح هذه الصفحة الخطوات والإطار القانوني والمدد. ولمعرفة مدى مناسبة تجميد الأجنة لحالتكما وتوقيته، أرسلا تقاريركما إلى فريق بيروني ليراجعها فريق أطفال الأنابيب.',
 'en': 'No. It explains the steps, the legal frame and the timeline. To know whether embryo freezing suits your case, and when, send your reports to the Biruni team for review by the IVF team.',
 'es': 'No. Explica los pasos, el marco legal y los plazos. Para saber si la congelación de embriones conviene en su caso, y cuándo, envíe sus informes al equipo de Biruni para que los revise el equipo de reproducción asistida.',
 'fr': 'Non. Elle explique les étapes, le cadre légal et les délais. Pour savoir si la congélation d’embryons convient à votre situation, et à quel moment, envoyez vos comptes rendus à l’équipe Biruni, qui les transmet à l’équipe de FIV.',
 'fa': 'خیر. این صفحه مراحل، چارچوب قانونی و زمان‌بندی را توضیح می‌دهد. برای دانستن اینکه انجماد جنین برای وضعیت شما مناسب است یا نه و چه زمانی، گزارش‌های خود را برای تیم بیرونی بفرستید تا تیم آی‌وی‌اف آن‌ها را بررسی کند.',
 'ur': 'نہیں۔ یہ صفحہ مراحل، قانونی دائرہ اور وقت کی ترتیب بتاتا ہے۔ یہ جاننے کے لیے کہ جنین منجمد کرنا آپ کے کیس کے لیے موزوں ہے یا نہیں، اور کب، اپنی رپورٹس بیرونی ٹیم کو بھیجیں تاکہ IVF ٹیم ان کا جائزہ لے۔',
 'ru': 'Нет. Здесь описаны этапы, правовые рамки и сроки. Чтобы узнать, подходит ли вам криоконсервация эмбрионов и когда, отправьте документы команде Biruni, и их рассмотрит команда ЭКО.',
 'tr': 'Hayır. Bu sayfa adımları, yasal çerçeveyi ve süreleri anlatır. Embriyo dondurmanın durumunuza uygun olup olmadığını ve zamanlamasını öğrenmek için raporlarınızı Biruni ekibine gönderin; tüp bebek ekibi bunları inceler.',
 'pt': 'Não. Ela explica as etapas, o marco legal e os prazos. Para saber se o congelamento de embriões é adequado ao seu caso, e quando, envie seus laudos para a equipe Biruni, e a equipe de reprodução assistida fará a análise.',
}
GENE = {'ar': 'وهي تقارن بين النهجين، ويراجع الفريق الطبي حالتكم بعد إرسال تقاريركم.',
        'en': 'It compares the two approaches, and the medical team reviews your own case once you send your reports.',
        'es': 'Compara los dos enfoques, y el equipo médico revisa su caso cuando envía sus informes.',
        'fr': 'Elle compare les deux approches, et l’équipe médicale examine votre cas dès réception de vos comptes rendus.',
        'fa': 'این صفحه دو رویکرد را مقایسه می‌کند و تیم پزشکی پس از دریافت گزارش‌هایتان وضعیت شما را بررسی می‌کند.',
        'ur': 'یہ دونوں طریقوں کا موازنہ کرتا ہے، اور رپورٹس بھیجنے پر میڈیکل ٹیم آپ کے کیس کا جائزہ لیتی ہے۔',
        'ru': 'Здесь сравниваются два подхода, а медицинская команда рассматривает ваш случай после получения документов.',
        'tr': 'İki yaklaşımı karşılaştırır; tıbbi ekip raporlarınızı gönderdiğinizde durumunuzu inceler.',
        'pt': 'Ela compara as duas abordagens, e a equipe médica avalia o seu caso quando você envia seus laudos.'}
UPD = {'es': 'Resumen noticias recientes; para su caso concreto, envíe sus informes al equipo de Biruni.',
       'fr': 'Elles résument l’actualité récente ; pour votre propre cas, envoyez vos comptes rendus à l’équipe Biruni.',
       'ru': 'Здесь собраны последние новости; по вашему случаю отправьте документы команде Biruni.',
       'tr': 'Son gelişmeleri özetler; kendi durumunuz için raporlarınızı Biruni ekibine gönderin.'}
PORT = {'en': 'This portfolio is an overview of available services. To know which treatment suits your case, send your reports to the Biruni team.',
        'fr': 'Ce portfolio donne un aperçu des services disponibles. Pour savoir quel traitement convient à votre cas, envoyez vos comptes rendus à l’équipe Biruni.',
        'ru': 'Портфолио даёт общее представление об услугах. Чтобы узнать, какое лечение подходит вам, отправьте документы команде Biruni.',
        'fa': 'این فهرست مروری بر خدمات موجود است. برای دانستن اینکه کدام درمان برای وضعیت شما مناسب است، گزارش‌های خود را برای تیم بیرونی بفرستید.',
        'ur': 'یہ فہرست دستیاب خدمات کا عمومی جائزہ ہے۔ یہ جاننے کے لیے کہ کون سا علاج آپ کے کیس کے لیے موزوں ہے، اپنی رپورٹس بیرونی ٹیم کو بھیجیں۔'}
# exact (old, new)
X = {
 'ar': [('الطبيب المعالج وحده يحدد ما يناسب حالتك.', HOME['ar']),
        ('والطبيب المعالج هو من يقرر.', TA['ar']),
        ('لا يمكن الوعد بالشفاء. بعض المرضى', 'بعض المرضى'),
        ('يحدد الطبيب المعالج إن كان العلاج مناسبًا لحالتك.', 'ويقيّم الفريق مدى مناسبة العلاج لحالتك بعد قراءة تقاريرك.'),
        ('لا. هذه معلومات عامة. الطبيب المعالج وحده يحدد إن كان تجميد الأجنة يناسب حالتكما، ومتى.', EMB['ar']),
        ('هذه معلومات عامة. الطبيب المعالج هو من يقرر ما يناسب حالتكم.', GENE['ar']),
        ('هذه الصفحة معلومات عامة. ', ''),
        (' معلومات عامة، وليست خطة علاج.', '')],
 'en': [('Only the treating physician can decide what suits your case.', HOME['en']),
        ('The treating physician decides.', TA['en']),
        ('In many cases yes, after reviewing the previous protocol and recent tests. Your treating physician decides.', 'In many cases yes, after the team reviews the previous protocol and recent tests.'),
        ('A cure cannot be promised. Some patients', 'Some patients'),
        ('Your treating physician decides whether it suits your case.', 'The team assesses whether it suits your case after reading your reports.'),
        ('No. It is general information. Only the treating doctor can say whether embryo freezing suits your case, and when.', EMB['en']),
        ('This is general information. The physician treating you decides what is suitable in your case.', GENE['en']),
        ('This page is general information. ', ''),
        (' General education, not a treatment plan.', ''),
        ('This portfolio is an overview of available services and is not medical advice. Suitability for any treatment is decided by the treating physicians.', PORT['en'])],
 'es': [('Solo el médico tratante decide qué conviene en su caso.', HOME['es']),
        ('Estas novedades son generales y no sustituyen el consejo médico.', UPD['es']),
        ('No. Es información general. Solo el médico tratante puede decir si la congelación de embriones conviene en su caso, y cuándo.', EMB['es']),
        ('Es información general. El médico que le trata es quien decide qué corresponde en su caso.', GENE['es']),
        ('Esta página es información general. ', ''),
        (' Información general, no un plan de tratamiento.', '')],
 'fr': [('Seul le médecin traitant décide de ce qui convient à votre cas.', HOME['fr']),
        ('Ces informations sont générales et ne remplacent pas un avis médical.', UPD['fr']),
        ("Non. Il s'agit d'une information générale. Seul le médecin traitant peut dire si la congélation d'embryons convient à votre situation, et à quel moment.", EMB['fr']),
        ("Il s'agit d'une information générale. Le médecin qui vous suit décide de ce qui convient dans votre cas.", GENE['fr']),
        ('Cette page est une information générale. ', ''),
        (' Information générale, pas un plan de traitement.', ''),
        ("Ce portfolio donne un aperçu des services disponibles et ne constitue pas un avis médical. L'adéquation d'un traitement est décidée par les médecins traitants.", PORT['fr'])],
 'fa': [('فقط پزشک معالج تصمیم می‌گیرد چه چیزی برای شما مناسب است.', HOME['fa']),
        ('پزشک معالج تصمیم می‌گیرد.', TA['fa']),
        ('نمی‌توان وعدهٔ درمان قطعی داد. برخی بیماران', 'برخی بیماران'),
        ('پزشک معالج تصمیم می‌گیرد آیا برای شما مناسب است.', 'تیم پس از خواندن گزارش‌های شما مناسب بودن آن را ارزیابی می‌کند.'),
        ('خیر. این صفحه اطلاعات عمومی است. فقط پزشک معالج می‌تواند بگوید انجماد جنین برای وضعیت شما مناسب است یا نه، و چه زمانی.', EMB['fa']),
        ('این فهرست مروری بر خدمات موجود است و توصیه پزشکی نیست. مناسب بودن هر درمان را پزشکان معالج تعیین می‌کنند.', PORT['fa'])],
 'ur': [('آپ کے لیے کیا موزوں ہے، یہ صرف معالج ڈاکٹر طے کرتا ہے۔', HOME['ur']),
        ('شفا کا وعدہ نہیں کیا جا سکتا۔ کچھ مریضوں', 'کچھ مریضوں'),
        ('معالج ڈاکٹر طے کرتا ہے کہ یہ آپ کے کیس کے لیے موزوں ہے یا نہیں۔', 'ٹیم آپ کی رپورٹس پڑھ کر جائزہ لیتی ہے کہ یہ آپ کے کیس کے لیے موزوں ہے یا نہیں۔'),
        ('نہیں۔ یہ عمومی معلومات ہیں۔ صرف معالج ڈاکٹر بتا سکتا ہے کہ جنین منجمد کرنا آپ کے کیس کے لیے موزوں ہے یا نہیں، اور کب۔', EMB['ur']),
        ('یہ عمومی معلومات ہیں۔ آپ کا معالج ڈاکٹر طے کرتا ہے کہ آپ کے کیس میں کیا موزوں ہے۔', GENE['ur']),
        ('یہ صفحہ عمومی معلومات ہے۔ ', ''),
        (' عمومی معلومات ہیں، علاج کا منصوبہ نہیں۔', ''),
        ('یہ فہرست دستیاب خدمات کا عمومی جائزہ ہے، طبی مشورہ نہیں۔ کسی بھی علاج کی موزونیت کا فیصلہ علاج کرنے والے ڈاکٹر کرتے ہیں۔', PORT['ur'])],
 'ru': [('Только лечащий врач решает, что подходит в вашем случае.', HOME['ru']),
        ('Решает лечащий врач.', TA['ru']),
        ('Излечение нельзя обещать. У части', 'У части'),
        ('Подходит ли лечение вам, решает лечащий врач.', 'Подходит ли вам лечение, команда оценивает после изучения ваших документов.'),
        ('Эти сведения общие и не заменяют консультацию врача.', UPD['ru']),
        ('Нет. Это общая информация. Только лечащий врач может сказать, подходит ли вам криоконсервация эмбрионов и когда.', EMB['ru']),
        ('Портфолио даёт общее представление об услугах и не является медицинской рекомендацией. Целесообразность любого лечения определяют лечащие врачи.', PORT['ru'])],
 'tr': [('Nakil, birkaç seçenekten biridir. Size uygun olup olmadığı; hastalığa ve evresine, önceki tedaviye nasıl yanıt verdiğinize, genel sağlığınıza ve allojenik nakilde uygun bir verici bulunmasına bağlıdır. Kararı tedavi eden hekim verir.',
         'Nakil, birkaç seçenekten biridir. Size uygun olup olmadığı; hastalığa ve evresine, önceki tedaviye nasıl yanıt verdiğinize, genel sağlığınıza ve allojenik nakilde uygun bir verici bulunmasına bağlıdır. ' + TA['tr']),
        ('Birçok olguda evet, önceki protokol ve güncel testler incelendikten sonra. Kararı tedavi eden hekim verir.', 'Birçok olguda evet, ekip önceki protokolü ve güncel testleri inceledikten sonra.'),
        ('Bu güncellemeler geneldir ve tıbbi tavsiyenin yerini tutmaz.', UPD['tr']),
        ('Hayır. Bu sayfa genel bilgi verir. Embriyo dondurmanın sizin durumunuza uygun olup olmadığına ve ne zaman yapılacağına yalnızca tedavi eden hekim karar verebilir.', EMB['tr']),
        ('Bu genel bilgidir. Sizin için neyin uygun olduğuna tedavinizi yürüten hekim karar verir.', GENE['tr']),
        ('Bu sayfa genel bilgidir. ', ''),
        (' Genel bilgilendirmedir, tedavi planı değildir.', '')],
 'pt': [('Só o médico responsável pelo tratamento pode decidir o que é adequado ao seu caso.', HOME['pt']),
        ('Não. Ela traz informação geral. Só o médico responsável pelo tratamento pode dizer se o congelamento de embriões é adequado ao seu caso, e quando.', EMB['pt']),
        ('É informação geral. O médico que acompanha você decide o que cabe no seu caso.', GENE['pt']),
        ('Esta página é informação geral. ', ''),
        (' Informação geral, não um plano de tratamento.', ''),
        (' Não substitui o médico no Brasil.', ''),
        (' Não é um diagnóstico e não substitui o médico que acompanha você no Brasil.', '')],
}
EXTRA = {}  # filled by residual pass
if os.path.exists('tools/phase2_hedging_extra.py'):
    sys.path.insert(0, 'tools'); from phase2_hedging_extra import EXTRA
DISC = re.compile(r'\s*<div class="disc">.*?</div>', re.S)
hits = {}
def apply_exact(s, o, n, key):
    for oo, nn in ((o, n), (o.replace("'", '&#x27;'), n.replace("'", '&#x27;'))):
        c = s.count(oo)
        if c: hits[key] = hits.get(key, 0) + c; s = s.replace(oo, nn)
    return s
for l in L9:
    for f in glob.glob(f'{l}/**/index.html', recursive=True):
        if '/legal/' in f: continue
        s0 = s = open(f, encoding='utf-8').read()
        s = DISC.sub('', s)
        for p, r in R[l]:
            s, c = re.subn(p, r, s)
            if c: hits[(l, p[:40])] = hits.get((l, p[:40]), 0) + c
        for o, n in X[l] + EXTRA.get(l, []):
            s = apply_exact(s, o, n, (l, o[:40]))
        if s != s0:
            open(f, 'w', encoding='utf-8').write(s); changed[f] = 1
miss = [(l, o[:50]) for l in L9 for o, n in X[l] + EXTRA.get(l, []) if (l, o[:40]) not in hits and n not in ''.join([])]
print(len(changed), 'files changed')
if '-v' in sys.argv:
    for k, v in sorted(hits.items()): print(v, k)
    print('no hit (already applied or missing):'); [print(' ', m) for m in miss]
