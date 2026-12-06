---
title: Artificial intelligence in eye screening
desc: Artificial intelligence algorithms read retinal photographs and OCT scans to detect diabetic retinopathy and other diseases. What they do, how accurate they have proved in real-world studies, which systems are authorised, their limits and why they do not replace an eye examination or the ophthalmologist.
img: prueba-inteligencia-artificial-en-
img_alt: Retinal photograph on a computer screen with areas highlighted by analysis software
img_pie: Artificial intelligence systems analyse photographs of the retina and flag those that need review by a specialist.
health: si
grupo: Eye tests
rel: pruebas/retinografia-y-cribado-de-retinopatia-diabetica, enfermedades/retinopatia-diabetica, novedades/inteligencia-artificial-y-retinografia-autonoma, guias/cribado-de-retinopatia-diabetica-en-espana, pruebas/tomografia-de-coherencia-optica, novedades/oculomica-la-retina-como-ventana-a-la-salud
---
**In brief**

- **What it is for:** **Deep learning** software analyses photographs of the back of the eye (retinal photographs) or OCT scans and classifies the person as "refer to an ophthalmologist" or "rescreen at the usual interval". Its most widespread use is **screening for [diabetic retinopathy](../../enfermedades/retinopatia-diabetica/)**; it is also being studied for AMD, glaucoma, retinopathy of prematurity and other diseases.
- **How it is done:** A retinal photograph is taken, usually without dilating the pupil, at a health centre, pharmacy or optometrist's practice. The software gives a result in seconds or minutes, either without anyone reading the image (**autonomous** systems) or as support for a human grader (**assistive** systems).
- **What the result means:** "Negative" means no retinopathy needing referral was detected **in that image on that day**; "positive" means you need to see an ophthalmologist. If the image cannot be graded, it is repeated or you are referred.
- **Limitations:** In the best studies it detects around 87-96% of retinopathy needing referral, but performance varies widely between algorithms and populations. It cannot see what lies outside the photograph, does not replace a full examination and needs quality control, clinical oversight and a referral pathway that works.

## What it is for

### The problem it tries to solve

[Diabetic retinopathy](../../enfermedades/retinopatia-diabetica/) causes no symptoms until advanced stages, but early treatment prevents most of the sight loss it causes. That is why people with diabetes are advised to have their retina checked regularly, usually with [retinal photography](../retinografia-y-cribado-de-retinopatia-diabetica/). The scale of the challenge is large:

- A 2021 meta-analysis (Teo and colleagues, *Ophthalmology*) estimated that **22%** of people with diabetes have some degree of retinopathy: around **103 million** in 2020, with some 160 million expected by 2045.
- In Spain, the Di@bet.es study (Soriguer and colleagues, *Diabetologia*, 2012) estimated diabetes prevalence at **13.8%** of adults, almost half undiagnosed. In England, the NHS Diabetic Eye Screening Programme invites well over two million people every year.
- Reading millions of images a year requires many trained graders; in much of the world there are not enough, and elsewhere waiting lists delay results.

Artificial intelligence (AI) promises to **read images quickly, consistently and at scale**, free specialists' time for the cases that need it and bring screening to places it did not reach before.

### Screening, not diagnosis

These systems are **screening** tools: they separate people who probably have a disease needing attention from those who probably do not. They **do not diagnose** or decide treatment. A person with a positive result needs a full examination by an ophthalmologist; a person with symptoms (loss of vision, [distorted vision](../../sintomas/vision-distorsionada/), [floaters and flashes](../../sintomas/moscas-volantes-y-destellos/)) should not wait for screening.

### Current and investigational uses

| Application | Status (late 2026) | Comment |
|---|---|---|
| **Diabetic retinopathy** on retinal photographs | Autonomous systems authorised in the USA and CE-marked in Europe; in use in several programmes | The most mature use |
| **Macular oedema** and other maculopathies on OCT | Decision-support and triage systems in research and pilot use | Large DeepMind and Moorfields study (De Fauw, *Nat Med*, 2018) |
| [AMD](../../enfermedades/degeneracion-macular-asociada-a-la-edad/) | Detection and prediction of progression in studies | Useful for monitoring; no established population screening role yet |
| [Glaucoma](../../enfermedades/glaucoma-vision-general/) | Research | Diagnosis needs visual fields and pressure; a photograph alone is not enough |
| [Retinopathy of prematurity](../../enfermedades/retinopatia-del-prematuro/) | Advanced research (i-ROP, Brown and colleagues, *JAMA Ophthalmol*, 2018) | Promising for telemedicine |
| General diseases seen through the retina (cardiovascular, kidney risk) | Research | See [oculomics](../../novedades/oculomica-la-retina-como-ventana-a-la-salud/) |

## How it is done

