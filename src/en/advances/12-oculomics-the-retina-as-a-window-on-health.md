---
title: Oculomics: the retina as a window on health
desc: Oculomics uses retinal images and artificial intelligence to estimate the risk of diseases throughout the body, such as cardiovascular disease, kidney disease or dementia. What the studies have shown, what is already in use and why it does not yet replace a blood test or a consultation.
img: noveda-oculomica-la-retina-como-ve
img_alt: Illustration of a retinal photograph with highlighted blood vessels
img_pie: The retina is the only place in the body where blood vessels and nerve tissue can be seen without surgery.
health: si
grupo: Recent advances
rel: pruebas/inteligencia-artificial-en-el-cribado-ocular, novedades/inteligencia-artificial-y-retinografia-autonoma, pruebas/retinografia-y-cribado-de-retinopatia-diabetica, pruebas/tomografia-de-coherencia-optica, enfermedades/retinopatia-hipertensiva, enfermedades/demencia-parkinson-y-vision
---
**In brief**

- **What it is:** **Oculomics** (a term proposed by Wagner and colleagues in 2020) studies how images of the eye, above all [retinal photography](../../pruebas/retinografia-y-cribado-de-retinopatia-diabetica/) and [optical coherence tomography (OCT)](../../pruebas/tomografia-de-coherencia-optica/), analysed with artificial intelligence, can detect or predict **systemic diseases**: cardiovascular, renal, metabolic and neurodegenerative.
- **What it has shown:** Algorithms trained on hundreds of thousands of retinal photographs estimate a person's **age, sex, blood pressure or smoking status**, and predict with moderate accuracy cardiovascular events, chronic kidney disease, anaemia or mortality. "Retinal age" has been linked to the risk of death in UK Biobank.
- **Current status:** It is a **research** field. Some cardiovascular risk tools based on retinal photographs have obtained certification in certain countries, but **no clinical guideline** in Europe, Spain or the UK currently recommends using the retina instead of the usual methods to calculate cardiovascular risk.
- **What we still need to know:** Whether these predictions **change decisions and improve outcomes** in real patients, whether they work as well in populations different from those used for training, and how to protect the privacy of the images.

## Why the retina

The retina is an extension of the central nervous system and the **only place in the body** where doctors can directly see, without surgery or contrast, **arterioles, venules, capillaries and neurones** (see [the retina and the macula](../../ojo-y-vision/la-retina-y-la-macula/)). Since the 19th century, [fundus examination](../../pruebas/fondo-de-ojo-y-dilatacion-de-la-pupila/) has been used to recognise general diseases: [hypertensive retinopathy](../../enfermedades/retinopatia-hipertensiva/), [diabetic retinopathy](../../enfermedades/retinopatia-diabetica/), [papilloedema](../../enfermedades/papiledema-e-hipertension-intracraneal-idiopatica/) or the cholesterol emboli that signal a risk of [stroke](../../enfermedades/ictus-y-vision/).

What is new is the scale. Three things have come together:

1. **Abundant, cheap images**: diabetic retinopathy screening programmes (in Spain, with non-mydriatic retinal photography in primary care; in the UK, through the NHS Diabetic Eye Screening Programme; see [diabetic retinopathy screening in Spain](../../guias/cribado-de-retinopatia-diabetica-en-espana/)) generate millions of images; portable cameras and OCT have become widespread, including in high-street optometry practices.
2. **Large biobanks** linking eye images with medical records, blood tests and genetics: **UK Biobank** (with retinal photographs and OCT of tens of thousands of participants) or **AlzEye**, which linked images from Moorfields Eye Hospital in London with the hospital admissions of more than 350,000 patients.
3. **Deep learning**: neural networks able to find patterns in images that the human eye does not recognise.

## The key studies

### Cardiovascular risk factors from a photograph

**Poplin and colleagues (*Nature Biomedical Engineering*, 2018)**, from Google, trained an algorithm on retinal photographs from almost 300,000 people in UK Biobank and EyePACS. From a single photo it estimated **age** (mean error of about 3 years), **sex** (area under the curve, AUC, 0.97), **smoking** (AUC 0.71) and **systolic blood pressure** (mean error of about 11 mmHg). For predicting major cardiovascular events over five years it reached an AUC of **0.70**, similar to classic risk scores that require blood tests. "Attention maps" showed that the algorithm focused mainly on the **vessels** and the **optic disc**.

