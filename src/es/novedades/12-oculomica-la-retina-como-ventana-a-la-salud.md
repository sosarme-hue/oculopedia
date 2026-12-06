---
title: Oculómica: la retina como ventana a la salud
desc: La oculómica usa imágenes de la retina y algoritmos de inteligencia artificial para estimar el riesgo de enfermedades de todo el cuerpo, como las cardiovasculares, la enfermedad renal o la demencia. Qué han demostrado los estudios, qué está ya en uso y por qué todavía no sustituye a una analítica ni a la consulta.
img: noveda-oculomica-la-retina-como-ve
img_alt: Ilustración de una retinografía con vasos sanguíneos destacados
img_pie: La retina es el único lugar del cuerpo donde pueden verse vasos sanguíneos y tejido nervioso sin cirugía.
health: si
grupo: Avances recientes
rel: pruebas/inteligencia-artificial-en-el-cribado-ocular, novedades/inteligencia-artificial-y-retinografia-autonoma, pruebas/retinografia-y-cribado-de-retinopatia-diabetica, pruebas/tomografia-de-coherencia-optica, enfermedades/retinopatia-hipertensiva, enfermedades/demencia-parkinson-y-vision
---
**En resumen**

- **Qué es:** La **oculómica** (del inglés *oculomics*, término propuesto por Wagner y colaboradores en 2020) estudia cómo las imágenes del ojo, sobre todo la [retinografía](../../pruebas/retinografia-y-cribado-de-retinopatia-diabetica/) y la [tomografía de coherencia óptica (OCT)](../../pruebas/tomografia-de-coherencia-optica/), analizadas con inteligencia artificial, permiten detectar o predecir **enfermedades sistémicas**: cardiovasculares, renales, metabólicas y neurodegenerativas.
- **Qué ha demostrado:** Algoritmos entrenados con cientos de miles de retinografías estiman la **edad, el sexo, la presión arterial o el tabaquismo** de una persona, y predicen con precisión moderada eventos cardiovasculares, enfermedad renal crónica, anemia o mortalidad. La «edad retiniana» se ha asociado al riesgo de muerte en el UK Biobank.
- **Estado actual:** Es un campo de **investigación**. Algunas herramientas de riesgo cardiovascular basadas en retinografía han obtenido certificaciones en ciertos países, pero **ninguna guía clínica** europea ni española recomienda hoy usar la retina para calcular el riesgo cardiovascular en lugar de los métodos habituales.
- **Qué falta por saber:** Si estas predicciones **cambian decisiones y mejoran resultados** en pacientes reales, si funcionan igual en poblaciones distintas de las de entrenamiento y cómo proteger la privacidad de las imágenes.

## Por qué la retina

La retina es una extensión del sistema nervioso central y el **único lugar del cuerpo** donde los médicos pueden ver directamente, sin cirugía ni contraste, **arteriolas, vénulas, capilares y neuronas** (ver [la retina y la mácula](../../ojo-y-vision/la-retina-y-la-macula/)). Desde el siglo XIX, el [fondo de ojo](../../pruebas/fondo-de-ojo-y-dilatacion-de-la-pupila/) sirve para reconocer enfermedades generales: la [retinopatía hipertensiva](../../enfermedades/retinopatia-hipertensiva/), la [retinopatía diabética](../../enfermedades/retinopatia-diabetica/), el [papiledema](../../enfermedades/papiledema-e-hipertension-intracraneal-idiopatica/) o los émbolos de colesterol que anuncian un riesgo de [ictus](../../enfermedades/ictus-y-vision/).

Lo nuevo es la escala. Tres cosas han coincidido:

1. **Imágenes abundantes y baratas**: los programas de cribado de retinopatía diabética (en España, con retinografía no midriática en atención primaria; ver [cribado de retinopatía diabética en España](../../guias/cribado-de-retinopatia-diabetica-en-espana/)) generan millones de imágenes; las cámaras portátiles y la OCT se han generalizado.
2. **Grandes biobancos** que unen imágenes oculares con historias clínicas, analíticas y genética: el **UK Biobank** (con retinografías y OCT de decenas de miles de participantes) o **AlzEye**, que enlazó imágenes del Moorfields Eye Hospital de Londres con los ingresos hospitalarios de más de 350.000 pacientes.
3. **Aprendizaje profundo**: redes neuronales capaces de encontrar patrones en las imágenes que el ojo humano no reconoce.

