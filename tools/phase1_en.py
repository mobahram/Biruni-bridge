# English copy for Phase 1 decision pages. Voice: Biruni Bridge in coordination with the Biruni Hospital team.
from phase1_ar import SRC_NCI, SRC_ASTCT, SRC_NMDP, SRC_NCI_BMT, SRC_MFA, SRC_FDA_REMS, SRC_EBMT, SRC_TK_SA, SRC_TK_LY, SRC_FT_LY, SRC_DF_KE, SRC_HMPI, SRC_NICE
SRC_NEWS = '<a href="/en/news/car-t-updates-october-2026/">Biruni Bridge: CAR-T updates, October 2026</a>'
R = '<bdi dir="ltr">RIMQARTO®</bdi>'
O = '<bdi dir="ltr">OVIST™</bdi>'
WA = '<a href="https://wa.me/905368425597" data-wa>+90 536 842 55 97</a>'
EM = '<a href="mailto:info@birunibridge.com">info@birunibridge.com</a>'
START = ('Send your reports on WhatsApp (' + WA + '), by email (' + EM + ') or through <a href="#form">the form</a>, and a coordinator who speaks your language will contact you. '
         'You usually receive a proposed plan within 24 to 48 hours of a complete file.')
SRC_CART = ['Kim WS et al., Blood 2026, CRC01-01 phase 2 study.', 'Curocell official announcement, 25 February 2026.', 'Biruni Cell Therapy programme data, Biruni University Hospital.']
SRC_ONC = 'Biruni University Hospital Oncology Center brochure, 2026.'

PAGES = {}

PAGES['is-car-t-available-in-turkey'] = dict(
  title='Is CAR-T Therapy Available in Turkey? Answer and Steps | Biruni Bridge',
  meta='Yes. CAR-T therapy is available in Turkey through the Biruni Cell Therapy programme with RIMQARTO® and local GMP manufacturing. Who is assessed, timing, how to start.',
  h1='Is CAR-T therapy available in Turkey?',
  crumb='Is CAR-T available in Turkey?',
  lead=('Yes. CAR-T therapy is available in Turkey through the Biruni Cell Therapy programme at Biruni University Hospital in Istanbul, using ' + R +
        ', which is fully licensed in its country of origin, with local manufacturing to GMP standards (Good Manufacturing Practice). A multidisciplinary medical board decides whether the treatment suits each patient after reviewing the reports.'),
  sections=[
    dict(h='Where is CAR-T therapy available in Turkey?', b=(
      '<p>The treatment is delivered within the Biruni Cell Therapy programme, which brings together Biruni University, Biruni University Hospital and Technopark, with local GMP manufacturing through technology transfer from Curocell. '
      'Biruni Cell Therapy is the only licensed partner for ' + R + ' in Turkey, providing the technology within the approved regulatory framework. '
      'The programme is run jointly by the adult and pediatric bone marrow transplant centers together with hematology and medical oncology. We at Biruni Bridge, in coordination with the Biruni Hospital team, receive the files of international patients and accompany them from the first message.</p>')),
    dict(h='Which conditions are assessed for CAR-T therapy?', faq=True, b=(
      '<p>CAR-T is assessed mainly in blood cancers that have relapsed (returned after treatment) or are refractory (did not respond to treatment), including:</p>'
      '<ul><li>Large B cell lymphoma and follicular lymphoma</li><li>B cell acute lymphoblastic leukemia</li><li>Mantle cell lymphoma</li><li>Multiple myeloma</li></ul>')),
    dict(h='What makes RIMQARTO® distinctive?', faq=True, b=(
      '<p>' + R + ' is a T cell therapy directed at CD19 (a protein on the surface of B cells), developed by Curocell and granted full regulatory approval in South Korea in 2026. '
      'It uses the ' + O + ' platform, designed to reduce the PD-1 and TIGIT inhibitory signals so that T cells resist immune exhaustion and stay active for longer after infusion.</p>')),
    dict(h='What results have been published for RIMQARTO®?', faq=True, b=(
      '<p>In the pivotal phase 2 study CRC01-01 (Kim WS et al., Blood 2026), in adults with relapsed or refractory large B cell lymphoma after two or more lines of therapy:</p>'
      '<ul><li>Objective response rate (clear shrinkage of disease): 75.3%.</li><li>Complete response rate (no detectable disease): 67.1%.</li><li>No grade 4 cytokine release syndrome was reported in the study.</li></ul>')),
    dict(h='What is approved and what is still experimental?', faq=True, b=(
      '<p>Approved indications today cover specific B cell blood cancers: large B cell lymphoma, follicular lymphoma, mantle cell lymphoma, B cell acute lymphoblastic leukemia and multiple myeloma. '
      + R + ' received full regulatory approval in South Korea in 2026 after the pivotal CRC01-01 study. Areas still under study on the same platform are:</p>'
      '<ul><li>B cell acute lymphoblastic leukemia in adults: in clinical development.</li><li>Central nervous system lymphoma: within a pilot study.</li>'
      '<li>Severe lupus: an early study of what is called immune reset.</li><li>Solid tumours in general: CAR-T use remains mostly within clinical trials.</li></ul>')),
    dict(h='What is the latest CAR-T news in Turkey and worldwide?', faq=True, b=(
      '<p>In Turkey, ' + R + ' became available through the Biruni Cell Therapy programme with local GMP manufacturing after technology transfer from Curocell, and on 25 February 2026 Curocell announced that one of the first participants with large B cell lymphoma had kept a complete response for five years without relapse (a single case). '
      'Worldwide, the US Food and Drug Administration converted an accelerated approval into a full approval for a CAR-T therapy in mantle cell lymphoma in April 2026, a regulatory approval was reported in China for a CAR-T therapy targeting Claudin 18.2 in a solid tumour, and in October 2026 a pivotal study in T cell leukemia and lymphoma was expanded. '
      'See <a href="/en/news/car-t-updates-october-2026/">CAR-T updates (October 2026)</a>.</p>')),
    dict(h='Who decides whether CAR-T is right for me?', faq=True, b=(
      '<p>A multidisciplinary medical board decides case by case. It looks at the type and stage of disease, previous treatments and their results, current disease status, heart, kidney and liver function, any active infection and general fitness. '
      'After the review we explain the decision and the proposed plan in clear language.</p>')),
    dict(h='How long does the treatment take in Istanbul?', faq=True, b=(
      '<p>The period from cell collection (apheresis) to infusion is about 2 to 4 weeks, followed by monitoring in hospital, a stay near the center in the first weeks and long term follow up with your doctor at home. '
      'See <a href="/en/car-t-treatment-journey-turkey/">the CAR-T treatment journey in Turkey, step by step</a>.</p>')),
    dict(h='Are children and young people assessed for CAR-T in Turkey?', faq=True, b=(
      '<p>Yes. We receive reports for children and young people and refer them to the specialist team, as the pediatric bone marrow transplant center takes part in running the programme. A key condition assessed is B cell acute lymphoblastic leukemia after relapse or incomplete response to chemotherapy.</p>')),
    dict(h='How much does CAR-T therapy cost in Turkey?', faq=True, b=(
      '<p>The cost is set for each case after the reports are reviewed, because it follows the diagnosis, any bridging treatment, the length of monitoring and the stay. We give you a written estimate that shows what it includes. '
      'See <a href="/en/car-t-cost-turkey/">CAR-T cost in Turkey</a>.</p>')),
    dict(h='How do I start?', faq=True, b='<p>' + START + '</p>'),
  ],
  sources=SRC_CART + [SRC_NEWS, SRC_NCI],
  chips=['Hematology', 'Cellular therapy and CAR-T', 'Adult BMT', 'Pediatric BMT'],
  related=['car-t-cell-therapy-turkey', 'car-t-treatment-journey-turkey', 'car-t-vs-bmt-vs-chemotherapy', 'car-t-side-effects-crs-icans', 'car-t-cost-turkey', '/en/medical-centers/cellular-therapy/|Cellular therapy and CAR-T', '/en/medical-centers/hematology/|Hematology center'],
)