1. **Image capture.** A technician, nurse, optometrist or trained screener takes one or two retinal photographs of each eye with a non-mydriatic camera, in a dim room so the pupil dilates naturally. Some programmes use dilating drops if the pupil is small or there is cataract.
2. **Quality check.** The software itself checks whether the image is gradable (focus, lighting, field). If not, it asks for a retake.
3. **Analysis.** A neural network trained on hundreds of thousands of expert-graded images looks for microaneurysms, haemorrhages, exudates, new vessels and signs of macular oedema.
4. **Result.** In **autonomous** systems the result is delivered without a specialist reading it. In **assistive** systems the software flags suspicious images or clears obviously normal ones, and a human grader reviews the rest.
5. **Referral.** Positives are referred to an ophthalmologist within a time frame according to severity; negatives return to the usual screening schedule.

### Preparation and what it feels like

No special preparation is needed: bring your glasses and your diabetes details. You will see a bright **flash of light** with each photograph and a coloured after-image for a few seconds. If dilating drops are used, your vision will be blurred and glare-sensitive for a few hours: do not drive until it wears off.

## Results and how they are interpreted

| Result | What it means | What happens next |
|---|---|---|
| **No referable retinopathy** | No "more than mild" retinopathy detected in the images | Next screen at the usual interval (1-2 years depending on risk and programme) |
| **Referable retinopathy** | Possible moderate or worse retinopathy, or macular oedema | Appointment with ophthalmology (soon or routine according to grade) |
| **Sight-threatening retinopathy** (if the system distinguishes it) | Possible proliferative retinopathy or macular oedema | **Urgent** referral |
| **Ungradable image** | Small pupil, cataract, blinking, poor technique | Repeat with dilation or refer for examination |

A negative result is **not** valid if you have symptoms: with sudden loss of vision, a curtain or shadow, or a shower of new floaters with flashes, go to **eye casualty or A&E the same day**.

## Accuracy: what the studies show

| Study | Design | Main result |
|---|---|---|
| **Gulshan and colleagues**, *JAMA*, 2016 (Google) | Retrospective validation on two image sets (EyePACS-1 and Messidor-2) | Area under the curve 0.99; sensitivity 90.3% and 87.0%, specificity 98.1% and 98.5% for referable retinopathy |
| **Ting and colleagues**, *JAMA*, 2017 (Singapore) | Validation in multi-ethnic populations | Good performance across ten datasets from different countries |
| **Abràmoff and colleagues**, *npj Digit Med*, 2018 (IDx-DR, now LumineticsCore) | Prospective pivotal trial in 10 US primary care sites, 900 people | Sensitivity 87.2%, specificity 90.7%, gradable images 96%. Basis of the FDA authorisation in April 2018, the first autonomous AI diagnostic system authorised in any field of medicine |
| **Ipp and colleagues**, *JAMA Netw Open*, 2021 (EyeArt) | Prospective multicentre US study | Sensitivity around 95% for "more than mild" retinopathy and specificity around 85% |
| **Heydon and colleagues**, *Br J Ophthalmol*, 2021 | Evaluation in about 30,000 people from the English NHS screening programme | Detected all cases of moderate-to-severe and proliferative retinopathy in the sample; could reduce the human grading workload |
| **Lee and colleagues**, *Diabetes Care*, 2021 | Comparison of 7 commercial algorithms on real images from US veterans | Widely varying sensitivities (about 51-86%); one performed worse than human graders |
| **ACCESS trial** (Wolf and colleagues, *Nat Commun*, 2024) | Randomised, in young people with diabetes | With autonomous AI at the clinic visit, 100% completed screening versus 22% with conventional referral |

The lesson from the Lee study matters: **not all algorithms are equal**, and a good laboratory result does not guarantee good performance with other cameras, other populations or other working conditions. Experience in Thailand (Beede and colleagues, 2020) showed that room lighting, internet connection and workflow can leave many images ungradable. The history and trials of autonomous systems are covered in more detail in [artificial intelligence and autonomous retinal screening](../../novedades/inteligencia-artificial-y-retinografia-autonoma/).

## Sensitivity, specificity and limitations