## Los estudios clave

### Factores de riesgo cardiovascular a partir de una foto

**Poplin y colaboradores (*Nature Biomedical Engineering*, 2018)**, del equipo de Google, entrenaron un algoritmo con retinografías de casi 300.000 personas del UK Biobank y de EyePACS. A partir de una sola foto estimaba la **edad** (error medio de unos 3 años), el **sexo** (área bajo la curva, AUC, de 0,97), el **tabaquismo** (AUC 0,71) y la **presión arterial sistólica** (error medio de unos 11 mmHg). Para predecir eventos cardiovasculares graves a cinco años alcanzó un AUC de **0,70**, parecido al de las escalas de riesgo clásicas que requieren analítica. Los «mapas de atención» mostraron que el algoritmo se fijaba sobre todo en los **vasos** y en el **disco óptico**.

### Calcio coronario y riesgo cardiovascular

**Rim y colaboradores (*Lancet Digital Health*, 2021)** desarrollaron un sistema que predice, a partir de la retinografía, la **puntuación de calcio coronario** (que normalmente se mide con un TAC) y validaron que esa estimación estratificaba el riesgo de eventos cardiovasculares en cohortes de Corea, Singapur y el Reino Unido.

### Riñón, anemia y diabetes

- **Enfermedad renal crónica**: Sabanayagam y colaboradores (*Lancet Digital Health*, 2020) detectaron la enfermedad renal crónica a partir de retinografías con un AUC de alrededor de **0,9** en validación interna, algo menor en las cohortes externas.
- **Anemia**: Mitani y colaboradores (*Nature Biomedical Engineering*, 2020) estimaron la hemoglobina y detectaron anemia con un AUC de **0,88** en el UK Biobank.

### Cerebro y demencia

- **Cheung y colaboradores (*Lancet Digital Health*, 2022)** entrenaron un algoritmo para distinguir retinografías de personas con **enfermedad de Alzheimer** de las de personas sin deterioro cognitivo, con buena precisión en varias cohortes asiáticas y occidentales, aunque con pacientes muy seleccionados.
- En el UK Biobank, una **capa de fibras nerviosas de la retina** más delgada en la OCT se asoció a peor función cognitiva y a más deterioro posterior (Ko y colaboradores, *JAMA Neurology*, 2018). La OCT también refleja la pérdida de neuronas en la [esclerosis múltiple](../../enfermedades/esclerosis-multiple-y-vision/) y se estudia en el Parkinson (ver [demencia, Parkinson y visión](../../enfermedades/demencia-parkinson-y-vision/)).

### La «edad retiniana» y la mortalidad

**Zhu y colaboradores (*British Journal of Ophthalmology*, 2023)** calcularon la «edad biológica» de la retina con aprendizaje profundo. La **diferencia** entre esa edad y la edad real se asoció a la mortalidad: cada año de retina «más vieja» se acompañaba de un aumento del riesgo de muerte de alrededor del **2 %** en el seguimiento de unos 11 años del UK Biobank.

### Modelos fundacionales

**RETFound** (Zhou y colaboradores, *Nature*, 2023), del Moorfields Eye Hospital y el University College London, es un modelo entrenado sin etiquetas con **1,6 millones** de imágenes de retina que después puede adaptarse a muchas tareas: enfermedades oculares, pero también predicción de infarto, ictus, insuficiencia cardiaca o Parkinson, con rendimiento modesto en estas últimas.

| Qué se predice | Imagen | Rendimiento aproximado | Estudio |
|---|---|---|---|
| Edad, sexo, tabaquismo, presión arterial | Retinografía | Sexo AUC 0,97; tabaco 0,71 | Poplin, 2018 |
| Eventos cardiovasculares graves | Retinografía | AUC 0,70 | Poplin, 2018 |
| Calcio coronario | Retinografía | Estratifica el riesgo | Rim, 2021 |
| Enfermedad renal crónica | Retinografía | AUC ~0,9 (interna) | Sabanayagam, 2020 |
| Anemia | Retinografía | AUC 0,88 | Mitani, 2020 |
| Enfermedad de Alzheimer | Retinografía | Buena en cohortes seleccionadas | Cheung, 2022 |
| Mortalidad («edad retiniana») | Retinografía | +2 % de riesgo por año de diferencia | Zhu, 2023 |