PAGES['car-t-cost-turkey'] = dict(
  title='CAR-T Cost in Turkey 2026: What It Covers | Biruni Bridge',
  meta='CAR-T cost in Turkey 2026: US and UK list prices for context, what our written estimate includes and excludes, and the factors that set the final amount.',
  h1='CAR-T therapy cost in Turkey, 2026',
  crumb='CAR-T cost',
  lead=('The cost of CAR-T therapy in Turkey is set for each patient after the file is reviewed, because it follows the diagnosis, any bridging treatment, the length of monitoring and the stay. '
        'We at Biruni Bridge, in coordination with the Biruni Hospital team, give you a written estimate showing what the amount includes and excludes before you travel.'),
  sections=[
    dict(h='Why don’t you publish a single CAR-T price?', faq=True, b='<p>Because every plan is built on the patient’s case: some patients need bridging therapy during manufacturing, others need longer monitoring or intensive care. After your reports are reviewed you receive a detailed written estimate for your case, not a general figure.</p>'),
    dict(h='What does CAR-T cost in other countries?', faq=True, b=(
      '<p>Published list prices for approved CAR-T products are high in the countries that publish them, and they cover the product alone, without the hospital stay and follow up:</p>'
      '<ul><li>United States: the list price of several approved products exceeded 500,000 USD in 2025, including 593,533 USD for Kymriah and 503,580 USD for Yescarta.</li>'
      '<li>United Kingdom: NICE states a list price of 282,000 GBP per infusion of Kymriah.</li></ul>'
      '<p>In those countries, hospital, monitoring and supportive medicine costs come on top of these prices.</p>')),
    dict(h='What does our CAR-T estimate include?', faq=True, b=(
      '<ul><li>Assessment before treatment: laboratory tests, imaging and heart and lung evaluation.</li><li>Collection of T cells by apheresis (separating cells from the blood with a dedicated machine).</li>'
      '<li>Local GMP manufacturing with identity, sterility, quality and traceability checks.</li><li>Lymphodepleting therapy (short, low dose chemotherapy that prepares the body before infusion).</li>'
      '<li>The infusion, the planned monitoring period in hospital, and the main supportive medicines.</li></ul>')),
    dict(h='Which items may be priced separately?', faq=True, b=(
      '<ul><li>Bridging therapy (temporary treatment that controls the disease during manufacturing) if the case needs it.</li><li>Intensive care or a longer stay if complications need extra treatment.</li>'
      '<li>The stay near the center after discharge, companion accommodation, transfers and air tickets.</li><li>Tests and imaging during follow up after you return home.</li></ul>'
      '<p>The written estimate names each of these items, so you know what the amount covers before you travel.</p>')),
    dict(h='What changes the cost of CAR-T therapy?', faq=True, b=(
      '<ul><li>The type, stage and activity of the disease on arrival.</li><li>Whether bridging therapy is needed, and which kind.</li>'
      '<li>The length of monitoring after infusion, and whether cytokine release syndrome or neurotoxicity occurs, and at what grade.</li><li>The length of the stay near the center and the number of companions.</li></ul>')),
    dict(h='Does insurance or a funding body cover CAR-T?', faq=True, b='<p>Coverage depends on the policy and the body. We send the medical report and the written estimate to your insurer or government funding body and coordinate prior approval before travel. See <a href="/en/international-insurance/">international insurance</a>.</p>'),
    dict(h='How do I get an estimate for my case?', faq=True, b='<p>' + START + '</p>'),
  ],
  sources=[SRC_HMPI, SRC_NICE] + SRC_CART[:1] + ['Each estimate is issued in writing by Biruni Bridge in coordination with the Biruni Hospital team after review of the medical file.'],
  chips=['Cellular therapy and CAR-T', 'Hematology', 'Adult BMT', 'Medical oncology'],
  related=['car-t-cell-therapy-turkey', 'is-car-t-available-in-turkey', 'car-t-treatment-journey-turkey', 'bone-marrow-transplant-cost-turkey', 'car-t-vs-bmt-vs-chemotherapy', '/en/international-insurance/|International insurance'],
)

PAGES['bone-marrow-transplant-cost-turkey'] = dict(
  title='Bone Marrow Transplant Cost in Turkey 2026 | Biruni Bridge',
  meta='Bone marrow transplant cost in Turkey from 15,000 EUR: autologous or donor transplant, length of stay, extra cost items and what the written quote covers.',
  h1='Bone marrow transplant cost in Turkey: autologous and donor transplant',
  crumb='Bone marrow transplant cost',
  lead=('Bone marrow transplant in Turkey starts from 15,000 EUR, and the final amount depends on the type of transplant (autologous or from a donor) and the length of stay. '
        'We at Biruni Bridge, in coordination with the Biruni Hospital team, send you a written quote after reviewing your file, showing what the amount includes.'),
  sections=[
    dict(h='How much does a bone marrow transplant cost in Turkey?', faq=True, b='<p>Bone marrow transplant starts from 15,000 EUR. This is a starting price for the category; we do not publish a split between autologous and donor transplant here, because the final figure is built on the plan the transplant team proposes after reviewing the file.</p>'),
    dict(h='How do autologous and donor transplants differ in cost?', faq=True, b=(
      '<p>In an autologous transplant the patient’s own cells are collected and returned after high dose treatment, so there are no donor costs and the stay is usually shorter. '
      'A donor (allogeneic) transplant adds HLA typing of potential donors, donor evaluation and collection, medicines to prevent graft versus host disease and a longer follow up period, so it usually costs more.</p>')),
    dict(h='How long is the stay for a bone marrow transplant?', faq=True, b=(
      '<ul><li>Autologous transplant: a hospital stay until engraftment (when the new cells start making blood), then close follow up before travel; usually the shorter option.</li>'
      '<li>Donor transplant: weeks in isolation rooms until engraftment, then a stay near the center until about day 100 after transplant if there are no complications.</li></ul>'
      '<p>The team sets the expected schedule for your case in the written plan.</p>')),
    dict(h='Which additional items may be priced separately?', faq=True, b=(
      '<ul><li>HLA typing of relatives, or a search for an unrelated donor in international registries.</li><li>The donor’s travel, stay, evaluation and cell collection.</li>'
      '<li>Blood products when needed, and intensive care if required.</li><li>Treatment of complications such as infection or graft versus host disease if they occur.</li>'
      '<li>The stay near the center after discharge, companion accommodation and transfers.</li></ul><p>The written quote names each of these items before you travel.</p>')),
    dict(h='What does the written quote include?', faq=True, b='<p>The quote states the proposed type of transplant, the medical stages included, the expected stay in and near the hospital, the main medicines and the items priced separately. It can be submitted to your funding body or insurer together with translated medical reports. See <a href="/en/international-insurance/">international insurance</a>.</p>'),
    dict(h='How do I get a quote for my case?', faq=True, b='<p>' + START + '</p>'),
  ],
  sources=[SRC_NCI_BMT, SRC_ONC, 'The starting price and each case quote are issued in writing by Biruni Bridge in coordination with the Biruni Hospital team.'],
  chips=['Adult BMT', 'Pediatric BMT', 'Hematology', 'Tissue typing laboratory'],
  related=['bone-marrow-transplant-turkey', 'hla-matching-bone-marrow-donor', 'pediatric-bone-marrow-transplant-turkey', 'car-t-cost-turkey', 'car-t-vs-bmt-vs-chemotherapy', '/en/medical-centers/bone-marrow-transplant/|Bone marrow transplant center'],
)

