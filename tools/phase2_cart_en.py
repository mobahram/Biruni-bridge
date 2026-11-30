"""English CAR-T hub (/en/car-t-cell-therapy-turkey/) brought to parity with the live Arabic page
(RIMQARTO®, OVIST™, CRC01-01, 75.3% / 67.1%). Used by tools/phase2_trust.py."""
R = '<bdi dir="ltr">RIMQARTO®</bdi>'
O = '<bdi dir="ltr">OVIST™</bdi>'
DATE, DATE_EN = '2026-12-01', '1 December 2026'

TITLE = 'CAR-T Therapy in Turkey with RIMQARTO® | Biruni Bridge'
META = ('CAR-T cell therapy in Turkey with RIMQARTO®: local GMP manufacturing, CRC01-01 results and the '
        'timeline from cell collection to infusion at Biruni.')
H1 = f'CAR-T Cell Therapy in Turkey: Licensed {R} and GMP Manufacturing'
H1_PLAIN = 'CAR-T Cell Therapy in Turkey: Licensed RIMQARTO® and GMP Manufacturing'
LEAD = (f'CAR-T cell therapy is a personalised living medicine: the patient’s own T cells are reprogrammed in the laboratory to recognise cancer cells, '
        f'then returned to the body in a single infusion. Through the Biruni Cell Therapy programme, {R}, licensed in its country of origin, is available in Turkey '
        f'with local GMP manufacturing at Biruni University Hospital, and we at Biruni Bridge, in coordination with the Biruni Hospital team, accompany you through it.')
ATTR = f'Prepared by Biruni Bridge in coordination with the Biruni Hospital team. Last updated <time datetime="{DATE}">{DATE_EN}</time>.'

