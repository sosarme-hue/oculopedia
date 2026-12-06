---
title: Inteligencia artificial y retinografía autónoma
desc: Sistemas de inteligencia artificial que leen retinografías sin oftalmólogo y deciden si una persona con diabetes debe derivarse: IDx-DR (LumineticsCore), EyeArt y otros, sus estudios, cifras de sensibilidad y especificidad, límites y regulación en EE. UU., Europa y España.
img: noveda-inteligencia-artificial-y-r
img_alt: Retinografía en pantalla analizada por un programa informático
img_pie: La inteligencia artificial puede leer fotos del fondo de ojo, pero no sustituye a la exploración completa.
health: si
grupo: Avances recientes
rel: pruebas/inteligencia-artificial-en-el-cribado-ocular, pruebas/retinografia-y-cribado-de-retinopatia-diabetica, enfermedades/retinopatia-diabetica, guias/cribado-de-retinopatia-diabetica-en-espana, novedades/oculomica-la-retina-como-ventana-a-la-salud
---
**En resumen**

- **Qué es:** Programas de **aprendizaje profundo** que analizan una [retinografía](../../pruebas/retinografia-y-cribado-de-retinopatia-diabetica/) (foto del fondo de ojo) y, sin que la lea un especialista, dan un resultado: **derivar** o **repetir el cribado en 12 meses**. Se usan sobre todo para la [retinopatía diabética](../../enfermedades/retinopatia-diabetica/).
- **Qué ha demostrado:** El primer sistema autónomo autorizado por la FDA (IDx-DR, **abril de 2018**) detectó la retinopatía más que leve con una **sensibilidad del 87 %** y una **especificidad del 91 %** en 900 personas atendidas en atención primaria (Abràmoff, *npj Digital Medicine*, 2018). Otros sistemas, como EyeArt, superan el 90 % de sensibilidad.
- **Estado actual:** En EE. UU. hay varios autorizados y se reembolsan; en Europa varios tienen marcado CE. En España se usa en algunos programas autonómicos, en general como apoyo a lectores humanos.
- **Qué falta por saber:** Si mejora los resultados en salud (menos ceguera), cómo funciona en poblaciones distintas de las de su entrenamiento, quién responde de los errores y cómo cumplir la nueva normativa europea de IA.

## Por qué hace falta

La diabetes afecta a unos **589 millones** de adultos en el mundo (Atlas de la Federación Internacional de Diabetes, 11.ª edición, 2025). Según el metaanálisis de Teo y colaboradores (*Ophthalmology*, 2021), alrededor del **22 %** de las personas con diabetes tiene retinopatía: unos **103 millones** en 2020, que podrían ser **160 millones** en 2045. La [retinopatía diabética](../../enfermedades/retinopatia-diabetica/) y el [edema macular diabético](../../enfermedades/edema-macular-diabetico/) no duelen ni dan síntomas hasta fases avanzadas; por eso las guías recomiendan un **cribado periódico** con fotografía del fondo de ojo (ver [diabetes y ojos](../../enfermedades/diabetes-y-ojos/)).

El cuello de botella es **leer las fotos**: cada imagen requiere un oftalmólogo, un optometrista o un técnico formado. En muchos sitios, más de la mitad de las personas con diabetes no se hace el cribado anual. La IA promete leer las imágenes en segundos, en el mismo centro de salud o farmacia, y concentrar a los especialistas en quien de verdad lo necesita.

## Cómo funciona

1. Un profesional (enfermera, técnico, optometrista) hace **dos fotos de cada ojo**, normalmente con una cámara no midriática; en ojos con pupila pequeña o catarata puede hacer falta dilatar.
2. El programa comprueba primero que las imágenes sean **valorables**; si no, pide repetirlas.
3. Una red neuronal entrenada con cientos de miles de retinografías clasificadas por expertos da el resultado en menos de un minuto: **retinopatía más que leve** (derivar al oftalmólogo) o **negativo** (repetir en 12 meses). Algunos sistemas detectan también **retinopatía que amenaza la visión** o edema macular.

**«Autónomo»** significa que el resultado no lo revisa un médico antes de comunicarlo al paciente. **«Asistido»** significa que la IA marca o prioriza imágenes, pero decide una persona (ver [inteligencia artificial en el cribado ocular](../../pruebas/inteligencia-artificial-en-el-cribado-ocular/)).