TABLE_EN = ('<div class="tscroll"><table class="ptable"><thead><tr><th>Point of comparison</th><th>Chemotherapy</th><th>Bone marrow transplant</th><th>CAR-T therapy</th></tr></thead><tbody>'
 '<tr><td>How it works</td><td>Medicines that target rapidly dividing cells</td><td>High dose conditioning, then an infusion of stem cells that rebuild blood and immunity</td><td>The patient’s T cells are reprogrammed to recognise a target on cancer cells</td></tr>'
 '<tr><td>Main indications</td><td>Most blood cancers and solid tumours at different stages</td><td>Acute leukemia, myeloma, some lymphomas, marrow failure and some inherited blood disorders</td><td>Specific B cell blood cancers after relapse or refractory disease</td></tr>'
 '<tr><td>Source of cells</td><td>No cells needed</td><td>The patient (autologous) or a matched donor (allogeneic)</td><td>The patient’s own cells, so no donor is needed</td></tr>'
 '<tr><td>Preparation and number of treatments</td><td>Repeated cycles over weeks or months</td><td>Conditioning, then one infusion</td><td>Short lymphodepletion, then usually one infusion</td></tr>'
 '<tr><td>Usual duration</td><td>Months of cycles, often day sessions or short admissions</td><td>Weeks in isolation until engraftment; after a donor transplant, a stay near the center until about day 100</td><td>About 2 to 4 weeks from cell collection to infusion, then monitoring and a stay near the center in the first weeks</td></tr>'
 '<tr><td>Main side effects</td><td>Low blood counts, nausea, hair loss</td><td>Infection, mucositis, and graft versus host disease after donor transplant</td><td>Cytokine release syndrome, ICANS neurotoxicity, low blood counts</td></tr>'
 '<tr><td>Follow up</td><td>Tests and imaging between and after cycles</td><td>Close then long term follow up, with vaccinations repeated after transplant</td><td>Close monitoring in the first weeks, then long term follow up of response and antibody levels</td></tr>'
 '<tr><td>Usual place in the plan</td><td>First line treatment in many cases</td><td>Consolidating response, high risk disease or marrow failure</td><td>After earlier lines of therapy in defined indications</td></tr>'
 '</tbody></table></div>')
PAGES['car-t-vs-bmt-vs-chemotherapy'] = dict(
  title='CAR-T vs Bone Marrow Transplant vs Chemotherapy | Biruni Bridge',
  meta='CAR-T therapy, bone marrow transplant and chemotherapy compared: how each works, source of cells, hospital stay, side effects, and when each is chosen in blood cancers.',
  h1='CAR-T therapy, bone marrow transplant or chemotherapy?',
  crumb='CAR-T, BMT and chemotherapy',
  lead=('None of the three is a general substitute for the others, because each has a defined place in the treatment plan for blood cancers. Chemotherapy is the first line in many cases, a transplant consolidates response or treats high risk disease, and CAR-T is usually considered after relapse or refractory disease.'),
  sections=[
    dict(h='Comparison table of the three options', b=TABLE_EN),
    dict(h='When is chemotherapy the first step?', faq=True, b=(
      '<p>In most newly diagnosed blood cancers, treatment starts with standard chemotherapy regimens, sometimes combined with antibody immunotherapy or targeted therapy. Many patients achieve a good response at this stage and do not need a transplant or cellular therapy.</p>')),
    dict(h='When is a bone marrow transplant considered?', faq=True, b=(
      '<p>An autologous transplant is considered, for example, in multiple myeloma and some lymphomas after response to chemotherapy, to deepen and extend the response. '
      'An allogeneic (donor) transplant is considered in high risk or relapsed acute leukemia, in marrow failure such as aplastic anemia, and in some inherited blood disorders such as thalassemia. '
      'See <a href="/en/hla-matching-bone-marrow-donor/">HLA typing and donor selection</a>.</p>')),
    dict(h='When is CAR-T therapy considered?', faq=True, b=(
      '<p>CAR-T is considered in specific B cell blood cancers after relapse or refractory disease, such as large B cell lymphoma, follicular lymphoma, mantle cell lymphoma, B cell acute lymphoblastic leukemia and multiple myeloma. '
      'In the CRC01-01 study of ' + R + ', the objective response rate was 75.3% and the complete response rate 67.1% in adults with large B cell lymphoma after two or more lines of therapy.</p>')),
    dict(h='Can CAR-T and a bone marrow transplant be combined?', faq=True, b=(
      '<p>Yes, a patient may receive both at different stages of the disease. CAR-T may follow a relapse after an earlier transplant, and an allogeneic transplant may follow a response to CAR-T in some leukemias. The multidisciplinary team sets the order according to the disease, its stage and previous treatments.</p>')),
    dict(h='Which one involves a shorter stay?', faq=True, b=(
      '<p>With CAR-T, the period from cell collection to infusion is about 2 to 4 weeks, followed by monitoring and a stay near the center in the first weeks. '
      'With an allogeneic transplant, the hospital stay usually lasts weeks until engraftment, followed by close follow up until about day 100 after transplant. An autologous transplant usually involves a shorter stay.</p>')),
    dict(h='How is the decision made in my case?', faq=True, b=(
      '<p>We refer your file to the multidisciplinary board of hematology, transplant, cellular therapy and medical oncology specialists, who study the exact diagnosis, molecular tests, previous treatments and your general condition, then propose the most suitable option and its order. ' + START + '</p>')),
  ],
  sources=SRC_CART[:1] + [SRC_NCI, SRC_NCI_BMT],
  chips=['Hematology', 'Cellular therapy and CAR-T', 'Adult BMT', 'Medical oncology'],
  related=['car-t-cell-therapy-turkey', 'bone-marrow-transplant-turkey', 'is-car-t-available-in-turkey', 'car-t-cost-turkey', 'bone-marrow-transplant-cost-turkey', '/en/news/gene-therapy-vs-car-t/|Gene therapy and CAR-T', '/en/medical-centers/hematology/|Hematology center'],
)