# (id, heading, body_html, is_faq)  ids mirror the Arabic page q1..q24
S = [
 ('What is CAR-T therapy and how does it recognise cancer?', f'''<p>Chimeric antigen receptor T cell therapy (CAR-T) marks a major step forward in treating blood cancers. It is a personalised living medicine: the patient’s own T cells (immune cells that defend the body) are reprogrammed in the laboratory to recognise and attack cancer cells, then returned to the body in a single infusion. It works in a completely different way from chemotherapy or radiotherapy. Many B cell blood cancers carry a surface marker called CD19. {R} cells are engineered to detect CD19 and act on the cells that carry it, which gives the immune system a precise address for targeting the tumour.</p>
<p>In selected relapsed or refractory blood cancers (cancers that have returned or have not responded to treatment), CAR-T has become a licensed and established part of modern cancer care worldwide, in particular for:</p>
<ul>
<li>Large B cell lymphoma and follicular lymphoma</li>
<li>B cell acute lymphoblastic leukaemia</li>
<li>Mantle cell lymphoma</li>
<li>Multiple myeloma</li>
</ul>''', False),
 (f'What sets {R} and the {O} platform apart?', f'''<p>{R} is a CAR-T cell therapy directed at CD19 and developed by Curocell. It is the first CAR-T therapy developed and made available locally in South Korea, where it received full regulatory approval in 2026. This means a clinically approved product in its country of origin.</p>
<p>One of the main challenges for conventional CAR-T therapies is that the cells can become exhausted and lose strength over time. To address this, the {O} platform was designed to reduce two inhibitory signals, PD-1 and TIGIT, so that the cells stay active for longer and support a more durable response:</p>
<table class="ptable">
<thead>
<tr><th>Point of comparison</th><th>Standard CAR-T therapy</th><th>{R} with the {O} platform</th></tr>
</thead>
<tbody>
<tr><td>Target recognition (CD19)</td><td>Recognises the cancer target</td><td>Recognises the same cancer target</td></tr>
<tr><td>Resistance to immune exhaustion</td><td>May tire under pressure</td><td>Resists exhaustion signals (PD-1 and TIGIT)</td></tr>
<tr><td>Durability of activity</td><td>Function may decline over time</td><td>Designed to stay active for longer</td></tr>
</tbody>
</table>''', False),
 (f'Documented clinical results of {R}', f'''<p>In the pivotal phase 2 clinical study (CRC01-01, published in Kim WS et al., Blood 2026), {R} showed strong response rates in adults with relapsed or refractory large B cell lymphoma who had received two or more previous lines of treatment, and it received full regulatory approval in its country of origin:</p>
<ul>
<li>Objective response rate (Objective Response): 75.3% of evaluable patients responded to treatment.</li>
<li>Complete response rate (Complete Response): 67.1% of patients had no detectable disease.</li>
<li>Safety profile: no cases of grade 4 cytokine release syndrome were reported in the study.</li>
<li>Long term durability signal: one of the first participants with large B cell lymphoma maintained a complete response for five years without relapse (a single individual case).</li>
</ul>''', False),
 ('Local GMP manufacturing at Biruni University Hospital', '''<p>The Biruni Cell Therapy programme works within an integrated ecosystem that brings together Biruni University, Biruni University Hospital and the Technopark, with local manufacturing to Good Manufacturing Practice (GMP) standards established through technology transfer from Curocell. Manufacturing goes through four core checks:</p>
<ol>
<li>Identity: confirming the identity of the cell product and that it matches the patient.</li>
<li>Controlled sterile environment: manufacturing in a monitored sterile environment.</li>
<li>Quality and potency: testing the quality and potency of the cells before release.</li>
<li>Traceability: tracking the product from cell collection to infusion.</li>
</ol>''', False),
 ('Four principles behind the programme', f'''<p>The programme rests on four principles that guide the choice of technology, the patient, the manufacturing standard and the way we communicate:</p>
<ul>
<li>The right technology: a licensed product, {R}, with the {O} platform designed to resist T cell exhaustion.</li>
<li>The right patient: a multidisciplinary medical board decides suitability for each case individually.</li>
<li>The right manufacturing standard: local GMP manufacturing through technology transfer from Curocell, with the four checks described above.</li>
<li>Transparent communication: we at Biruni Bridge, in coordination with the Biruni Hospital team, explain the steps and results in clear language.</li>
</ul>''', False),
 ('The treatment journey in six steps', '''<p>The period from cell collection (apheresis) to infusion takes about 2 to 4 weeks, followed by a period of monitoring in hospital and long term follow up. The journey has six steps:</p>
<ol>
<li>Evaluation and review of suitability by the multidisciplinary medical board.</li>
<li>Collection of T cells from the patient’s blood (apheresis).</li>
<li>Local GMP manufacturing to reprogramme the cells.</li>
<li>Preparation for the infusion.</li>
<li>The infusion, with the patient kept under close monitoring for a set period.</li>
<li>Recovery and long term follow up: tracking the response over time, with infection precautions and continued monitoring.</li>
</ol>''', False),
 ('Future research areas and patient centred care', '''<p>The same CAR-T platform is being studied in other conditions that are still at early investigational stages, including:</p>
<ul>
<li>Leukaemia: B cell acute lymphoblastic leukaemia in adults (in clinical development).</li>
<li>Central nervous system lymphoma: within a pilot study (Pilot Study).</li>
<li>Autoimmune diseases: severe lupus, in an early study of what is known as an “immune reset” outside cancer.</li>
</ul>
<p>For your peace of mind, from the first enquiry to long term follow up, we at Biruni Bridge, in coordination with the Biruni Hospital team, accompany you at every step through a single point of contact.</p>''', False),
 ('Is CAR-T therapy suitable for every patient?', '<p>No. A multidisciplinary medical board decides whether the treatment suits each case individually, based on the type of disease, previous treatments and general health.</p>', True),
 ('How long does the treatment journey take?', '<p>The period from cell collection to infusion takes about 2 to 4 weeks, followed by a period of monitoring in hospital and follow up over the long term.</p>', True),
 (f'Is {R} approved in Turkey?', f'<p>{R} received full approval in its country of origin (South Korea, 2026), and Biruni Cell Therapy is its only licensed partner in Turkey, providing this technology within the approved regulatory framework.</p>', True),
 ('What are the main risks of the treatment?', '<p>The main risks include cytokine release syndrome, temporary neurological effects, low blood counts and the risk of infection. These are known risks, and they are managed through close medical monitoring.</p>', True),
 ('Will I need to stay in hospital?', '<p>Yes. The treatment requires a period of monitoring in hospital after the infusion, so that any early side effects can be managed quickly.</p>', True),
 (f'What makes {R} different from conventional CAR-T therapies?', f'<p>{R} is built on the {O} platform, designed to reduce the inhibitory signals PD-1 and TIGIT so that the T cells resist exhaustion and keep working after the infusion.</p>', True),
 ('How long do I stay in Istanbul for CAR-T therapy?', '<p>The length of stay depends on the product, your response and any side effects. Patients are usually monitored closely near the treatment centre during the first weeks after the infusion, then followed remotely together with their local doctor. The team sets an expected schedule after the evaluation, and hotel or hospital accommodation is available for the patient and a companion.</p>', True),
 ('How much does CAR-T treatment cost in Turkey?', '<p>The cost depends on the product, the diagnosis, the length of stay and the care needed, so there is no single price. We at Biruni Bridge provide a written estimate for each case after reviewing your reports. Ask what the estimate includes, such as the hospital stay, medicines, monitoring, accommodation and transfers, so you can compare options accurately.</p>', True),
 ('What documents do I send, and when will I hear back?', '<p>Send your latest medical report, imaging reports (DICOM images preferred), the biopsy or pathology report, recent blood tests and a dated list of previous treatments. A coordinator who speaks your language contacts you, and you usually receive a proposed plan within 24 to 48 hours of receiving a complete file; complex cases may take longer.</p>', True),
 ('How do I start, and what travel support is available?', '<p>Send your reports on WhatsApp (<a href="WAHREF" data-wa>+90 536 842 55 97</a>), by email (<a href="mailto:info@birunibridge.com">info@birunibridge.com</a>) or through <a href="#form">the form</a>. Your coordinator arranges interpreting, the medical invitation letter for the visa, airport pickup and transfers, accommodation for the patient and companion, and continued care with your local doctor after you return.</p>', True),
 ('How is CAR-T cell therapy different from chemotherapy?', '<p>Chemotherapy uses drugs that act on rapidly dividing cells and is usually given in repeated cycles. CAR-T therapy works differently: the patient’s own T cells (a type of immune cell) are modified in a laboratory so that they recognise a specific target on the surface of cancer cells, then returned to the patient, usually as a single infusion. A short course of low dose chemotherapy called lymphodepleting chemotherapy (which prepares the body to receive the modified cells) is normally given first. CAR-T is therefore not a general replacement for chemotherapy; it is considered for specific indications, often after earlier lines of treatment. For more background, read <a href="/en/news/gene-therapy-vs-car-t/">Gene therapy and CAR-T: how they differ</a>.</p>', True),
 ('How is CAR-T different from a bone marrow transplant, and can a patient have both?', '<p>In a bone marrow transplant (a transplant of blood forming stem cells), the patient receives high dose conditioning treatment followed by an infusion of stem cells, either their own (autologous transplant) or from a donor (allogeneic transplant). The CAR-T products used in routine clinical practice are usually made from the patient’s own T cells, so no matched donor is needed. Some patients receive both treatments at different stages of their illness, and the multidisciplinary team decides the order based on the type of disease, its stage and previous treatment. See the <a href="/en/medical-centers/bone-marrow-transplant/">Bone Marrow Transplant Center</a>.</p>', True),
 ('What is cytokine release syndrome, and how does the medical team manage it?', '<p>Cytokine release syndrome (CRS) is an inflammatory reaction that occurs when the modified cells become active and release large amounts of cytokines (messenger proteins of the immune system). Its signs include fever, low blood pressure, a fast heart rate and breathing difficulty, usually within the first days or weeks after the infusion. It can be accompanied or followed by immune effector cell associated neurotoxicity syndrome (ICANS), which may cause confusion and difficulty speaking or writing, and less often seizures. The patient therefore stays under close monitoring after the infusion, and the team follows established protocols that include supportive care and, when needed, medicines such as tocilizumab (a medicine that blocks interleukin 6) and corticosteroids. Your doctor explains these risks in detail before any decision.</p>', True),
 ('Is CAR-T cell therapy used for solid tumours such as breast or lung cancer?', f'<p>The {R} indications described on this page concern the blood cancers listed above, not solid tumours. As of this page’s last update, the CAR-T indications approved by the FDA and EMA concern certain blood cancers, such as some lymphomas, B cell acute lymphoblastic leukaemia and multiple myeloma. In solid tumours, its use is still mostly within clinical trials, so it is not usually offered as a standard option for breast, lung or bowel cancer. The <a href="/en/medical-centers/oncology/">Oncology Center</a> can review the options that suit your case, and we follow new developments in <a href="/en/news/car-t-updates-october-2026/">CAR-T updates: common questions (October 2026)</a>.</p>', True),
 ('Can children and young adults receive CAR-T cell therapy?', f'<p>Yes, a child’s case can be evaluated. We at Biruni Bridge, in coordination with the Biruni Hospital team, receive the reports of children and young adults and pass them to the relevant specialists for evaluation. At Biruni Hospital, the CAR-T programme is run jointly by the Adult and Pediatric Bone Marrow Transplant Centers together with the Hematology and Medical Oncology departments. The pivotal CRC01-01 study of {R} was conducted in adults with relapsed or refractory large B cell lymphoma. Among the conditions the medical board evaluates is B cell acute lymphoblastic leukaemia (B-ALL) in children and adults, where this treatment is considered for children and young adults whose disease has returned after chemotherapy or has not responded to it completely. International approvals for this indication cover patients up to 25 years of age, and Biruni Hospital does not state an age limit of its own. An evaluation does not mean that the treatment will necessarily be given: the multidisciplinary team decides whether it is suitable after reviewing the reports, and the family is involved at every step. See <a href="/en/medical-centers/pediatric-hematology-oncology/">Pediatric hematology and oncology</a>.</p>', True),
 ('Do I need a companion during treatment, and are there restrictions after the infusion?', '<p>An adult companion is usually asked to stay with the patient throughout treatment and during the stay near the hospital after discharge, because some side effects can appear later and need prompt assessment. Patients are also advised not to drive or operate machinery for a period after the infusion set by the doctor, because neurological symptoms are possible. The team sets how long you stay near the hospital and the follow up schedule for each patient.</p>', True),
 ('How do we at Biruni Bridge support you through CAR-T treatment?', '<p>We at Biruni Bridge, in coordination with the Biruni Hospital team, receive and organise your medical reports, pass them to the multidisciplinary team for review, and then explain the proposed treatment plan and its steps in clear language. We help with travel, accommodation and interpreting, and with coordinating follow up with your own doctor after you return. Our aim is that your decision rests on accurate information and mutual trust. Contact the Biruni team through the <a href="#form">medical report form</a>.</p>', True),
]

