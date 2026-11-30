"""Methodology page /{ar,en}/how-we-review-cases/ in the Phase 1 page format (built by tools/phase2_trust.py
through tools/build_phase1_pages.build). Facts only from the site (24 to 48 hours from a complete file,
privacy notice) and the hospital brochures (tumour board, cardiac team, doctors' names)."""
import phase1_ar, phase1_en

SLUG = 'how-we-review-cases'
CHECK = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5" /></svg>'

def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in items) + '</ul>'

def dl(lang, anchor, name):
    return f'<a href="/{lang}/doctors/#{anchor}"><bdi dir="ltr">{name}</bdi></a>'

AR = dict(
  title='كيف نراجع الحالات الطبية: من التقرير إلى الخطة | بيروني بريدج',
  meta='كيف نراجع ملفك الطبي في بيروني بريدج بالتنسيق مع فريق مستشفى بيروني: من يقرأ تقاريرك، ومجلس الأورام، ومتى يصلك الرد، وكيف نتعامل مع ملفاتك على واتساب.',
  h1='كيف نراجع الحالات الطبية: من إرسال التقرير إلى الخطة المقترحة',
  crumb='كيف نراجع الحالات',
  pill='منهجيتنا',
  lead=('نحن في بيروني بريدج، بالتنسيق مع فريق مستشفى بيروني، نستقبل تقاريرك الطبية وننظّمها، ثم نحيلها إلى التخصص المعني في مستشفى جامعة بيروني ليقرأها أطباؤه. '
        'وتوضح هذه الصفحة من يراجع ملفك، وما الخطوات حتى تصلك خطة مقترحة مكتوبة، وكيف نتعامل مع الملفات التي ترسلها عبر واتساب.'),
  sections=[
    dict(h='من يراجع ملفي الطبي؟', faq=True, b=(
      '<p>يقرأ ملفك أطباء التخصص المعني في مستشفى جامعة بيروني، لا منسّق ولا موظف إداري. '
      'وتُناقش حالات الأورام في مجلس الأورام متعدد التخصصات (اجتماع يضم أطباء من تخصصات مختلفة ليتخذوا قرارًا علاجيًا مشتركًا)، ويضم بحسب كتيب مركز الأورام اختصاصيي طب الأورام، وعلاج الأورام بالإشعاع، وجراحة الأورام، وعلم الأمراض (فحص الأنسجة تحت المجهر)، والأشعة.</p>'
      '<p>ومن أساتذة مركز الأورام الذين وردت أسماؤهم في الكتيب: البروفيسور الدكتور ' + dl('ar', 'ozcan-yildiz', 'Özcan Yıldız') + ' والبروفيسور الدكتور ' + dl('ar', 'mustafa-teoman-yanmaz', 'Mustafa Teoman Yanmaz') + ' في طب الأورام، '
      'والبروفيسور الدكتور ' + dl('ar', 'metin-guden', 'Metin Güden') + ' في علاج الأورام بالإشعاع، والبروفيسور الدكتور ' + dl('ar', 'burcak-yilmaz', 'Burçak Yılmaz') + ' في الطب النووي.</p>'
      '<p>وتُحال حالات أمراض الدم وزراعة نخاع العظم والعلاج الخلوي CAR-T إلى فريقها المختص. وفي جراحة القلب يصدر قرار العلاج عن فريق متعدد التخصصات يضم جراحة القلب وأمراض القلب والتخدير والتصوير، ومن جرّاحيه ' + dl('ar', 'ugursay-kiziltepe', 'Prof. Dr. Ugursay Kiziltepe') + ' و' + dl('ar', 'muhammed-bayram', 'Assoc. Prof. Dr. Muhammed Bayram') + ' و' + dl('ar', 'mohammed-skaik', 'Dr. Mohammed N. I. Skaik') + '. '
      'وتُحال حالات العمود الفقري إلى جراحة الأعصاب، ومنها الأستاذ المشارك ' + dl('ar', 'melih-ucer', 'Melih Üçer') + '. ويحدد فريق المستشفى الطبيب المعالج بعد قراءة التقارير.</p>')),
    dict(h='ما الخطوات من إرسال التقرير حتى الرد؟', faq=True, b=(
      '<ol><li>ترسل تقاريرك عبر واتساب (' + phase1_ar.WA + ') أو البريد (' + phase1_ar.EM + ').</li>'
      '<li>يتواصل معك منسّق بلغتك، ويتأكد من اكتمال الملف، ويطلب ما ينقص من فحوص أو مستندات.</li>'
      '<li>ننظّم الملف ونحيله إلى التخصص المعني في مستشفى جامعة بيروني.</li>'
      '<li>يقرأ أطباء التخصص الملف، وتُناقش الحالات المعقدة بين أكثر من تخصص، ومنها حالات الأورام في مجلس الأورام.</li>'
      '<li>تصلك خطة مقترحة مكتوبة، وعادةً يكون ذلك خلال 24 إلى 48 ساعة من استلام ملف مكتمل، وتأخذ الحالات المعقدة التي تُناقش بين عدة تخصصات وقتًا أطول.</li>'
      '<li>نشرح لك الخطة بلغة واضحة ونجيب عن أسئلتك، وننسّق التواصل مع طبيبك المحلي إذا رغبت.</li></ol>')),
    dict(h='ما الذي تتضمنه الخطة المقترحة؟', faq=True, b=(
      '<p>توضح الخطة المكتوبة رأي الفريق في التشخيص والخيارات العلاجية المناسبة لحالتك، والفحوص الإضافية إن لزمت، وهل تحتاج إلى السفر إلى إسطنبول أم يمكن متابعة العلاج في بلدك. '
      'وإذا اقترحت الخطة العلاج في إسطنبول، نرفق بها تقديرًا مكتوبًا يوضح ما يشمله وما لا يشمله، ومدة الإقامة المتوقعة.</p>')),
    dict(h='هل يمكن أن تكون النتيجة أن العلاج في بلدي أنسب؟', faq=True, b=(
      '<p>نعم. يراجع الأطباء ملفك ويوضحون لك بصراحة إن كانت متابعة العلاج في بلدك هي الخيار الأنسب، ويمكن أن يتواصل الفريق مع طبيبك المعالج لمناقشة الخطة، فيبقى طبيبك شريكًا في القرار وفي المتابعة.</p>')),
    dict(h='لماذا قد يطلب الفريق شرائح الخزعة أو صور DICOM الأصلية؟', faq=True, b=(
      '<p>صور DICOM هي الملفات الأصلية للتصوير، ويحتاجها اختصاصي الأشعة ليقرأ الصور بنفسه لا التقرير وحده. '
      'وفي بعض الحالات يطلب اختصاصي علم الأمراض إعادة قراءة شرائح الخزعة أو كتلة النسيج المحفوظة في البارافين، خاصة في اللمفومة والأورام النادرة، لأن إعادة القراءة قد تغيّر التصنيف والخطة. ونوضح لك طريقة الإرسال أو الشحن عند الحاجة.</p>')),
    dict(h='كيف تُعامل الملفات التي أرسلها عبر واتساب؟', faq=True, b=(
      '<p>التقارير التي ترسلها عبر واتساب أو البريد بيانات صحية، وهي فئة خاصة من البيانات الشخصية في قانون حماية البيانات التركي (KVKK). ولهذا نتعامل معها على النحو الآتي:</p>'
      + checks([
        'تُعالج بموافقتك الصريحة، ولغرض واحد هو تقييم حالتك.',
        'لا يطّلع عليها إلا فريق المرضى الدوليين، والفريق الطبي المعني بحالتك في مستشفى بيروني لغرض المراجعة.',
        'لا نبيع البيانات الشخصية.',
        'تُحفظ للمدة التي يتطلبها هذا الغرض والالتزامات القانونية فقط، ثم تُحذف أو تُتلف أو تُجعل مجهولة الهوية.',
        'لا تُرفع الملفات الطبية عبر نموذج الموقع، فالنموذج لبيانات التواصل فقط.',
        'يمكنك سحب موافقتك في أي وقت، وطلب معلومات عن بياناتك أو حذفها عبر info@birunibridge.com.',
      ])
      + '<p>وتُعالج رسائل واتساب لدى WhatsApp وMeta وفق شروطهما. والتفاصيل كاملة في <a href="/ar/legal/privacy/">سياسة الخصوصية وحماية البيانات (KVKK)</a>.</p>')),
    dict(h='ما المستندات التي أرسلها؟', faq=True, b=checks([
      'أحدث تقرير طبي يذكر التشخيص والمرحلة.',
      'تقرير الخزعة أو علم الأمراض، ونتائج الفحوص المناعية والجزيئية والوراثية إن وُجدت.',
      'صور الأشعة بصيغة DICOM مع تقاريرها: الرنين المغناطيسي، والتصوير المقطعي، وPET/CT.',
      'تحاليل الدم الحديثة.',
      'قائمة العلاجات السابقة بتواريخها والاستجابة لها.',
    ])),
    dict(h='كيف أبدأ؟', faq=True, b='<p>' + phase1_ar.START + '</p>'),
  ],
  sources=['كتيب مركز الأورام في مستشفى جامعة بيروني، 2026 (أعضاء مجلس الأورام وأسماء الأساتذة).',
           'كتيب جراحة القلب والأوعية الدموية في مستشفى جامعة بيروني (الفريق متعدد التخصصات وأسماء الجراحين).',
           'كتيب جراحة العمود الفقري بالمنظار في مستشفى جامعة بيروني.',
           '<a href="/ar/legal/privacy/">بيروني بريدج: سياسة الخصوصية وحماية البيانات (KVKK)</a>'],
  chips=['الأورام الطبية', 'علاج الأورام بالإشعاع', 'علم الأمراض', 'الأشعة والطب النووي', 'أمراض الدم وزراعة النخاع', 'جراحة القلب والأوعية', 'جراحة الأعصاب'],
  related=['second-opinion-turkey', '/ar/doctors/|الأطباء', '/ar/patient-journey/|رحلة المريض', 'cancer-treatment-turkey', 'car-t-cell-therapy-turkey',
           'bone-marrow-transplant-turkey', '/ar/legal/privacy/|سياسة الخصوصية', '/ar/contact/|اتصل بنا'],
  img='/assets/img/tablet.jpg',
)

