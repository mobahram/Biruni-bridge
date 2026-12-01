"""Phase 3 language rules (ru, fr, ur partner wording; fa/ur Biruni spelling).
Ordered (old, new) pairs; a pair whose old starts with 're:' is a regex.
Proper names kept on purpose: the Diplomatic Council certificate title
(«Предпочтительная больница-партнёр», «Hôpital partenaire privilégié», «ترجیحی پارٹنر ہسپتال»)
and the IVF couple wording («обоих партнёров», «les deux partenaires»)."""

RU = [
 # footer / about voice
 ('Biruni Bridge — независимый координатор. Мы работаем с сетью партнёрских клиник в Стамбуле и остаёмся с вами',
  'Мы в Biruni Bridge работаем в координации с командой университетской больницы Бируни в Стамбуле и остаёмся с вами'),
 ('Biruni Bridge — независимый координатор и работает с сетью партнёрских клиник в Стамбуле.',
  'Мы в Biruni Bridge работаем в координации с командой университетской больницы Бируни в Стамбуле.'),
 ('Biruni Bridge — независимый координатор и работает с сетью партнёрских клиник.',
  'Мы в Biruni Bridge работаем в координации с командой университетской больницы Бируни.'),
 ('Biruni Bridge — служба для иностранных пациентов партнёрской клиники в Стамбуле.',
  'Мы в Biruni Bridge, в координации с командой больницы Бируни, сопровождаем иностранных пациентов в Стамбуле.'),
 ('© 2026 Biruni Bridge · Партнёрская клиника в Стамбуле', '© 2026 Biruni Bridge'),
 ('© 2026 Biruni Bridge · партнёрские клиники в Стамбуле', '© 2026 Biruni Bridge'),
 ('Ваш файл рассматривает нужная специальность в партнёрской клинике.',
  'Ваш файл рассматривает нужная специальность университетской больницы Бируни, а мы в Biruni Bridge координируем этот разбор.'),
 # titles, headings, eyebrows
 ('Biruni Bridge | Иностранным пациентам — Партнёрская клиника', 'Biruni Bridge | Лечение в Стамбуле для иностранных пациентов'),
 ('Лечение в партнёрских клиниках Стамбула — ', 'Лечение в университетской больнице Бируни в Стамбуле — '),
 ('Сеть партнёрских клиник <span>в Стамбуле</span>', 'Университетская больница Бируни <span>в Стамбуле</span>'),
 ('Партнёрские клиники <span>в Стамбуле</span>', 'Больница Бируни <span>в Стамбуле</span>'),
 ('>Партнёрские клиники в Стамбуле<', '>Университетская больница Бируни, Стамбул<'),
 ('>Партнёрские клиники<', '>Университетская больница Бируни<'),
 ('Медицинские центры | больница партнёрской клиники', 'Медицинские центры | университетская больница Бируни'),
 ('Медицинские центры партнёрских клиник', 'Медицинские центры университетской больницы Бируни'),
 ('Специальности в партнёрских клиниках Стамбула.', 'Специальности университетской больницы Бируни в Стамбуле.'),
 ('Специальности партнёрских клиник', 'Специальности университетской больницы Бируни'),
 ('Помощь организуется в партнёрских клиниках Стамбула.', 'Помощь организуется в университетской больнице Бируни в Стамбуле.'),
 ('Партнёрская клиника: видео о больнице', 'Университетская больница Бируни: обзорное видео'),
 ('В координации с партнёрской клиники, Стамбул', 'В координации с университетской больницей Бируни, Стамбул'),
 ('Свяжитесь с командой для иностранных пациентов партнёрской клиники в Стамбуле',
  'Свяжитесь с командой Biruni Bridge для иностранных пациентов в Стамбуле'),
 ('в Стамбуле в партнёрской клинике в Стамбуле.', 'в Стамбуле, в университетской больнице Бируни.'),
 # privacy
 ('Партнёрская клиника в Стамбуле, Istanbul, Türkiye.', 'Университетская больница Бируни, Istanbul, Türkiye.'),
 ('Партнёрская клиника, которая вас лечит, является оператором данных',
  'Больница Бируни, где вы проходите лечение, является оператором данных'),
 # generic case forms
 ('Университетской партнёрской клинике', 'Университетской больнице Бируни'),
 ('re:([Вв]) партнёрской (?:клинике|больнице)', r'\1 больнице Бируни'),
 ('о партнёрской клинике', 'о больнице Бируни'),
 ('re:партнёрской (?:клиники|больницы)', 'больницы Бируни'),
 ('Партнёрская клиника', 'Больница Бируни'),
 # Latin hospital name inside Russian copy (brand «Biruni Bridge» and «Biruni Cell Therapy» stay Latin)
 ('re:([Бб]ольниц[аыеу]) Biruni(?! Cell| Bridge)', r'\1 Бируни'),
]