- **False negatives:** some retinopathy is missed, especially mild disease or changes in the periphery outside the photograph. That is why screening is repeated regularly.
- **False positives:** they cause unnecessary referrals and anxiety and can overload clinics.
- **It only sees what it was taught:** a diabetic retinopathy algorithm may not flag a naevus, a detachment, a [vein occlusion](../../enfermedades/oclusion-de-la-vena-central-de-la-retina/) or glaucoma visible in the same image. Some programmes keep a human read for this reason.
- **Bias:** systems trained on narrow populations may perform worse in other ethnic groups, ages or with other cameras ("domain shift").
- **Ungradable images:** more common with small pupils, cataract and in older people; these are the people at greatest risk.
- **Automation bias:** professionals may over-trust the machine and lower their guard.
- **Accountability and regulation:** in the European Union these programs are **medical devices** (Regulation (EU) 2017/745) and, as high-risk AI systems, are also subject to the EU Artificial Intelligence Act (Regulation (EU) 2024/1689), whose obligations apply in stages; the 2026 political agreement on the "Digital Omnibus" package provides for postponing the high-risk obligations for AI embedded in regulated products, such as medical devices, until August 2028. In the UK they are regulated by the MHRA as software as a medical device. The World Health Organization published guidance on the ethics and governance of AI for health in 2021.
- **Privacy:** retinal images are health data; ask where they are processed and stored.

## Risks

Retinal photography carries no physical risk: the flash is harmless. If dilating drops are used, very rarely they may trigger [acute angle-closure glaucoma](../../enfermedades/glaucoma-agudo-de-angulo-cerrado/) in predisposed eyes (severe pain, red eye, blurred vision, haloes and vomiting: go to A&E). The main risk of AI is **clinical**: a false negative that delays treatment, or a pathway in which nobody reviews the positives.

## Situation in Spain and the UK

In Spain, [diabetic retinopathy screening](../../guias/cribado-de-retinopatia-diabetica-en-espana/) with non-mydriatic retinal photography in primary care is established in most regions, with grading by trained GPs, optometrists or ophthalmologists depending on the programme. Several health services and hospitals have introduced or are piloting CE-marked AI systems to prioritise grading; uptake is uneven and there is no national standard yet. In the UK, the NHS Diabetic Eye Screening Programme is evaluating AI to replace part of the first human grade.

## Who does what

| Professional | Role |
|---|---|
| **GP and practice nurse** | Make sure everyone with diabetes is in screening, take or grade images where trained, explain results, manage glucose, blood pressure and lipids, and handle referral |
| **Optometrist** | In some programmes takes or grades images; detects and refers findings at routine eye tests |
| **Ophthalmologist** | Oversees programme quality, assesses referred patients and treats |
| **Technical and management staff** | Maintain cameras and connectivity, audit results and protect data |

## Questions to ask

- Who looks at my images: a person, a program or both?
- If the result is positive, how soon will I see an ophthalmologist?
- How often should I be screened?
- What should I do if my vision changes before the next screen?

## Sources

1. Gulshan V, Peng L, Coram M, et al. Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs. *JAMA*. 2016;316(22):2402-2410.
2. Abràmoff MD, Lavin PT, Birch M, Shah N, Folk JC. Pivotal trial of an autonomous AI-based diagnostic system for detection of diabetic retinopathy in primary care offices. *NPJ Digit Med*. 2018;1:39.
3. Ting DSW, Cheung CY, Lim G, et al. Development and validation of a deep learning system for diabetic retinopathy and related eye diseases using retinal images from multiethnic populations with diabetes. *JAMA*. 2017;318(22):2211-2223.
4. Ipp E, Liljenquist D, Bode B, et al. Pivotal evaluation of an artificial intelligence system for autonomous detection of referrable and vision-threatening diabetic retinopathy. *JAMA Netw Open*. 2021;4(11):e2134254.
5. Heydon P, Egan C, Bolter L, et al. Prospective evaluation of an artificial intelligence-enabled algorithm for automated diabetic retinopathy screening of 30 000 patients. *Br J Ophthalmol*. 2021;105(5):723-728.
6. Lee AY, Yanagihara RT, Lee CS, et al. Multicenter, head-to-head, real-world validation study of seven automated artificial intelligence diabetic retinopathy screening systems. *Diabetes Care*. 2021;44(5):1168-1175.
7. Wolf RM, Channa R, Liu TYA, et al. Autonomous artificial intelligence increases screening and follow-up for diabetic retinopathy in youth: the ACCESS randomized control trial. *Nat Commun*. 2024;15:421.
8. De Fauw J, Ledsam JR, Romera-Paredes B, et al. Clinically applicable deep learning for diagnosis and referral in retinal disease. *Nat Med*. 2018;24(9):1342-1350.
9. Teo ZL, Tham YC, Yu M, et al. Global prevalence of diabetic retinopathy and projection of burden through 2045: systematic review and meta-analysis. *Ophthalmology*. 2021;128(11):1580-1591.
10. Soriguer F, Goday A, Bosch-Comas A, et al. Prevalence of diabetes mellitus and impaired glucose regulation in Spain: the Di@bet.es Study. *Diabetologia*. 2012;55(1):88-93.
11. World Health Organization. [Ethics and governance of artificial intelligence for health](https://www.who.int/publications/i/item/9789240029200). 2021.
12. Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. *Official Journal of the European Union*.