PAGES['car-t-treatment-journey-turkey'] = dict(
  title='CAR-T Treatment Journey in Turkey: Steps and Length of Stay | Biruni Bridge',
  meta='The CAR-T treatment journey in Turkey from sending reports to going home: assessment, cell collection, local GMP manufacturing, infusion, monitoring, stay and companion.',
  h1='The CAR-T treatment journey in Turkey, step by step',
  crumb='CAR-T treatment journey',
  lead=('The CAR-T journey in Istanbul has six steps, from assessment and cell collection to infusion and long term follow up. The period from cell collection to infusion is about 2 to 4 weeks, followed by monitoring in hospital and a stay near the center in the first weeks.'),
  sections=[
    dict(h='Before you travel: file review and proposed plan', b=(
      '<p>You send your reports to us; we organise them and refer them to the multidisciplinary board. You usually receive a proposed plan within 24 to 48 hours of a complete file, with a written estimate and the expected length of stay. '
      'We then arrange the medical invitation letter for the visa, airport pick up, accommodation for you and your companion, and interpreting.</p>')),
    dict(h='Step 1: assessment at the hospital', b='<p>On arrival you have blood tests, imaging and heart, lung and kidney evaluation, and the physician reviews the current status of the disease. The medical board confirms that the treatment is suitable before it begins.</p>'),
    dict(h='Step 2: collecting T cells (apheresis)', b='<p>You are connected to a machine that separates white cells from the blood and returns the rest of the blood to the body, in a session that usually takes a few hours. This step does not need general anesthesia.</p>'),
    dict(h='Step 3: local GMP manufacturing', b=(
      '<p>The cells are reprogrammed in a controlled sterile environment within the Biruni Cell Therapy programme, with four core checks: identity, the monitored sterile environment, quality and potency, and traceability from collection to infusion. '
      'During this period you may receive bridging therapy (temporary treatment that controls the disease) if your case needs it.</p>')),
    dict(h='Step 4: preparing for infusion', b='<p>A few days before infusion you receive a short course of low dose chemotherapy called lymphodepleting therapy, which prepares the body to receive the modified cells and helps them expand.</p>'),
    dict(h='Step 5: infusion and monitoring', b=(
      '<p>The cells are given as a single intravenous infusion, similar to a blood transfusion. You then stay under close monitoring so that cytokine release syndrome and neurotoxicity are detected early, with daily checks and intensive care available. '
      'See <a href="/en/car-t-side-effects-crs-icans/">CAR-T side effects: CRS and ICANS</a>.</p>')),
    dict(h='Step 6: recovery and long term follow up', b='<p>After discharge you stay near the hospital in the first weeks with regular follow up visits. When you return home we coordinate follow up with your local doctor, with response assessment by imaging and blood tests at the times the team sets, and infection precautions.</p>'),
    dict(h='How long will I stay in Istanbul for CAR-T?', faq=True, b='<p>The stay covers assessment and cell collection, then the manufacturing period (about 2 to 4 weeks from collection to infusion), then monitoring after infusion and a stay near the center in the first weeks. The team sets your expected schedule after reviewing your file and states it in the written plan.</p>'),
    dict(h='Do I need a companion?', faq=True, b='<p>Yes. An adult companion is required to stay with the patient throughout treatment and the stay near the hospital, because some symptoms can appear later and need quick assessment. We arrange suitable accommodation for the patient and the companion.</p>'),
    dict(h='Can I drive after the infusion?', faq=True, b='<p>You are advised not to drive or operate machinery for a period after infusion set by your physician, because neurological symptoms can occur. Since June 2025, the US Food and Drug Administration labels for these products advise avoiding driving for at least two weeks after infusion and staying near a healthcare facility for at least two weeks.</p>'),
    dict(h='How do I start?', faq=True, b='<p>' + START + '</p>'),
  ],
  sources=SRC_CART + [SRC_FDA_REMS, SRC_NCI],
  chips=['Cellular therapy and CAR-T', 'Hematology', 'Adult BMT', 'Intensive care'],
  related=['car-t-cell-therapy-turkey', 'is-car-t-available-in-turkey', 'car-t-side-effects-crs-icans', 'car-t-cost-turkey', '/en/patient-journey/|Patient journey', '/en/medical-centers/cellular-therapy/|Cellular therapy and CAR-T'],
)

PAGES['car-t-side-effects-crs-icans'] = dict(
  title='CAR-T Side Effects: Cytokine Release Syndrome and ICANS | Biruni Bridge',
  meta='What are cytokine release syndrome (CRS) and ICANS after CAR-T therapy? When they appear, how they are graded and treated, and what a companion watches for at home.',
  h1='CAR-T side effects: cytokine release syndrome (CRS) and ICANS neurotoxicity',
  crumb='Side effects: CRS and ICANS',
  lead=('The two main side effects of CAR-T therapy are cytokine release syndrome (CRS) and immune effector cell associated neurotoxicity syndrome (ICANS), which usually appear in the first days or weeks after infusion. '
        'This is why patients stay under close monitoring, and the team treats them according to established protocols at the first sign.'),
  sections=[
    dict(h='What is cytokine release syndrome (CRS)?', faq=True, b='<p>CRS is an inflammatory response that occurs when the modified cells become active and release large amounts of cytokines (messenger proteins of the immune system). It is a sign that the cells are working, but it needs careful monitoring. Signs include fever, chills, low blood pressure, a fast pulse and difficulty breathing or low oxygen.</p>'),
    dict(h='What is ICANS neurotoxicity?', faq=True, b='<p>ICANS stands for immune effector cell associated neurotoxicity syndrome. Signs include confusion, difficulty finding words or writing, drowsiness and tremor; seizures occur less often. It usually appears with CRS or a few days after it, and improves in most cases with treatment.</p>'),
    dict(h='When do these effects appear?', faq=True, b='<p>CRS usually appears within the first days after infusion, and ICANS usually within the first or second week. The first weeks are therefore the most important period of monitoring, in hospital and then nearby.</p>'),
    dict(h='How are CRS and ICANS graded?', faq=True, b='<p>The team uses the ASTCT international consensus system, which divides each into four grades. CRS is graded by temperature, blood pressure and the need for oxygen. ICANS is measured with the 10 point ICE score, which asks the patient each day about place and time, to name objects, write a sentence and count backwards, so that any early change is detected.</p>'),
    dict(h='How does the team treat CRS and ICANS?', faq=True, b=(
      '<ul><li>Supportive care: fluids, fever control, oxygen and continuous monitoring.</li><li>Tocilizumab (a medicine that blocks interleukin 6) for moderate or more severe CRS.</li>'
      '<li>Corticosteroids for ICANS and for CRS that does not respond.</li><li>Medicines to prevent seizures when needed, and intensive care for higher grades.</li></ul>')),
    dict(h='What do the RIMQARTO® data show on safety?', faq=True, b='<p>In the pivotal CRC01-01 study of ' + R + ', no grade 4 cytokine release syndrome was reported. The technology uses the ' + O + ' platform, designed to reduce the PD-1 and TIGIT inhibitory signals.</p>'),
    dict(h='What other effects follow CAR-T therapy?', faq=True, b='<p>Known effects include low blood counts for some weeks, a higher risk of infection, and lower antibody levels for a period because the treatment targets B cells. The team follows the blood tests, prescribes medicines to prevent infection and may give immunoglobulin when needed.</p>'),
    dict(h='What does a companion watch for after discharge?', faq=True, b='<p>Before discharge the companion learns the signs that need an immediate call to the team: fever, dizziness, shortness of breath, confusion, difficulty speaking, unusual drowsiness or tremor. This is why the patient stays near the center in the first weeks and is advised not to drive for a period set by the physician; since June 2025 the US Food and Drug Administration labels state at least two weeks.</p>'),
    dict(h='How do I start?', faq=True, b='<p>' + START + '</p>'),
  ],
  sources=SRC_CART[:1] + [SRC_ASTCT, SRC_FDA_REMS, SRC_NCI],
  chips=['Cellular therapy and CAR-T', 'Hematology', 'Intensive care', 'Neurology'],
  related=['car-t-cell-therapy-turkey', 'car-t-treatment-journey-turkey', 'is-car-t-available-in-turkey', 'car-t-vs-bmt-vs-chemotherapy', '/en/medical-centers/cellular-therapy/|Cellular therapy and CAR-T'],
)