## Los estudios clave

| Sistema y estudio | Población | Resultado |
|---|---|---|
| **Gulshan**, *JAMA*, 2016 (algoritmo de Google) | Unas 12.000 retinografías de EE. UU. e India (validación) | Sensibilidad ~97 % y especificidad ~93 % para retinopatía derivable en imágenes retrospectivas |
| **IDx-DR**, Abràmoff, *npj Digit Med*, 2018 | 900 personas con diabetes, 10 centros de atención primaria de EE. UU. (prospectivo) | Sensibilidad **87,2 %**, especificidad **90,7 %**; imágenes valorables en el 96 % |
| **EyeArt**, Ipp, *JAMA Netw Open*, 2021 | Unas 900 personas en atención primaria y consultas de EE. UU. (prospectivo) | Sensibilidad en torno al **96 %** y especificidad en torno al **86-88 %** para retinopatía más que leve |
| **ARDA** (Google), Ruamviboonsuk, *Lancet Digit Health*, 2022 | Miles de personas en el programa nacional de Tailandia (prospectivo) | Precisión similar o superior a la de los lectores del programa |
| **ACCESS**, Wolf, *Nature Communications*, 2024 | Jóvenes de 8-21 años con diabetes (aleatorizado) | Con IA en la propia consulta, **100 %** completó el examen frente al **22 %** derivados a oftalmología |

La sensibilidad indica cuántos enfermos detecta; la especificidad, cuántos sanos descarta bien. Para un cribado, lo crítico es **no perder casos graves**: en los estudios prospectivos, la retinopatía que amenaza la visión se detectó con sensibilidades altas.

### La lección de la práctica real

Un estudio cualitativo en clínicas de Tailandia (Beede y colaboradores, 2020) mostró que, fuera del laboratorio, **la iluminación, la calidad de las fotos y la conexión a internet** hacían que el sistema rechazara muchas imágenes, con más viajes y frustración para los pacientes. La IA funciona tan bien como el circuito donde se integra.

## Estado actual (diciembre de 2026)

- **EE. UU.**: la FDA autorizó IDx-DR (hoy **LumineticsCore**) en **abril de 2018**, el primer dispositivo de IA autónoma de cualquier especialidad; después llegaron **EyeArt** (2020) y otros. Existe un código de facturación propio para el examen autónomo, y la Asociación Americana de Diabetes (*Standards of Care*) acepta la IA autónoma como alternativa para el cribado.
- **Unión Europea**: varios sistemas tienen **marcado CE** como producto sanitario. El **Reglamento europeo de IA** (Reglamento (UE) 2024/1689) clasifica estos programas como de **alto riesgo**, con obligaciones de transparencia, supervisión humana y gestión de datos que se aplican de forma escalonada entre 2025 y 2027, además del Reglamento de Productos Sanitarios.
- **España**: el [cribado de retinopatía diabética](../../guias/cribado-de-retinopatia-diabetica-en-espana/) con retinografía no midriática está extendido en atención primaria, con lectura por médicos de familia, oftalmólogos u optometristas formados según la comunidad. Grupos españoles han desarrollado y validado algoritmos propios, y algunas comunidades los utilizan como **apoyo** o filtro de imágenes normales; no nos consta un uso autónomo generalizado.
- **Reino Unido**: el programa de cribado del NHS ha evaluado sistemas automáticos desde hace años (Tufail y colaboradores, *Ophthalmology*, 2017) como forma de reducir la carga de lectura humana.

### Quién hace qué

La **enfermería** y los técnicos de atención primaria hacen las fotos y explican el resultado; el **médico de familia** controla la diabetes y la tensión, que son el verdadero tratamiento preventivo; el **óptico-optometrista** puede detectar y derivar; el **oftalmólogo** confirma el diagnóstico con [exploración del fondo de ojo](../../pruebas/fondo-de-ojo-y-dilatacion-de-la-pupila/) y [OCT](../../pruebas/tomografia-de-coherencia-optica/), y trata (láser, [inyecciones intravítreas](../../tratamientos/inyecciones-intravitreas/)).

## Límites y riesgos