EN = dict(
  title='How We Review Medical Cases: Report to Plan | Biruni Bridge',
  meta='How Biruni Bridge reviews your medical file with the Biruni Hospital team: who reads your reports, the tumour board, reply times and WhatsApp file privacy.',
  h1='How We Review Medical Cases: From Your Report to a Proposed Plan',
  crumb='How we review cases',
  pill='Our method',
  lead=('We at Biruni Bridge, in coordination with the Biruni Hospital team, receive and organise your medical reports, then pass them to the relevant specialty at Biruni University Hospital for its doctors to read. '
        'This page explains who reviews your file, the steps until you receive a written proposed plan, and how we handle the files you send on WhatsApp.'),
  sections=[
    dict(h='Who reviews my medical file?', faq=True, b=(
      '<p>Your file is read by doctors in the relevant specialty at Biruni University Hospital, not by a coordinator or administrator. '
      'Cancer cases are discussed at the multidisciplinary tumour board (a meeting of doctors from different specialties who reach a shared treatment decision). According to the Oncology Center brochure, it brings together specialists in medical oncology, radiation oncology, surgical oncology, pathology (examining tissue under the microscope) and radiology.</p>'
      '<p>Oncology Center professors named in the brochure include ' + dl('en', 'ozcan-yildiz', 'Prof. Dr. Özcan Yıldız') + ' and ' + dl('en', 'mustafa-teoman-yanmaz', 'Prof. Dr. Mustafa Teoman Yanmaz') + ' in medical oncology, '
      + dl('en', 'metin-guden', 'Prof. Dr. Metin Güden') + ' in radiation oncology and ' + dl('en', 'burcak-yilmaz', 'Prof. Dr. Burçak Yılmaz') + ' in nuclear medicine.</p>'
      '<p>Hematology, bone marrow transplant and CAR-T cell therapy cases go to their own specialist team. In cardiac surgery, the treatment decision comes from a multidisciplinary team of cardiac surgery, cardiology, anaesthesia and imaging, whose surgeons include ' + dl('en', 'ugursay-kiziltepe', 'Prof. Dr. Ugursay Kiziltepe') + ', ' + dl('en', 'muhammed-bayram', 'Assoc. Prof. Dr. Muhammed Bayram') + ' and ' + dl('en', 'mohammed-skaik', 'Dr. Mohammed N. I. Skaik') + '. '
      'Spine cases go to neurosurgery, including ' + dl('en', 'melih-ucer', 'Assoc. Prof. Dr. Melih Üçer') + '. The hospital team assigns the treating physician after reading the reports.</p>')),
    dict(h='What are the steps from sending my report to a reply?', faq=True, b=(
      '<ol><li>You send your reports on WhatsApp (' + phase1_en.WA + ') or by email (' + phase1_en.EM + ').</li>'
      '<li>A coordinator who speaks your language contacts you, checks that the file is complete and asks for any missing tests or documents.</li>'
      '<li>We organise the file and pass it to the relevant specialty at Biruni University Hospital.</li>'
      '<li>The specialty doctors read the file, and complex cases are discussed across specialties, including cancer cases at the tumour board.</li>'
      '<li>You receive a written proposed plan, usually within 24 to 48 hours of a complete file; complex cases discussed across several specialties take longer.</li>'
      '<li>We explain the plan in clear language, answer your questions and coordinate contact with your local doctor if you wish.</li></ol>')),
    dict(h='What does the proposed plan include?', faq=True, b=(
      '<p>The written plan sets out the team’s view of the diagnosis and the treatment options that suit your case, any additional tests needed, and whether you need to travel to Istanbul or can continue treatment in your home country. '
      'If the plan proposes treatment in Istanbul, we attach a written estimate that states what it includes and excludes, and the expected length of stay.</p>')),
    dict(h='Can the outcome be that treatment at home suits me better?', faq=True, b=(
      '<p>Yes. The doctors review your file and tell you plainly if continuing care in your home country is the better choice. The team can also speak with your treating doctor to discuss the plan, so your doctor stays a partner in the decision and in follow up care.</p>')),
    dict(h='Why might the team ask for biopsy slides or original DICOM images?', faq=True, b=(
      '<p>DICOM images are the original imaging files, which the radiologist needs in order to read the scans directly rather than the report alone. '
      'In some cases the pathologist asks to review the biopsy slides or the paraffin tissue block, especially in lymphoma and rare tumours, because a second reading can change the classification and the plan. We explain how to send or ship them when needed.</p>')),
    dict(h='How are the files I send on WhatsApp handled?', faq=True, b=(
      '<p>Reports you send on WhatsApp or by email are health data, a special category of personal data under Türkiye’s data protection law (KVKK). This is how we handle them:</p>'
      + checks([
        'They are processed with your explicit consent and for one purpose: assessing your case.',
        'Only the international patient team and the medical team involved in your case at Biruni Hospital see them, for the review.',
        'We do not sell personal data.',
        'They are kept only as long as that purpose and legal obligations require, then deleted, destroyed or anonymised.',
        'Medical files are not uploaded through the website form, which is for contact details only.',
        'You can withdraw your consent at any time and ask about or request deletion of your data at info@birunibridge.com.',
      ])
      + '<p>WhatsApp messages are processed by WhatsApp and Meta under their own terms. Full details are in the <a href="/en/legal/privacy/">Privacy and KVKK notice</a>.</p>')),
    dict(h='What documents should I send?', faq=True, b=checks([
      'Your latest medical report stating the diagnosis and stage.',
      'The biopsy or pathology report, with immunohistochemistry, molecular and genetic results if available.',
      'Imaging in DICOM format with its reports: MRI, CT and PET/CT.',
      'Recent blood tests.',
      'A dated list of previous treatments and how you responded.',
    ])),
    dict(h='How do I start?', faq=True, b='<p>' + phase1_en.START + '</p>'),
  ],
  sources=['Biruni University Hospital Oncology Center brochure, 2026 (tumour board members and professors’ names).',
           'Biruni University Hospital cardiovascular surgery brochure (multidisciplinary team and surgeons’ names).',
           'Biruni University Hospital endoscopic spine surgery brochure.',
           '<a href="/en/legal/privacy/">Biruni Bridge: Privacy and KVKK notice</a>'],
  chips=['Medical oncology', 'Radiation oncology', 'Pathology', 'Radiology and nuclear medicine', 'Hematology and bone marrow transplant', 'Cardiovascular surgery', 'Neurosurgery'],
  related=['second-opinion-turkey', '/en/doctors/|Doctors', '/en/patient-journey/|Patient journey', 'cancer-treatment-turkey', 'car-t-cell-therapy-turkey',
           'bone-marrow-transplant-turkey', '/en/legal/privacy/|Privacy notice', '/en/contact/|Contact'],
  img='/assets/img/tablet.jpg',
)