SOURCES = [
 'Kim WS et al., Blood 2026, CRC01-01 phase 2 study.',
 'Curocell official announcement, 25 February 2026 (the individual case with a complete response lasting five years).',
 'Biruni Cell Therapy programme data at Biruni University Hospital, as given in the approved source material for this page.',
 '<a href="https://www.fda.gov/vaccines-blood-biologics/cellular-gene-therapy-products/what-gene-therapy" rel="noopener noreferrer" target="_blank" dir="ltr">FDA. What is Gene Therapy?</a>',
 '<a href="https://www.fda.gov/vaccines-blood-biologics/cellular-gene-therapy-products" rel="noopener noreferrer" target="_blank" dir="ltr">FDA. Cellular &amp; Gene Therapy Products</a>',
 '<a href="https://www.cancer.gov/about-cancer/treatment/research/car-t-cells" rel="noopener noreferrer" target="_blank" dir="ltr">National Cancer Institute. CAR T Cells: Engineering Patients\' Immune Cells to Treat Their Cancers</a>',
 '<a href="https://www.cancer.gov/about-cancer/treatment/types/immunotherapy/t-cell-transfer-therapy" rel="noopener noreferrer" target="_blank" dir="ltr">National Cancer Institute. T-cell Transfer Therapy</a>',
 '<a href="https://www.ema.europa.eu/en/human-regulatory-overview/advanced-therapy-medicinal-products-overview" rel="noopener noreferrer" target="_blank" dir="ltr">European Medicines Agency. Advanced therapy medicinal products: Overview</a>',
]