**Importante:** un resultado «negativo» de la IA solo se refiere a la retinopatía diabética. La mayoría de estos programas **no buscan** [glaucoma](../../enfermedades/glaucoma-vision-general/), [DMAE](../../enfermedades/degeneracion-macular-asociada-a-la-edad/), [nevus coroideos](../../enfermedades/nevus-coroideo/) ni otras lesiones, y no sustituyen a una revisión ocular completa.

- **Imágenes no valorables**: cataratas, pupilas pequeñas o cámaras distintas reducen el rendimiento.
- **Sesgo de entrenamiento**: un algoritmo entrenado en una población puede rendir peor en otra (etnia, tipo de cámara, prevalencia).
- **Falsos positivos**: generan derivaciones innecesarias y saturan consultas.
- **Sesgo de automatización**: confiar en exceso en la máquina y dejar de mirar.
- **Responsabilidad**: quién responde de un error (el fabricante, el centro, el profesional) no está del todo resuelto; algunas empresas han asumido la responsabilidad del diagnóstico autónomo.
- **Protección de datos**: las retinografías son datos de salud y biométricos.

**Señales de alarma:** con o sin cribado, consulta de inmediato ante **pérdida brusca de visión**, una **sombra o cortina** o muchas **moscas volantes nuevas** (ver [pérdida súbita de visión](../../sintomas/perdida-subita-de-vision/)).

## Mitos y realidades

- **«Una app del móvil puede revisarme la retina.»** No: los sistemas validados usan cámaras de fondo de ojo y circuitos sanitarios; una foto casera no es un cribado.
- **«La IA sustituirá al oftalmólogo.»** No: filtra y prioriza; el diagnóstico completo y el tratamiento siguen siendo del especialista.
- **«Si la IA sale normal, ya no necesito controlar la diabetes.»** Al contrario: el buen control de la glucosa, la tensión y los lípidos es lo que evita la retinopatía.

## Qué falta por saber

- Si la IA autónoma **reduce la ceguera** y no solo aumenta la cobertura.
- Su coste-efectividad en sistemas públicos europeos con lectores humanos ya organizados.
- Cómo **vigilar** su rendimiento a lo largo del tiempo (deriva del algoritmo).
- Su papel en otras enfermedades: [retinopatía del prematuro](../../enfermedades/retinopatia-del-prematuro/), glaucoma, DMAE y la [oculómica](../oculomica-la-retina-como-ventana-a-la-salud/), que busca en la retina señales de enfermedades cardiovasculares o neurológicas.

## Fuentes

1. Abràmoff MD, et al. Pivotal trial of an autonomous AI-based diagnostic system for detection of diabetic retinopathy in primary care offices. *npj Digit Med*. 2018;1:39.
2. Gulshan V, et al. Development and validation of a deep learning algorithm for detection of diabetic retinopathy in retinal fundus photographs. *JAMA*. 2016;316:2402-2410.
3. Ipp E, et al. Pivotal evaluation of an artificial intelligence system for autonomous detection of referrable and vision-threatening diabetic retinopathy. *JAMA Netw Open*. 2021.
4. Ruamviboonsuk P, et al. Real-time diabetic retinopathy screening by deep learning in a multisite national screening programme: a prospective interventional cohort study. *Lancet Digit Health*. 2022.
5. Wolf RM, et al. Autonomous artificial intelligence increases screening and follow-up for diabetic retinopathy in youth: the ACCESS randomized control trial. *Nat Commun*. 2024.
6. Teo ZL, et al. Global prevalence of diabetic retinopathy and projection of burden through 2045. *Ophthalmology*. 2021;128:1580-1591.
7. Tufail A, et al. Automated diabetic retinopathy image assessment software: diagnostic accuracy and cost-effectiveness compared with human graders. *Ophthalmology*. 2017;124:343-351.
8. Beede E, et al. A human-centered evaluation of a deep learning system deployed in clinics for the detection of diabetic retinopathy. *Proceedings of CHI 2020*. ACM; 2020.
9. American Diabetes Association. Standards of Care in Diabetes: Retinopathy, neuropathy, and foot care (edición vigente). *Diabetes Care*.
10. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, de inteligencia artificial. *Diario Oficial de la Unión Europea*.
11. International Diabetes Federation. *IDF Diabetes Atlas*, 11.ª ed. 2025.
