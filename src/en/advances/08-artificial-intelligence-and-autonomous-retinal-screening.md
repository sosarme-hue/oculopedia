---
title: Artificial intelligence and autonomous retinal screening
desc: Artificial intelligence systems that read retinal photographs without an eye specialist and decide whether a person with diabetes should be referred: IDx-DR (LumineticsCore), EyeArt and others, their studies, sensitivity and specificity figures, limitations and regulation in the USA, Europe, Spain and the UK.
img: noveda-inteligencia-artificial-y-r
img_alt: Retinal photograph on screen being analysed by software
img_pie: Artificial intelligence can read photographs of the back of the eye, but it does not replace a full eye examination.
health: si
grupo: Recent advances
rel: pruebas/inteligencia-artificial-en-el-cribado-ocular, pruebas/retinografia-y-cribado-de-retinopatia-diabetica, enfermedades/retinopatia-diabetica, guias/cribado-de-retinopatia-diabetica-en-espana, novedades/oculomica-la-retina-como-ventana-a-la-salud
---
**In brief**

- **What it is:** **Deep learning** software that analyses a [retinal photograph](../../pruebas/retinografia-y-cribado-de-retinopatia-diabetica/) and, without a specialist reading it, gives a result: **refer** or **rescreen in 12 months**. It is used mainly for [diabetic retinopathy](../../enfermedades/retinopatia-diabetica/).
- **What it has shown:** The first autonomous system authorised by the FDA (IDx-DR, **April 2018**) detected more-than-mild retinopathy with a **sensitivity of 87%** and a **specificity of 91%** in 900 people seen in primary care (Abràmoff, *npj Digital Medicine*, 2018). Other systems, such as EyeArt, exceed 90% sensitivity.
- **Current status:** Several are authorised and reimbursed in the USA; in Europe several carry a CE mark. In Spain they are used in some regional programmes, generally to support human graders; the NHS screening programme has evaluated automated grading for years.
- **What we still need to know:** Whether it improves health outcomes (less sight loss), how it performs in populations different from those it was trained on, who is liable for errors, and how to comply with the new European AI rules.

## Why it is needed

Diabetes affects around **589 million** adults worldwide (International Diabetes Federation Atlas, 11th edition, 2025). According to the meta-analysis by Teo and colleagues (*Ophthalmology*, 2021), about **22%** of people with diabetes have retinopathy: around **103 million** in 2020, possibly **160 million** by 2045. [Diabetic retinopathy](../../enfermedades/retinopatia-diabetica/) and [diabetic macular oedema](../../enfermedades/edema-macular-diabetico/) cause no pain or symptoms until late stages, which is why guidelines recommend **regular screening** with fundus photography (see [diabetes and the eyes](../../enfermedades/diabetes-y-ojos/)).

The bottleneck is **reading the photographs**: each image needs an ophthalmologist, optometrist or trained grader. In many places more than half of people with diabetes do not have their annual screening. AI promises to read images in seconds, at the GP surgery or pharmacy, and to focus specialists on the people who really need them.

## How it works

1. A professional (nurse, technician, optometrist) takes **two photographs of each eye**, usually with a non-mydriatic camera; with small pupils or cataract, dilation may be needed.
2. The software first checks that the images are **gradable**; if not, it asks for them to be retaken.
3. A neural network trained on hundreds of thousands of expert-graded photographs returns a result in under a minute: **more-than-mild retinopathy** (refer to an ophthalmologist) or **negative** (rescreen in 12 months). Some systems also detect **vision-threatening retinopathy** or macular oedema.

**"Autonomous"** means the result is not checked by a doctor before it is given to the patient. **"Assistive"** means the AI flags or prioritises images but a person decides (see [artificial intelligence in eye screening](../../pruebas/inteligencia-artificial-en-el-cribado-ocular/)).

## Key studies

| System and study | Population | Result |
|---|---|---|
| **Gulshan**, *JAMA*, 2016 (Google algorithm) | About 12,000 retinal photographs from the USA and India (validation) | Sensitivity ~97% and specificity ~93% for referable retinopathy in retrospective images |
| **IDx-DR**, Abràmoff, *npj Digit Med*, 2018 | 900 people with diabetes, 10 US primary care sites (prospective) | Sensitivity **87.2%**, specificity **90.7%**; gradable images in 96% |
| **EyeArt**, Ipp, *JAMA Netw Open*, 2021 | About 900 people in US primary care and eye clinics (prospective) | Sensitivity around **96%** and specificity around **86-88%** for more-than-mild retinopathy |
| **ARDA** (Google), Ruamviboonsuk, *Lancet Digit Health*, 2022 | Thousands of people in Thailand's national programme (prospective) | Accuracy similar to or better than the programme's graders |
| **ACCESS**, Wolf, *Nature Communications*, 2024 | Young people aged 8-21 with diabetes (randomised) | With AI in the diabetes clinic, **100%** completed the exam versus **22%** referred to eye care |

Sensitivity shows how many people with disease are picked up; specificity, how many without disease are correctly cleared. For screening, the critical point is **not missing severe cases**: in the prospective studies, vision-threatening retinopathy was detected with high sensitivity.

### The real-world lesson

A qualitative study in clinics in Thailand (Beede and colleagues, 2020) showed that outside the lab, **lighting, image quality and internet connection** led the system to reject many images, with extra journeys and frustration for patients. AI works only as well as the pathway it sits in.