SPEC = ('<div class="specblock"><h2>Specialties involved</h2><p>Your file is reviewed by the relevant specialty at Biruni University Hospital, and we at Biruni Bridge coordinate that review.</p>'
        '<div class="chips"><span class="chip">Hematology</span><span class="chip">Cellular therapy and CAR-T</span><span class="chip">Adult bone marrow transplant</span></div>'
        '<p class="note">The hospital team assigns your treating physician after reviewing your reports, and we share their details with you during coordination.</p></div>')

RELATED = [
 ('/en/car-t-cost-turkey/', 'CAR-T cost'), ('/en/is-car-t-available-in-turkey/', 'Is CAR-T available in Turkey?'),
 ('/en/car-t-treatment-journey-turkey/', 'CAR-T treatment journey'), ('/en/car-t-side-effects-crs-icans/', 'Side effects: CRS and ICANS'),
 ('/en/car-t-vs-bmt-vs-chemotherapy/', 'CAR-T, BMT and chemotherapy'), ('/en/second-opinion-turkey/', 'Medical second opinion'),
 ('/en/news/gene-therapy-vs-car-t/', 'Gene therapy and CAR-T: how they differ'), ('/en/news/car-t-updates-october-2026/', 'CAR-T updates: common questions (October 2026)'),
 ('/en/medical-centers/cellular-therapy/', 'Cellular therapy and CAR-T'), ('/en/medical-centers/oncology/', 'Oncology Center'),
 ('/en/cancer-treatment-turkey/', 'Cancer treatment in Turkey'), ('/en/medical-centers/surgical-oncology/', 'Surgical oncology'),
 ('/en/medical-centers/bone-marrow-transplant/', 'Bone Marrow Transplant'), ('/en/bone-marrow-transplant-turkey/', 'Bone marrow transplant in Turkey'),
 ('/en/medical-centers/hematology/', 'Hematology Center'), ('/en/medical-centers/pediatric-hematology-oncology/', 'Pediatric hematology and oncology'),
 ('/en/medical-centers/', 'Medical centres'), ('/en/patient-journey/', 'Patient journey'), ('/en/faq/', 'FAQ'), ('#form', 'Contact the Biruni team'),
]

THERAPY_DESC = ('A CAR-T cell therapy directed at CD19, developed by Curocell with the OVIST™ platform, offered in Turkey through the Biruni Cell Therapy programme with local GMP manufacturing.')