FR = [
 # Spanish word left in French breadcrumbs (visible + BreadcrumbList)
 ('Centres médicos', 'Centres médicaux'),
 ('Biruni Bridge est un facilitateur indépendant. Nous travaillons avec un réseau d’hôpitaux partenaires à Istanbul et vous accompagnons',
  'Chez Biruni Bridge, nous travaillons en coordination avec l’équipe de l’hôpital universitaire Biruni à Istanbul et vous accompagnons'),
 ('Biruni Bridge est un facilitateur indépendant qui travaille avec un réseau d’hôpitaux partenaires à Istanbul.',
  'Chez Biruni Bridge, nous travaillons en coordination avec l’équipe de l’hôpital universitaire Biruni à Istanbul.'),
 ('Biruni Bridge est un facilitateur indépendant qui travaille avec un réseau d’hôpitaux partenaires.',
  'Chez Biruni Bridge, nous travaillons en coordination avec l’équipe de l’hôpital universitaire Biruni.'),
 ('Biruni Bridge est le service des patients internationaux d’un hôpital partenaire à Istanbul.',
  'Chez Biruni Bridge, en coordination avec l’équipe de l’hôpital universitaire Biruni, nous accompagnons les patients internationaux à Istanbul.'),
 ('© 2026 Biruni Bridge · hôpitaux partenaires à Istanbul', '© 2026 Biruni Bridge'),
 ('Votre dossier est examiné par la spécialité concernée dans un hôpital partenaire.',
  'Votre dossier est examiné par la spécialité concernée de l’hôpital universitaire Biruni, et nous coordonnons cet examen chez Biruni Bridge.'),
 ('Biruni Bridge | Patients internationaux — un hôpital partenaire à Istanbul', 'Biruni Bridge | Coordination des patients internationaux à Istanbul'),
 ('Qui sommes-nous | Biruni Bridge – un hôpital partenaire à Istanbul', 'Qui sommes-nous | Biruni Bridge'),
 ('Des soins dans des hôpitaux partenaires à Istanbul', 'Des soins à l’hôpital universitaire Biruni à Istanbul'),
 ('Un réseau d’hôpitaux partenaires, <span>à Istanbul</span>', 'L’hôpital universitaire Biruni, <span>à Istanbul</span>'),
 ('Hôpitaux partenaires <span>à Istanbul</span>', 'L’hôpital universitaire Biruni <span>à Istanbul</span>'),
 ('>Hôpitaux partenaires<', '>Hôpital universitaire Biruni<'),
 ('>hôpitaux partenaires à Istanbul<', '>Hôpital universitaire Biruni, Istanbul<'),
 ('Découvrez l’intérieur de <span>un hôpital partenaire à Istanbul</span>', 'Découvrez l’intérieur de <span>l’hôpital universitaire Biruni</span>'),
 ('Centres médicaux | un hôpital partenaire à Istanbul', 'Centres médicaux | hôpital universitaire Biruni à Istanbul'),
 ('Centres médicaux dans des hôpitaux partenaires à Istanbul', 'Centres médicaux de l’hôpital universitaire Biruni à Istanbul'),
 ('Spécialités dans des hôpitaux partenaires à Istanbul.', 'Spécialités de l’hôpital universitaire Biruni à Istanbul.'),
 ('Spécialités dans des hôpitaux partenaires', 'Spécialités de l’hôpital universitaire Biruni'),
 ('Les soins sont organisés avec des hôpitaux partenaires à Istanbul.', 'Les soins sont organisés à l’hôpital universitaire Biruni à Istanbul.'),
 ('Les soins sont organisés dans un hôpital partenaire à Istanbul.', 'Les soins sont organisés à l’hôpital universitaire Biruni à Istanbul.'),
 ('Contactez l’équipe des patients internationaux d’un hôpital partenaire à Istanbul',
  'Contactez l’équipe Biruni Bridge des patients internationaux à Istanbul'),
 ('>un hôpital partenaire à Istanbul, Türkiye.', '>Hôpital universitaire Biruni, Istanbul, Türkiye.'),
 ('L’hôpital partenaire qui vous soigne est le responsable du traitement',
  'L’hôpital universitaire Biruni, où vous êtes soigné, est le responsable du traitement'),
 ('Le CAR-T est-il disponible en Turquie à un hôpital partenaire à Istanbul ?',
  'Le CAR-T est-il disponible en Turquie, à l’hôpital universitaire Biruni d’Istanbul ?'),
 ('re:(^|[>"])un hôpital partenaire à Istanbul :', r'\1L’hôpital universitaire Biruni :'),
 ('avec un hôpital partenaire à Istanbul', 'avec l’hôpital universitaire Biruni à Istanbul'),
 # generic
 ('re:(?:à|dans) un hôpital partenaire à Istanbul', 'à l’hôpital universitaire Biruni à Istanbul'),
 ('re:Dans un hôpital partenaire à Istanbul', 'À l’hôpital universitaire Biruni à Istanbul'),
 ('Dans un hôpital partenaire,', 'À l’hôpital universitaire Biruni,'),
 ('re:d([’\'])un hôpital partenaire', r'de l\1hôpital universitaire Biruni'),
 ('re:L([’\'])hôpital partenaire', r'L\1hôpital universitaire Biruni'),
 ('re:l([’\'])hôpital partenaire', r'l\1hôpital universitaire Biruni'),
 ('Un hôpital partenaire à Istanbul', 'L’hôpital universitaire Biruni à Istanbul'),
 ('Un hôpital partenaire', 'L’hôpital universitaire Biruni'),
]