## Current status (December 2026)

- **USA**: the FDA authorised IDx-DR (now **LumineticsCore**) in **April 2018**, the first autonomous AI device in any specialty; **EyeArt** (2020) and others followed. There is a dedicated billing code for the autonomous exam, and the American Diabetes Association's *Standards of Care* accept autonomous AI as an alternative for screening.
- **European Union**: several systems carry a **CE mark** as medical devices. The **EU AI Act** (Regulation (EU) 2024/1689) classifies them as **high-risk**, with transparency, human oversight and data governance obligations phased in between 2025 and 2027, on top of the Medical Device Regulation.
- **Spain**: [diabetic retinopathy screening](../../guias/cribado-de-retinopatia-diabetica-en-espana/) with non-mydriatic photography is widespread in primary care, graded by GPs, ophthalmologists or trained optometrists depending on the region. Spanish groups have developed and validated their own algorithms, and some regions use them as **support** or to filter normal images; we are not aware of widespread autonomous use.
- **United Kingdom**: the NHS Diabetic Eye Screening Programme has evaluated automated systems for years (Tufail and colleagues, *Ophthalmology*, 2017) as a way to reduce the human grading workload.

### Who does what

**Nurses** and primary care technicians take the photographs and explain the result; the **GP** manages blood glucose and blood pressure, which are the real preventive treatment; the **optometrist** can detect and refer; the **ophthalmologist** confirms the diagnosis with [dilated fundus examination](../../pruebas/fondo-de-ojo-y-dilatacion-de-la-pupila/) and [OCT](../../pruebas/tomografia-de-coherencia-optica/), and treats (laser, [intravitreal injections](../../tratamientos/inyecciones-intravitreas/)).

## Limitations and risks

**Important:** a "negative" AI result refers only to diabetic retinopathy. Most of these programs **do not look for** [glaucoma](../../enfermedades/glaucoma-vision-general/), [AMD](../../enfermedades/degeneracion-macular-asociada-a-la-edad/), [choroidal naevi](../../enfermedades/nevus-coroideo/) or other lesions, and they do not replace a full eye examination.

- **Ungradable images**: cataract, small pupils or different cameras reduce performance.
- **Training bias**: an algorithm trained in one population may perform worse in another (ethnicity, camera type, prevalence).
- **False positives**: lead to unnecessary referrals and overloaded clinics.
- **Automation bias**: over-trusting the machine and no longer looking.
- **Liability**: who is responsible for an error (manufacturer, provider, professional) is not fully settled; some companies have accepted liability for autonomous diagnosis.
- **Data protection**: retinal images are health and biometric data.

**Warning signs:** with or without screening, seek help the same day for **sudden loss of vision**, a **shadow or curtain**, or many **new floaters** (see [sudden loss of vision](../../sintomas/perdida-subita-de-vision/)).

## Myths and facts

- **"A phone app can check my retina."** No: validated systems use fundus cameras within healthcare pathways; a home photo is not screening.
- **"AI will replace the ophthalmologist."** No: it filters and prioritises; full diagnosis and treatment remain with the specialist.
- **"If the AI result is normal, I no longer need to control my diabetes."** Quite the opposite: good control of glucose, blood pressure and lipids is what prevents retinopathy.

## What we still need to know

- Whether autonomous AI **reduces sight loss**, not just increases coverage.
- Its cost-effectiveness in European public systems that already have organised human grading.
- How to **monitor** its performance over time (algorithm drift).
- Its role in other conditions: [retinopathy of prematurity](../../enfermedades/retinopatia-del-prematuro/), glaucoma, AMD and [oculomics](../oculomica-la-retina-como-ventana-a-la-salud/), which looks for signs of cardiovascular or neurological disease in the retina.

## Sources

1. Abràmoff MD, et al. Pivotal trial of an autonomous AI-based diagnostic system for detection of diabetic retinopathy in primary care offices. *npj Digit Med*. 2018;1:39.
2. Gulshan V, et al. Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs. *JAMA*. 2016;316:2402-2410.
3. Ipp E, et al. Pivotal evaluation of an artificial intelligence system for autonomous detection of referrable and vision-threatening diabetic retinopathy. *JAMA Netw Open*. 2021.
4. Ruamviboonsuk P, et al. Real-time diabetic retinopathy screening by deep learning in a multisite national screening programme: a prospective interventional cohort study. *Lancet Digit Health*. 2022.
5. Wolf RM, et al. Autonomous artificial intelligence increases screening and follow-up for diabetic retinopathy in youth: the ACCESS randomized control trial. *Nat Commun*. 2024.
6. Teo ZL, et al. Global prevalence of diabetic retinopathy and projection of burden through 2045. *Ophthalmology*. 2021;128:1580-1591.
7. Tufail A, et al. Automated diabetic retinopathy image assessment software: diagnostic accuracy and cost-effectiveness compared with human graders. *Ophthalmology*. 2017;124:343-351.
8. Beede E, et al. A human-centered evaluation of a deep learning system deployed in clinics for the detection of diabetic retinopathy. *Proceedings of CHI 2020*. ACM; 2020.
9. American Diabetes Association. Standards of Care in Diabetes: Retinopathy, neuropathy, and foot care (current edition). *Diabetes Care*.
10. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. *Official Journal of the European Union*.
11. International Diabetes Federation. *IDF Diabetes Atlas*, 11th ed. 2025.