HLA_SVG_EN = ('<figure style="margin:18px 0 6px"><svg viewBox="0 0 640 300" width="100%" role="img" aria-labelledby="hlaT hlaD" style="max-width:640px;display:block;background:#fff;border:1px solid var(--line);border-radius:16px">'
 '<title id="hlaT">How HLA is inherited and the chance that a sibling matches</title><desc id="hlaD">Each child inherits half of the HLA from the father and half from the mother. Of four possible combinations, one sibling fully matches the patient (25%), two are half matches (two in four) and one does not match (25%). Parents are always half matches.</desc>'
 '<g font-family="inherit" font-size="15" text-anchor="middle" fill="#0b2a4a">'
 '<text x="200" y="28" font-weight="700">Father</text><rect x="165" y="38" width="30" height="40" rx="6" fill="#0BA5C4"/><rect x="205" y="38" width="30" height="40" rx="6" fill="#7FD3E3"/><text x="180" y="64" fill="#fff" font-weight="700">A</text><text x="220" y="64" font-weight="700">B</text>'
 '<text x="440" y="28" font-weight="700">Mother</text><rect x="405" y="38" width="30" height="40" rx="6" fill="#F29F3D"/><rect x="445" y="38" width="30" height="40" rx="6" fill="#F7D08A"/><text x="420" y="64" fill="#fff" font-weight="700">C</text><text x="460" y="64" font-weight="700">D</text>'
 '<path d="M200 82 V112 M80 112 H560" stroke="#9fb3c8" stroke-width="2" fill="none"/><path d="M440 82 V112" stroke="#9fb3c8" stroke-width="2"/>'
 '<path d="M80 112 V138 M240 112 V138 M400 112 V138 M560 112 V138" stroke="#9fb3c8" stroke-width="2"/>'
 '<rect x="50" y="142" width="28" height="38" rx="6" fill="#0BA5C4"/><rect x="82" y="142" width="28" height="38" rx="6" fill="#F29F3D"/><text x="64" y="167" fill="#fff" font-weight="700">A</text><text x="96" y="167" fill="#fff" font-weight="700">C</text><text x="80" y="204" font-weight="700">Patient</text>'
 '<rect x="210" y="142" width="28" height="38" rx="6" fill="#0BA5C4"/><rect x="242" y="142" width="28" height="38" rx="6" fill="#F29F3D"/><text x="224" y="167" fill="#fff" font-weight="700">A</text><text x="256" y="167" fill="#fff" font-weight="700">C</text><text x="240" y="204">Full match</text><text x="240" y="224" font-size="13">25%</text>'
 '<rect x="370" y="142" width="28" height="38" rx="6" fill="#0BA5C4"/><rect x="402" y="142" width="28" height="38" rx="6" fill="#F7D08A"/><text x="384" y="167" fill="#fff" font-weight="700">A</text><text x="416" y="167" font-weight="700">D</text><text x="400" y="204">Half match</text><text x="400" y="224" font-size="13">25%, same for BC</text>'
 '<rect x="530" y="142" width="28" height="38" rx="6" fill="#7FD3E3"/><rect x="562" y="142" width="28" height="38" rx="6" fill="#F7D08A"/><text x="544" y="167" font-weight="700">B</text><text x="576" y="167" font-weight="700">D</text><text x="560" y="204">No match</text><text x="560" y="224" font-size="13">25%</text>'
 '<text x="320" y="270" font-size="14">Half matches among siblings: two in four; parents and children are always half matches</text>'
 '</g></svg><figcaption style="font-size:14px;margin-top:8px">Illustration: each letter stands for a set of HLA genes inherited from one parent.</figcaption></figure>')