H = 'Biruni یونیورسٹی ہسپتال'
UR = [
 ('Biruni Bridge ایک آزاد سہولت کار ہے۔ ہم استنبول میں پارٹنر ہسپتالوں کے نیٹ ورک کے ساتھ کام کرتے ہیں، اور',
  f'ہم Biruni Bridge میں استنبول کے {H} کی ٹیم کے ساتھ ہم آہنگی سے کام کرتے ہیں، اور'),
 ('Biruni Bridge ایک آزاد سہولت کار ہے اور استنبول میں پارٹنر ہسپتالوں کے نیٹ ورک کے ساتھ کام کرتا ہے۔',
  f'ہم Biruni Bridge میں استنبول کے {H} کی ٹیم کے ساتھ ہم آہنگی سے کام کرتے ہیں۔'),
 ('Biruni Bridge ایک آزاد سہولت کار ہے اور پارٹنر ہسپتالوں کے نیٹ ورک کے ساتھ کام کرتا ہے۔',
  f'ہم Biruni Bridge میں {H} کی ٹیم کے ساتھ ہم آہنگی سے کام کرتے ہیں۔'),
 ('Biruni Bridge استنبول میں استنبول کا ایک پارٹنر ہسپتال کی آزاد سہولت کاری ہے۔',
  f'ہم Biruni Bridge میں، {H} کی ٹیم کے ساتھ ہم آہنگی میں، استنبول آنے والے بین الاقوامی مریضوں کی رہنمائی کرتے ہیں۔'),
 ('ایک پارٹنر ہسپتال، استنبول کی آزاد سہولت کاری', f'استنبول میں {H} کی ٹیم کے ساتھ ہم آہنگی میں بین الاقوامی مریضوں کی رہنمائی'),
 ('© 2026 Biruni Bridge · استنبول کے پارٹنر ہسپتال', '© 2026 Biruni Bridge'),
 ('آپ کی فائل متعلقہ تخصص ایک پارٹنر ہسپتال میں دیکھتا ہے۔',
  f'آپ کی فائل {H} کا متعلقہ شعبہ دیکھتا ہے، اور ہم Biruni Bridge میں اس جائزے کو مربوط کرتے ہیں۔'),
 ('ہم فائل تخصص اور معالج ڈاکٹر کے پاس استنبول کے پارٹنر ہسپتال میں بھیجتے ہیں۔',
  f'ہم فائل استنبول کے {H} میں متعلقہ ماہر اور معالج ڈاکٹر کو بھیجتے ہیں۔'),
 ('Biruni Bridge | بین الاقوامی مریض — ایک پارٹنر ہسپتال، استنبول', 'Biruni Bridge | استنبول میں بین الاقوامی مریضوں کی رہنمائی'),
 ('ہمارے بارے میں | Biruni Bridge – ایک پارٹنر ہسپتال', 'ہمارے بارے میں | Biruni Bridge'),
 ('استنبول میں پارٹنر ہسپتالوں میں علاج', f'استنبول کے {H} میں علاج'),
 ('پارٹنر ہسپتالوں کا نیٹ ورک، <span>استنبول میں</span>', f'{H}، <span>استنبول میں</span>'),
 ('ایک پارٹنر ہسپتال <span>اندر سے دیکھیں</span>', f'{H} <span>اندر سے دیکھیں</span>'),
 ('علاج استنبول کے پارٹنر ہسپتالوں کے ساتھ ہوتا ہے۔', f'علاج استنبول کے {H} میں ہوتا ہے۔'),
 ('استنبول کے پارٹنر ہسپتالوں میں تخصصات۔', f'استنبول کے {H} کے طبی شعبے۔'),
 ('پارٹنر ہسپتالوں کی تخصصات', f'{H} کے طبی شعبے'),
 ('پارٹنر ہسپتالوں کے طبی مراکز', f'{H} کے طبی مراکز'),
 ('>استنبول کے پارٹنر ہسپتال<', f'>{H}، استنبول<'),
 ('ایک پارٹنر ہسپتال کی بین الاقوامی مریضوں کی ٹیم سے', 'Biruni Bridge کی بین الاقوامی مریضوں کی ٹیم سے'),
 ('>استنبول کا ایک پارٹنر ہسپتال، <', f'>{H}، <'),
 ('جو پارٹنر ہسپتال علاج کرتا ہے وہ اپنے KVKK نوٹس میں ڈیٹا کنٹرولر ہے۔',
  f'{H}، جہاں آپ کا علاج ہوتا ہے، اپنے KVKK نوٹس کے مطابق ڈیٹا کنٹرولر ہے۔'),
 ('کیا CAR-T ترکی میں ایک پارٹنر ہسپتال میں دستیاب ہے؟', f'کیا ترکی میں {H} میں CAR-T دستیاب ہے؟'),
 ('استنبول میں ایک پارٹنر ہسپتال اہل', f'استنبول کا {H} اہل'),
 # generic
 ('re:استنبول (?:میں|کے) ایک پارٹنر ہسپتال', f'استنبول کے {H}'),
 ('re:(?<!ترجیحی )(?:ایک )?پارٹنر ہسپتال(?!وں)', H),
 # «بیرونی» in Urdu reads as “external / foreign”: use the Latin hospital name used elsewhere on /ur/
 ('مفت جائزے کے لیے بیرونی ٹیم سے رابطہ کریں', 'مفت جائزے کے لیے Biruni ٹیم سے رابطہ کریں'),
 ('بیرونی ٹیم سے رابطہ کریں اور ڈونر کی', 'Biruni ٹیم سے رابطہ کریں اور ڈونر کی'),
 ('ہم Biruni Bridge میں، بیرونی ہسپتال کی ٹیم کے تعاون سے، سرجری', f'ہم Biruni Bridge میں، {H} کی ٹیم کے تعاون سے، سرجری'),
 ('بیرونی یونیورسٹی ہسپتال کا فزیوتھراپی', f'{H} کا فزیوتھراپی'),
 # Urdu calques: «تخصص» (Arabic “specialty”) and «علاجی» read as translated; use the usual Urdu wording
 ('ہم آپ کی فائل تخصص اور معالج ڈاکٹر کے پاس', 'ہم آپ کی فائل متعلقہ ماہر اور معالج ڈاکٹر کے پاس'),
 ('ہم فائل متعلقہ تخصص تک پہنچاتے ہیں', 'ہم فائل متعلقہ شعبے تک پہنچاتے ہیں'),
 ('میں متعلقہ تخصص تک پہنچاتے ہیں', 'میں متعلقہ شعبے تک پہنچاتے ہیں'),
 ('یا رپورٹ بھیجیں ہم درست تخصص تک پہنچائیں گے۔', 'یا رپورٹ بھیجیں، ہم اسے درست شعبے تک پہنچائیں گے۔'),
 ('<h4>تخصص کا جائزہ</h4>', '<h4>ماہرین کا جائزہ</h4>'),
 ('تخصص کے مطابق علاج', 'شعبے کے مطابق علاج'),
 ('<span class="eyebrow">تخصصات</span>', '<span class="eyebrow">طبی شعبے</span>'),
 ('<h2>متعلقہ تخصصات</h2>', '<h2>متعلقہ طبی شعبے</h2>'),
 ('آپ کا علاجی سفر، ', 'آپ کے علاج کا سفر، '),
 ('استنبول کے علاجی سفر کی تیاری کیسے کریں', 'استنبول میں علاج کے سفر کی تیاری کیسے کریں'),
 ('مجوزہ علاجی منصوبہ', 'علاج کا مجوزہ منصوبہ'),
 ('علاجی منصوبے پر اثر', 'علاج کے منصوبے پر اثر'),
 ('ایک علاجی منصوبے (پروٹوکول)', 'علاج کے ایک منصوبے (پروٹوکول)'),
 ('ایسے علاجی منصوبے کے تحت', 'علاج کے ایسے منصوبے کے تحت'),
 ('سوچے سمجھے علاجی راستے', 'علاج کے سوچے سمجھے راستے'),
]