### Coronary calcium and cardiovascular risk

**Rim and colleagues (*Lancet Digital Health*, 2021)** developed a system that predicts, from a retinal photograph, the **coronary artery calcium score** (normally measured with a CT scan) and validated that this estimate stratified the risk of cardiovascular events in cohorts from Korea, Singapore and the UK.

### Kidney, anaemia and diabetes

- **Chronic kidney disease**: Sabanayagam and colleagues (*Lancet Digital Health*, 2020) detected chronic kidney disease from retinal photographs with an AUC of around **0.9** on internal validation, somewhat lower in external cohorts.
- **Anaemia**: Mitani and colleagues (*Nature Biomedical Engineering*, 2020) estimated haemoglobin and detected anaemia with an AUC of **0.88** in UK Biobank.

### Brain and dementia

- **Cheung and colleagues (*Lancet Digital Health*, 2022)** trained an algorithm to distinguish retinal photographs of people with **Alzheimer's disease** from those of people without cognitive impairment, with good accuracy in several Asian and Western cohorts, though with highly selected patients.
- In UK Biobank, a thinner **retinal nerve fibre layer** on OCT was associated with poorer cognitive function and greater subsequent decline (Ko and colleagues, *JAMA Neurology*, 2018). OCT also reflects neuronal loss in [multiple sclerosis](../../enfermedades/esclerosis-multiple-y-vision/) and is being studied in Parkinson's disease (see [dementia, Parkinson's and vision](../../enfermedades/demencia-parkinson-y-vision/)).

### "Retinal age" and mortality

**Zhu and colleagues (*British Journal of Ophthalmology*, 2023)** calculated the "biological age" of the retina with deep learning. The **gap** between that age and actual age was associated with mortality: each year of "older" retina was accompanied by an increase in the risk of death of about **2%** over roughly 11 years of follow-up in UK Biobank.

### Foundation models

**RETFound** (Zhou and colleagues, *Nature*, 2023), from Moorfields Eye Hospital and University College London, is a model trained without labels on **1.6 million** retinal images that can then be adapted to many tasks: eye diseases, but also prediction of heart attack, stroke, heart failure or Parkinson's disease, with modest performance for the latter.

| What is predicted | Image | Approximate performance | Study |
|---|---|---|---|
| Age, sex, smoking, blood pressure | Retinal photograph | Sex AUC 0.97; smoking 0.71 | Poplin, 2018 |
| Major cardiovascular events | Retinal photograph | AUC 0.70 | Poplin, 2018 |
| Coronary calcium | Retinal photograph | Stratifies risk | Rim, 2021 |
| Chronic kidney disease | Retinal photograph | AUC ~0.9 (internal) | Sabanayagam, 2020 |
| Anaemia | Retinal photograph | AUC 0.88 | Mitani, 2020 |
| Alzheimer's disease | Retinal photograph | Good in selected cohorts | Cheung, 2022 |
| Mortality ("retinal age") | Retinal photograph | +2% risk per year of gap | Zhu, 2023 |

AUC ranges from 0.5 (chance) to 1 (perfect): above 0.8 is considered good and above 0.9 excellent.

## Current status

- **Clinical use**: artificial intelligence is already used to **detect diabetic retinopathy** autonomously (see [artificial intelligence and autonomous retinal imaging](../inteligencia-artificial-y-retinografia-autonoma/) and [artificial intelligence in eye screening](../../pruebas/inteligencia-artificial-en-el-cribado-ocular/)). Predicting **systemic** disease is a different matter: it is at the research and validation stage.
- **Regulation**: some companies have obtained CE marking or other certifications for cardiovascular risk tools based on retinal photographs. Technical certification is not the same as a clinical recommendation: European cardiovascular prevention guidelines still rely on scores such as **SCORE2**, and NICE uses **QRISK3**, based on age, sex, smoking, blood pressure, cholesterol and other clinical data.
- **Spain and the UK**: at the time of writing, no Spanish National Health System or NHS programme appears to use retinal photographs to estimate cardiovascular, renal or dementia risk in routine care.

**Important**: no retinal photograph replaces a blood pressure check, a blood test or an assessment by your GP. If you are offered a "health check" via your retina, ask what validation it has and what will be done with the result.

## What it offers and what the risks are