PAGES['hla-matching-bone-marrow-donor'] = dict(
  title='HLA Typing for Bone Marrow Transplant: Donor Matching | Biruni Bridge',
  meta='What is HLA typing for bone marrow transplant? Full and half matches, the chance a sibling matches, registry donors, and what to send from home before travelling to Turkey.',
  h1='HLA typing for bone marrow transplant: tissue matching and donor selection',
  crumb='HLA typing and donor selection',
  lead=('HLA typing is a blood test that identifies proteins on the surface of cells, used to match the patient and the donor in an allogeneic bone marrow transplant. Each full sibling has about a 25% chance of being a full match, and parents and children are always half matched, so a patient often has a suitable donor within the family.'),
  sections=[
    dict(h='What is HLA and why does it matter in transplant?', faq=True, b='<p>HLA (human leukocyte antigens) are proteins the immune system uses to tell the body’s own cells from foreign cells. The closer the match between patient and donor, the lower the risk of graft rejection and of graft versus host disease (when donor cells attack the patient’s body). Each person inherits half of their HLA genes from the mother and half from the father.</p>' + HLA_SVG_EN),
    dict(h='Which loci does the laboratory test?', faq=True, b='<p>Testing is done at high resolution at HLA-A, HLA-B, HLA-C and HLA-DRB1, and HLA-DQB1 is often added. The match is expressed as the number of matching loci, such as 8 of 8 or 10 of 10.</p>'),
    dict(h='What types of donor are there?', faq=True, b=(
      '<ul><li>A fully matched brother or sister: usually the preferred option; each full sibling has about a 25% chance of a full match and a two in four chance of a half match.</li>'
      '<li>A half matched (haploidentical) donor: a parent, a child or a half matched sibling, with modern protocols to prevent graft versus host disease.</li>'
      '<li>An unrelated donor from international donor registries; the search and arrangements take longer.</li></ul>')),
    dict(h='Can HLA typing be done in my country before travel?', faq=True, b='<p>Yes. HLA typing for the patient, siblings and parents can be done at an accredited laboratory in your country, and the results sent to us with the reports. The transplant team reviews them and requests confirmatory typing in Istanbul before the transplant. This saves time, because donor selection starts before you arrive.</p>'),
    dict(h='What other tests come before choosing a donor?', faq=True, b='<p>The patient’s blood is tested for antibodies against the donor’s HLA (donor specific antibodies, DSA), because their presence can change the choice. The donor’s age, general health, blood group and infection tests are also considered, and the donor has a full medical examination before collection.</p>'),
    dict(h='How are cells collected from the donor?', faq=True, b='<p>The most common method is collecting stem cells from the blood by apheresis, after a few days of injections under the skin that move the cells from the marrow into the blood. Sometimes marrow is taken from the hip bone under anesthesia. Most donors return to their usual activities within days.</p>'),
    dict(h='Does the donor travel to Istanbul?', faq=True, b='<p>Yes. A family donor usually travels with the patient for testing and collection in Istanbul. We arrange the medical invitation letter for the visa for the patient, donor and companion, and their accommodation.</p>'),
    dict(h='Which documents should I send?', faq=True, b='<p>Your latest medical report with the diagnosis, the bone marrow biopsy report with cytogenetic or molecular tests, recent blood tests, a dated list of previous treatments, and HLA results for the patient and relatives if available. ' + START + '</p>'),
  ],
  sources=[SRC_NMDP, SRC_EBMT, SRC_NCI_BMT, SRC_ONC],
  chips=['Adult BMT', 'Pediatric BMT', 'Hematology', 'Tissue typing laboratory'],
  related=['bone-marrow-transplant-turkey', 'pediatric-bone-marrow-transplant-turkey', 'bone-marrow-transplant-cost-turkey', 'car-t-vs-bmt-vs-chemotherapy', '/en/medical-centers/bone-marrow-transplant/|Bone marrow transplant center'],
)

PAGES['pediatric-bone-marrow-transplant-turkey'] = dict(
  title='Pediatric Bone Marrow Transplant in Turkey: Family Guide | Biruni Bridge',
  meta='Pediatric bone marrow transplant in Turkey: conditions treated, parents and siblings as donors, the stages, length of stay, the family’s role, and what to send for review.',
  h1='Pediatric bone marrow transplant in Turkey: a guide for families',
  crumb='Pediatric BMT',
  lead=('Bone marrow transplants for children are performed at Biruni University Hospital in Istanbul, in a dedicated pediatric center with isolation rooms and a specialist team available around the clock. '
        'The team assesses your child’s case after reviewing the reports and explains the type of transplant and the suitable donor before you travel.'),
  sections=[
    dict(h='Which conditions are treated with transplant in children?', faq=True, b=(
      '<ul><li>High risk or relapsed acute lymphoblastic or acute myeloid leukemia.</li><li>Bone marrow failure, such as severe aplastic anemia.</li>'
      '<li>Inherited blood disorders, such as thalassemia major and sickle cell disease in selected cases.</li><li>Severe primary immunodeficiencies and some inherited metabolic disorders.</li>'
      '<li>Some solid tumours such as neuroblastoma, with an autologous transplant after high dose chemotherapy.</li></ul>')),
    dict(h='Who can donate for my child?', faq=True, b=(
      '<p>A fully matched brother or sister is usually the preferred option: each full sibling has about a 25% chance of a full match and a two in four chance of a half match. If there is none, parents are always half matched and one of them can be the donor with modern protocols, or a donor is sought in international registries. '
      'If the donor is another child in the family, an independent physician assesses them and their age and comfort are respected at every step. See <a href="/en/hla-matching-bone-marrow-donor/">HLA typing and donor selection</a>.</p>')),
    dict(h='What are the stages of a child’s transplant?', faq=True, b=(
      '<ol><li>Assessment and tests, including HLA typing for the child and family.</li><li>Placement of a central venous catheter so the child avoids repeated needles.</li>'
      '<li>Conditioning with chemotherapy, sometimes radiation.</li><li>Infusion of the stem cells into a vein, similar to a blood transfusion.</li>'
      '<li>The engraftment period in an isolation room until the new cells start making blood.</li><li>Discharge and close follow up, then long term follow up.</li></ol>')),
    dict(h='How long does the family stay in Istanbul?', faq=True, b='<p>With a donor transplant the child usually stays in hospital for weeks until engraftment, then the family stays near the center for close follow up until about day 100 after transplant. An autologous transplant is usually shorter. The team sets the expected schedule in the written plan.</p>'),
    dict(h='What is the parents’ role during the transplant?', faq=True, b='<p>One parent stays with the child during the admission and learns the rules of infection prevention, hygiene, safe nutrition and warning signs. We provide interpreting throughout the journey and arrange family accommodation near the hospital and transfers between the airport, accommodation and hospital.</p>'),
    dict(h='What happens after we return home?', faq=True, b='<p>We coordinate with your child’s doctor at home on a schedule of tests and visits set by the transplant team, and the child’s vaccinations are repeated after transplant on a dedicated schedule. The team remains available for remote consultation when needed.</p>'),
    dict(h='Can my child be assessed for CAR-T therapy?', faq=True, b='<p>Yes. The pediatric bone marrow transplant center takes part in running the CAR-T programme, and children and young people with B cell acute lymphoblastic leukemia after relapse or incomplete response are assessed. See <a href="/en/car-t-cell-therapy-turkey/">CAR-T cell therapy in Turkey</a>.</p>'),
    dict(h='Which documents should I send for my child?', faq=True, b='<p>The latest medical report with the diagnosis, the bone marrow biopsy report and genetic tests, recent blood tests, a dated list of previous treatments, HLA results for the child, siblings and parents if available, and the child’s weight and height. ' + START + '</p>'),
  ],
  sources=[SRC_NCI_BMT, SRC_NMDP, SRC_EBMT, SRC_ONC],
  chips=['Pediatric BMT', 'Pediatric hematology and oncology', 'Pediatric intensive care', 'Cellular therapy and CAR-T'],
  related=['bone-marrow-transplant-turkey', 'hla-matching-bone-marrow-donor', 'car-t-cell-therapy-turkey', 'bone-marrow-transplant-cost-turkey', '/en/medical-centers/pediatric-hematology-oncology/|Pediatric hematology and oncology', '/en/medical-centers/bone-marrow-transplant/|Bone marrow transplant center'],
  img='/assets/img/fac/child-exam.webp',
)