# Persian: «بیرونی» alone reads as “external”; /fa/ writes the hospital and team as Latin «Biruni» (dominant form)
FA = [
 ('برای ارزیابی رایگان به تیم بیرونی پیام دهید', 'برای ارزیابی رایگان به تیم Biruni پیام دهید'),
 ('به تیم بیرونی پیام دهید و مشخصات اهداکننده', 'به تیم Biruni پیام دهید و مشخصات اهداکننده'),
 ('ما در Biruni Bridge، با هماهنگی تیم بیمارستان بیرونی، برنامه فیزیوتراپی', 'ما در Biruni Bridge، با هماهنگی تیم بیمارستان Biruni، برنامه فیزیوتراپی'),
 ('توانبخشی بیمارستان دانشگاهی بیرونی', 'توانبخشی بیمارستان دانشگاهی Biruni'),
]

# One /es/ for Spain and Latin America: neutral Spanish, both forms where the word differs
# (Mohamed, 30 Nov). Blood tests: «análisis de sangre» is understood on both sides; the cookie
# category «Analítica» stays.
ES = [
 ('re:\\bvisados\\b(?!/visas)', 'visados/visas'),
 ('re:\\b([Vv])isado\\b(?!/visa)', r'\1isado/visa'),
 ('re:\\b([Cc])oste\\b(?!/costo)', r'\1oste/costo'),
 ('Analítica completa y marcadores tumorales', 'Análisis de sangre completo y marcadores tumorales'),
 ('analítica reciente completa', 'análisis de sangre completo y reciente'),
 ('>Analítica completa<', '>Análisis de sangre completo<'),
]