**Possible advantages**: retinal photography is quick, non-invasive and cheap, and is already performed on millions of people with diabetes each year. It could help identify high-risk people who do not attend appointments, especially in low-resource settings, or serve as an opportunistic "second read" during an optometry or ophthalmology check.

**Risks and limitations**:

- **Bias**: many algorithms have been trained on specific populations (British, Asian) and may perform worse in other ethnic groups, ages or with other cameras.
- **External validation**: performance usually falls when tested outside the training dataset.
- **Black box**: it is not always clear which features the algorithm uses.
- **Overdiagnosis and anxiety**: a "high risk" result without a clear plan can lead to unnecessary tests.
- **Privacy**: the retina is biometric and health data; its use requires consent and data protection (in Europe, the General Data Protection Regulation and the Artificial Intelligence Act; in the UK, UK GDPR).
- **Added value**: the retina often predicts factors (age, blood pressure, smoking) that can be measured more simply and reliably.

## What it means for primary care and optometry

- **Fundus examination** remains a valuable clinical tool: marked hypertensive retinopathy, an arterial embolus or a [retinal artery occlusion](../../enfermedades/oclusion-de-la-arteria-central-de-la-retina/) call for vascular risk assessment without any need for algorithms.
- An **optometrist** who takes retinal photographs or OCT scans may detect findings that should be passed on to the GP (for example, signs of hypertension or undiagnosed diabetes), with a clear referral pathway.
- [Eye checks](../../ojo-y-vision/revisiones-oculares-a-lo-largo-de-la-vida/) and [diabetes](../../enfermedades/diabetes-y-ojos/) monitoring follow the usual recommendations.

**Warning signs**: sudden loss of vision in one eye, even if it recovers within minutes (amaurosis fugax), may herald a stroke and needs immediate urgent assessment.

## What we still need to know

- Whether using the retina to estimate risk **changes decisions** (starting a statin, better blood pressure control) and **reduces events**.
- Whether it adds information **beyond** classic risk scores.
- How it performs in **diverse populations**, including Spanish and British ones.
- Who should receive and act on the result: the ophthalmologist, the optometrist or the GP.
- How to regulate and fund these tools with guarantees of equity and privacy.

## Sources

1. Wagner SK, Fu DJ, Faes L, et al. Insights into systemic disease through retinal imaging-based oculomics. *Transl Vis Sci Technol*. 2020;9(2):6.
2. Poplin R, Varadarajan AV, Blumer K, et al. Prediction of cardiovascular risk factors from retinal fundus photographs via deep learning. *Nat Biomed Eng*. 2018;2:158-164.
3. Rim TH, Lee CJ, Tham YC, et al. Deep-learning-based cardiovascular risk stratification using coronary artery calcium scores predicted from retinal photographs. *Lancet Digit Health*. 2021.
4. Sabanayagam C, Xu D, Ting DSW, et al. A deep learning algorithm to detect chronic kidney disease from retinal photographs in community-based populations. *Lancet Digit Health*. 2020.
5. Mitani A, Huang A, Venugopalan S, et al. Detection of anaemia from retinal fundus images via deep learning. *Nat Biomed Eng*. 2020.
6. Cheung CY, Ran AR, Wang S, et al. A deep learning model for detection of Alzheimer's disease based on retinal photographs: a retrospective, multicentre case-control study. *Lancet Digit Health*. 2022.
7. Ko F, Muthy ZA, Gallacher J, et al. Association of retinal nerve fiber layer thinning with current and future cognitive decline: a study using optical coherence tomography. *JAMA Neurol*. 2018.
8. Zhu Z, Shi D, et al. Retinal age gap as a predictive biomarker for mortality risk. *Br J Ophthalmol*. 2023;107:547-554.
9. Zhou Y, Chia MA, Wagner SK, et al. A foundation model for generalizable disease detection from retinal images. *Nature*. 2023;622:156-163.
10. Wagner SK, Hughes F, Cortina-Borja M, et al. AlzEye: longitudinal record-level linkage of ophthalmic imaging and hospital admissions of 353 157 patients in London, UK. *BMJ Open*. 2022.
11. Visseren FLJ, Mach F, Smulders YM, et al. 2021 ESC Guidelines on cardiovascular disease prevention in clinical practice. *Eur Heart J*. 2021;42:3227-3337.
12. National Institute for Health and Care Excellence. *Cardiovascular disease: risk assessment and reduction, including lipid modification* (NG238). nice.org.uk