PAGES['second-opinion-turkey'] = dict(
  title='Medical Second Opinion from Istanbul: Step by Step Guide | Biruni Bridge',
  meta='How to request a medical second opinion from Istanbul for cancer and blood disorders: when to ask, documents, DICOM images and biopsy slides, who reviews it, what you get.',
  h1='A medical second opinion from Istanbul: a step by step guide',
  crumb='Medical second opinion',
  lead=('You can request a second opinion from Istanbul without travelling, by sending your reports and images to us so we can refer them to the specialist team at Biruni University Hospital. '
        'You usually receive a written proposed plan within 24 to 48 hours of a complete file, stating whether your case needs travel or can be followed at home.'),
  sections=[
    dict(h='When is a second opinion useful?', faq=True, b=(
      '<ul><li>After a new diagnosis of cancer or a serious blood disorder, before treatment starts.</li><li>When the disease returns after treatment or does not respond to it.</li>'
      '<li>When major surgery, a bone marrow transplant or CAR-T therapy is proposed.</li><li>When doctors disagree, or when you are told the options are exhausted.</li></ul>')),
    dict(h='Who reviews my file in Istanbul?', faq=True, b=(
      '<p>The relevant specialty reviews the file, and oncology cases are discussed at the multidisciplinary tumour board of medical oncology, radiation oncology, surgical oncology, pathology and radiology specialists. '
      'Professors at the Oncology Center include Prof. Dr. Özcan Yıldız and Prof. Dr. Mustafa Teoman Yanmaz in medical oncology, Prof. Dr. Metin Güden in radiation oncology and Prof. Dr. Burçak Yılmaz in nuclear medicine. '
      'Hematology, transplant and cellular therapy cases go to their specialist team.</p>')),
    dict(h='Which documents should I send?', faq=True, b=(
      '<p>Checklist before you send:</p><ul class="checks"><li><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5" /></svg><span>The latest medical report stating the diagnosis and stage.</span></li><li><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5" /></svg><span>The biopsy or pathology report, and immunohistochemistry, molecular and genetic results if available.</span></li><li><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5" /></svg><span>Imaging in DICOM format (the original scan files) with the reports: MRI, CT and PET/CT.</span></li><li><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5" /></svg><span>Recent blood tests.</span></li><li><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5" /></svg><span>A list of previous treatments with dates, doses and response.</span></li><li><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5" /></svg><span>Passport or ID, country of residence and a WhatsApp number for contact.</span></li></ul>')),
    dict(h='How do I send large DICOM files?', faq=True, b='<p>Ask the imaging center for a copy on a disc or USB drive, or a download link. Then send the link or a compressed file on WhatsApp or by email, and we send you a secure upload method for large files when needed.</p>'),
    dict(h='Does the team need the original biopsy slides?', faq=True, b='<p>In some cases the pathologist asks to review the slides or the paraffin tissue block again, especially in lymphoma and rare tumours, because a second reading can change the classification and the plan. We explain how to ship them if requested.</p>'),
    dict(h='When will I hear back?', faq=True, b='<p>You usually receive a proposed plan within 24 to 48 hours of a complete file; complex cases may take longer. If the team needs an extra document, we ask you for it on WhatsApp.</p>'),
    dict(h='What do I receive after the review?', faq=True, b='<p>You receive a written proposed plan setting out the team’s view of the diagnosis and suitable treatment options, whether further tests are needed, and whether you need to travel to Istanbul or can continue with your doctor. If the plan proposes treatment in Istanbul, we attach a written estimate and the expected length of stay.</p>'),
    dict(h='Can the team speak with my local doctor?', faq=True, b='<p>Yes. A conversation between the team and your treating doctor can be arranged to discuss the plan, and we send the report translated when needed, so your doctor stays a partner in the decision and in follow up.</p>'),
    dict(h='How do I start?', faq=True, b='<p>' + START + '</p>'),
  ],
  sources=[SRC_ONC, 'Biruni Bridge medical file intake procedure, in coordination with the Biruni Hospital team.'],
  chips=['Medical oncology', 'Hematology', 'Pathology', 'Radiology and nuclear medicine'],
  related=['/en/how-we-review-cases/|How we review medical cases', 'cancer-treatment-turkey', 'car-t-cell-therapy-turkey', 'bone-marrow-transplant-turkey', 'is-car-t-available-in-turkey', '/en/medical-centers/oncology/|Oncology center', '/en/patient-journey/|Patient journey'],
  img='/assets/img/petct.jpg',
)

def market(country, visa_html, flight_html, fund_html, meta, title, img, lang_line, flight_src=()):
    return dict(
      title=title, meta=meta,
      h1='CAR-T, bone marrow transplant and cancer care in Turkey for patients from ' + country,
      crumb='Patients from ' + country,
      lead=('We at Biruni Bridge, in coordination with the Biruni Hospital team, receive files from patients in ' + country + ' for CAR-T therapy with ' + R + ', bone marrow transplant and cancer treatment in Istanbul. '
            'You send your reports from ' + country + ' first, and receive a proposed plan and a written estimate before any travel.'),
      sections=[
        dict(h='Which treatments are available for patients from ' + country + '?', b=(
          '<ul><li>CAR-T therapy with ' + R + ' within the Biruni Cell Therapy programme with local GMP manufacturing, for specific blood cancers after relapse or refractory disease.</li>'
          '<li>Autologous and allogeneic bone marrow transplant for adults and children, in a unit with isolation rooms and a specialist team around the clock.</li>'
          '<li>Cancer treatment decided by a multidisciplinary tumour board, with nuclear medicine, robotic surgery and radiotherapy.</li></ul>')),
        dict(h='Do I need a visa to enter Turkey from ' + country + '?', faq=True, b=visa_html),
        dict(h='How do I travel from ' + country + ' to Istanbul?', faq=True, b=flight_html),
        dict(h='Do you work with funding bodies and insurers?', faq=True, b=fund_html),
        dict(h='Which language will the team use with me?', faq=True, b=lang_line),
        dict(h='How is follow up arranged after I return to ' + country + '?', faq=True, b='<p>We coordinate follow up with your local doctor and send them the translated medical report and the schedule of tests and visits. Follow up reviews take place remotely at the times the team sets, so you travel again only if the case requires it.</p>'),
        dict(h='Which documents should I send?', faq=True, b='<p>Your latest medical report with the diagnosis, the biopsy or pathology report, imaging in DICOM format with reports, recent blood tests, a dated list of previous treatments, and HLA results if a transplant is being considered. ' + START + '</p>'),
      ],
      sources=[SRC_MFA] + list(flight_src) + SRC_CART[:1] + [SRC_ONC],
      chips=['Cellular therapy and CAR-T', 'Adult BMT', 'Pediatric BMT', 'Medical oncology'],
      related=['car-t-cell-therapy-turkey', 'is-car-t-available-in-turkey', 'bone-marrow-transplant-turkey', 'car-t-cost-turkey', 'bone-marrow-transplant-cost-turkey', 'second-opinion-turkey', '/en/international-insurance/|International insurance', '/en/patient-journey/|Patient journey'],
      img=img,
    )