El AUC va de 0,5 (azar) a 1 (perfecto): por encima de 0,8 se considera bueno y por encima de 0,9, excelente.

## Estado actual

- **Uso clínico**: la inteligencia artificial ya se usa para **detectar retinopatía diabética** de forma autónoma (ver [inteligencia artificial y retinografía autónoma](../inteligencia-artificial-y-retinografia-autonoma/) e [inteligencia artificial en el cribado ocular](../../pruebas/inteligencia-artificial-en-el-cribado-ocular/)). La predicción de enfermedades **sistémicas** es otra cosa: se encuentra en fase de investigación y de validación.
- **Regulación**: algunas empresas han obtenido marcado CE u otras certificaciones para herramientas de riesgo cardiovascular a partir de la retinografía. Una certificación técnica no equivale a una recomendación clínica: las guías europeas de prevención cardiovascular siguen basándose en escalas como **SCORE2**, que usan edad, sexo, tabaco, presión arterial y colesterol.
- **España**: a fecha de redacción no consta ningún programa del Sistema Nacional de Salud que use la retinografía para estimar el riesgo cardiovascular, renal o de demencia.

**Importante**: ninguna foto de la retina sustituye a la toma de la presión arterial, a una analítica ni a la valoración de tu médico de familia. Si te ofrecen un «chequeo de salud» por la retina, pregunta qué validación tiene y qué se hará con el resultado.

## Qué aporta y qué riesgos tiene

**Posibles ventajas**: la retinografía es rápida, no invasiva, barata y ya se hace a millones de personas con diabetes cada año. Podría ayudar a identificar a personas de alto riesgo que no acuden a la consulta, sobre todo en lugares con pocos recursos, o servir de «segunda lectura» oportunista durante una revisión en la óptica o en la consulta de oftalmología.

**Riesgos y límites**:

- **Sesgos**: muchos algoritmos se han entrenado con poblaciones concretas (británicas, asiáticas) y pueden funcionar peor en otros grupos étnicos, edades o con otras cámaras.
- **Validación externa**: el rendimiento suele caer cuando se prueba fuera del conjunto de entrenamiento.
- **Caja negra**: no siempre se sabe qué rasgos usa el algoritmo.
- **Sobrediagnóstico y ansiedad**: un «riesgo alto» sin un plan claro puede generar pruebas innecesarias.
- **Privacidad**: la retina es un dato biométrico y de salud; su uso exige consentimiento y protección de datos (en Europa, el Reglamento General de Protección de Datos y el Reglamento de Inteligencia Artificial).
- **Valor añadido**: a menudo la retina predice factores (edad, presión arterial, tabaco) que se pueden medir de forma más sencilla y fiable.

## Qué significa para la atención primaria y la optometría

- El **fondo de ojo** sigue siendo una herramienta clínica valiosa: una retinopatía hipertensiva marcada, un émbolo arterial o una [oclusión arterial retiniana](../../enfermedades/oclusion-de-la-arteria-central-de-la-retina/) obligan a estudiar el riesgo vascular sin necesidad de algoritmos.
- El **óptico-optometrista** que hace retinografías o OCT puede detectar hallazgos que deben comunicarse al médico de familia (por ejemplo, signos de hipertensión o de diabetes no conocida), con un circuito de derivación claro.
- Las [revisiones oculares](../../ojo-y-vision/revisiones-oculares-a-lo-largo-de-la-vida/) y el control de la [diabetes](../../enfermedades/diabetes-y-ojos/) siguen las recomendaciones habituales.

**Señales de alarma**: una pérdida brusca de visión en un ojo, aunque se recupere en minutos (amaurosis fugaz), puede anunciar un ictus y requiere valoración inmediata, sin esperar.

## Qué falta por saber

- Si usar la retina para estimar el riesgo **cambia decisiones** (empezar una estatina, controlar mejor la presión) y **reduce eventos**.
- Si añade información **más allá** de las escalas clásicas.
- Cómo se comporta en **poblaciones diversas**, incluida la española.
- Quién debe recibir y actuar sobre el resultado: el oftalmólogo, el óptico-optometrista o el médico de familia.
- Cómo regular y financiar estas herramientas con garantías de equidad y privacidad.

## Fuentes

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