FUND = '<p>Yes. If your treatment is funded by a government body, an insurer or an employer, we send them the translated medical report and the written estimate in the format they require, and coordinate approval before travel. See <a href="/en/international-insurance/">international insurance</a>.</p>'
ARLANG = '<p>A coordinator who speaks Arabic contacts you from the first message, and medical interpreting is available at the hospital for appointments and procedures, so you understand every step and take part in decisions.</p>'
PAGES['patients-from-saudi-arabia'] = market('Saudi Arabia',
  visa_html='<p>No. Holders of ordinary Saudi passports are exempt from a visa for up to 90 days in any 180 day period, according to the Turkish Ministry of Foreign Affairs, and a passport valid for six months from arrival is advised. If the treatment plan needs a longer stay, we explain the right procedure before you travel, and we provide a medical invitation letter for the patient and companion when needed.</p>',
  flight_html='<p>There are regular direct flights to Istanbul from Riyadh, Jeddah, Dammam and Medina, taking about four hours from Riyadh and Jeddah and about three and a half hours from Medina. We arrange airport pick up, transfers to the accommodation and hospital, and suitable accommodation for the patient and companion.</p>',
  fund_html=FUND,
  meta='CAR-T, bone marrow transplant and cancer care in Turkey for patients from Saudi Arabia: visa free entry up to 90 days, direct flights, funding and follow up at home.',
  title='CAR-T and Bone Marrow Transplant in Turkey for Saudi Patients | Biruni Bridge',
  img='/assets/img/airport.jpg', lang_line=ARLANG, flight_src=[SRC_TK_SA])
PAGES['patients-from-libya'] = market('Libya',
  visa_html='<p>It depends on age. According to the Turkish Ministry of Foreign Affairs, holders of ordinary Libyan passports under 16 and over 45 are exempt from a visa for up to 90 days in any 180 day period, while those aged 16 to 45 need a visa from a Turkish mission; those among them with a valid Schengen, US, UK or Irish visa or residence permit can obtain a one month electronic visa. We send a medical invitation letter for the patient and companion to support the application.</p>',
  flight_html='<p>There are direct flights to Istanbul from Tripoli (Mitiga airport), Misrata and Benghazi, taking about three hours from Tripoli and Misrata and about two and a half hours from Benghazi. We arrange airport pick up, transfers to the accommodation and hospital, and suitable accommodation for the patient and companion.</p>',
  fund_html=FUND,
  meta='CAR-T, bone marrow transplant and cancer care in Turkey for patients from Libya: visa rules by age, direct flights from Tripoli and Benghazi, funding and follow up.',
  title='CAR-T and Bone Marrow Transplant in Turkey for Libyan Patients | Biruni Bridge',
  img='/assets/img/istanbul.jpg', lang_line=ARLANG, flight_src=[SRC_TK_LY, SRC_FT_LY])
PAGES['patients-from-kenya'] = market('Kenya',
  visa_html='<p>Yes. Holders of ordinary Kenyan passports need a visa from a Turkish mission before travel, according to the Turkish Ministry of Foreign Affairs. We send a medical invitation letter for the patient and companion to support the application, and we advise applying well before the travel date.</p>',
  flight_html='<p>There is a daily direct flight from Nairobi to Istanbul, taking about seven hours. We arrange airport pick up, transfers to the accommodation and hospital, and suitable accommodation for the patient and companion.</p>',
  fund_html='<p>Yes. If your treatment is funded by an insurer, an employer or a government body, we send them the medical report and the written estimate, and coordinate approval before travel. See <a href="/en/international-insurance/">international insurance</a>.</p>',
  meta='CAR-T, bone marrow transplant and cancer care in Turkey for patients from Kenya: visa and medical invitation letter, direct flights from Nairobi, funding and follow up.',
  title='CAR-T and Bone Marrow Transplant in Turkey for Kenyan Patients | Biruni Bridge',
  img='/assets/img/airport.jpg', flight_src=[SRC_DF_KE],
  lang_line='<p>A coordinator contacts you in English from the first message, and medical interpreting is available at the hospital for appointments and procedures, so you understand every step and take part in decisions.</p>')

# SEO title/meta (length tuned)
TITLES = {'is-car-t-available-in-turkey': 'Is CAR-T Available in Turkey? Answer and Steps | Biruni Bridge', 'car-t-treatment-journey-turkey': 'CAR-T Treatment Journey in Turkey, Step by Step | Biruni Bridge', 'car-t-side-effects-crs-icans': 'CAR-T Side Effects: CRS and ICANS Explained | Biruni Bridge', 'hla-matching-bone-marrow-donor': 'HLA Matching for Bone Marrow Transplant Donors | Biruni Bridge', 'pediatric-bone-marrow-transplant-turkey': 'Pediatric Bone Marrow Transplant in Turkey | Biruni Bridge', 'second-opinion-turkey': 'Medical Second Opinion from Istanbul: A Guide | Biruni Bridge', 'patients-from-saudi-arabia': 'CAR-T and BMT in Turkey from Saudi Arabia | Biruni Bridge', 'patients-from-libya': 'CAR-T and BMT in Turkey from Libya | Biruni Bridge', 'patients-from-kenya': 'CAR-T and BMT in Turkey from Kenya | Biruni Bridge'}
METAS = {'is-car-t-available-in-turkey': 'Yes. CAR-T therapy is available in Turkey through Biruni Cell Therapy with RIMQARTO® and local GMP manufacturing. Who is assessed, timing and how to start.', 'car-t-vs-bmt-vs-chemotherapy': 'CAR-T, bone marrow transplant and chemotherapy compared: how each works, source of cells, hospital stay, side effects and when each is chosen.', 'car-t-treatment-journey-turkey': 'The CAR-T journey in Turkey from sending reports to going home: assessment, cell collection, GMP manufacturing, infusion, monitoring and length of stay.', 'car-t-side-effects-crs-icans': 'Cytokine release syndrome (CRS) and ICANS after CAR-T: when they appear, how they are graded and treated, and what a companion watches for after discharge.', 'hla-matching-bone-marrow-donor': 'HLA typing for bone marrow transplant: full and half matches, the chance a sibling matches, registry donors, and what to send from home before you travel.', 'pediatric-bone-marrow-transplant-turkey': 'Pediatric bone marrow transplant in Turkey: conditions treated, parents and siblings as donors, stages, length of stay and what to send for your child.', 'second-opinion-turkey': 'How to request a medical second opinion from Istanbul for cancer and blood disorders: when to ask, which documents and images to send, what you receive.', 'patients-from-saudi-arabia': 'CAR-T, bone marrow transplant and cancer care in Turkey for patients from Saudi Arabia: entry without a visa up to 90 days, direct flights and follow up.', 'patients-from-libya': 'CAR-T, bone marrow transplant and cancer care in Turkey for patients from Libya: visa rules by age, direct flights from Tripoli and Benghazi, follow up.', 'patients-from-kenya': 'CAR-T, bone marrow transplant and cancer care in Turkey for patients from Kenya: visa and invitation letter, direct flights from Nairobi, and follow up.'}
for _k, _v in TITLES.items(): PAGES[_k]["title"] = _v
for _k, _v in METAS.items(): PAGES[_k]["meta"] = _v
