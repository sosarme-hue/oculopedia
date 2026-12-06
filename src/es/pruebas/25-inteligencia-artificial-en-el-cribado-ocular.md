---
title: Inteligencia artificial en el cribado ocular
desc: Los algoritmos de inteligencia artificial leen retinografías y OCT para detectar retinopatía diabética y otras enfermedades. Qué hacen, qué precisión han demostrado en estudios reales, qué sistemas están autorizados, cuáles son sus límites y por qué no sustituyen a la exploración ni al oftalmólogo.
img: prueba-inteligencia-artificial-en-
img_alt: Retinografía en una pantalla de ordenador con zonas resaltadas por un programa de análisis
img_pie: Los sistemas de inteligencia artificial analizan fotografías de la retina y señalan las que necesitan revisión por un especialista.
health: si
grupo: Pruebas oftalmológicas
rel: pruebas/retinografia-y-cribado-de-retinopatia-diabetica, enfermedades/retinopatia-diabetica, novedades/inteligencia-artificial-y-retinografia-autonoma, guias/cribado-de-retinopatia-diabetica-en-espana, pruebas/tomografia-de-coherencia-optica, novedades/oculomica-la-retina-como-ventana-a-la-salud
---
**En resumen**

- **Para qué sirve:** Programas de **aprendizaje profundo** analizan fotografías del fondo de ojo (retinografías) u OCT y clasifican a la persona como «derivar al oftalmólogo» o «repetir el cribado en el plazo habitual». Su uso más extendido es el **cribado de la [retinopatía diabética](../../enfermedades/retinopatia-diabetica/)**; se investigan también para la DMAE, el glaucoma, la retinopatía del prematuro y otras enfermedades.
- **Cómo se hace:** Se toma una retinografía, casi siempre sin dilatar la pupila, en el centro de salud, la farmacia o la óptica. El programa da un resultado en segundos o minutos, sin que nadie lea la imagen (sistemas **autónomos**) o como apoyo a un lector humano (sistemas **asistidos**).
- **Qué significa el resultado:** «Negativo» quiere decir que no se ha detectado retinopatía que requiera derivación **en esa imagen y ese día**; «positivo», que hay que ver al oftalmólogo. Si la imagen no es valorable, se repite o se deriva.
- **Limitaciones:** En los mejores estudios detecta en torno al 87-96 % de la retinopatía que necesita derivación, pero el rendimiento varía mucho entre algoritmos y poblaciones. No ve lo que queda fuera de la foto, no sustituye a una exploración completa y necesita control de calidad, supervisión clínica y un circuito de derivación que funcione.

## Para qué sirve

### El problema que intenta resolver

La [retinopatía diabética](../../enfermedades/retinopatia-diabetica/) no da síntomas hasta fases avanzadas, pero su tratamiento precoz evita la mayoría de las cegueras que provoca. Por eso se recomienda revisar la retina de las personas con diabetes de forma periódica, normalmente con [retinografía no midriática](../retinografia-y-cribado-de-retinopatia-diabetica/). Las cifras del reto son grandes:

- Un metaanálisis de 2021 (Teo y cols., *Ophthalmology*) estimó que el **22 %** de las personas con diabetes tienen algún grado de retinopatía: unos **103 millones** en 2020, y se prevén unos 160 millones en 2045.
- En España, el estudio Di@bet.es (Soriguer y cols., *Diabetologia*, 2012) estimó una prevalencia de diabetes del **13,8 %** en adultos, casi la mitad sin diagnosticar.
- Leer millones de retinografías al año exige muchos lectores entrenados; en muchas zonas del mundo no los hay, y en otras las listas de espera retrasan el resultado.

La inteligencia artificial (IA) promete **leer las imágenes de forma rápida, constante y escalable**, liberar tiempo de los especialistas para los casos que lo necesitan y llevar el cribado a sitios donde no llegaba.

### Cribado, no diagnóstico

Estos sistemas son herramientas de **cribado**: separan a las personas que probablemente tienen una enfermedad que requiere atención de las que probablemente no. **No diagnostican** ni deciden el tratamiento. Una persona con resultado positivo necesita una exploración completa por el oftalmólogo; una persona con síntomas (pérdida de visión, [visión distorsionada](../../sintomas/vision-distorsionada/), [moscas volantes y destellos](../../sintomas/moscas-volantes-y-destellos/)) no debe esperar al cribado.

### Para qué se usa y se investiga

| Aplicación | Estado (finales de 2026) | Comentario |
|---|---|---|
| **Retinopatía diabética** en retinografía | Sistemas autónomos autorizados en EE. UU. y con marcado CE en Europa; en uso en varios programas | La más madura |
| **Edema macular** y otras maculopatías en OCT | Sistemas de apoyo a la decisión y de triaje en investigación y en uso piloto | Gran estudio de DeepMind y Moorfields (De Fauw, *Nat Med*, 2018) |
| [DMAE](../../enfermedades/degeneracion-macular-asociada-a-la-edad/) | Detección y predicción de progresión en estudios | Útil para seguimiento; aún sin uso de cribado poblacional establecido |
| [Glaucoma](../../enfermedades/glaucoma-vision-general/) | Investigación | El diagnóstico exige campo visual y presión; la foto sola no basta |
| [Retinopatía del prematuro](../../enfermedades/retinopatia-del-prematuro/) | Investigación avanzada (i-ROP, Brown y cols., *JAMA Ophthalmol*, 2018) | Prometedora para telemedicina |
| Enfermedades generales desde la retina (riesgo cardiovascular, renal) | Investigación | Ver [oculómica](../../novedades/oculomica-la-retina-como-ventana-a-la-salud/) |

## Cómo se hace

1. **Captura de la imagen.** Un técnico, una enfermera, un óptico-optometrista o personal formado toma una o dos retinografías de cada ojo con un retinógrafo no midriático, en una sala en penumbra para que la pupila se dilate de forma natural. Algunos programas usan gotas dilatadoras si la pupila es pequeña o hay catarata.
2. **Control de calidad.** El propio programa comprueba si la imagen es valorable (enfoque, iluminación, campo). Si no lo es, pide repetirla.
3. **Análisis.** Una red neuronal entrenada con cientos de miles de imágenes clasificadas por expertos busca microaneurismas, hemorragias, exudados, neovasos y signos de edema macular.
4. **Resultado.** En los sistemas **autónomos**, el resultado se entrega sin que lo lea un especialista. En los **asistidos**, el programa marca las imágenes sospechosas o descarta las claramente normales, y un lector humano revisa el resto.
5. **Derivación.** Los positivos se derivan al oftalmólogo con un plazo según la gravedad; los negativos vuelven al calendario habitual de cribado.

### Cómo se prepara y qué se siente

No hay preparación especial: lleva tus gafas y tu informe de diabetes. Notarás un **destello de luz** brillante en cada foto y verás una mancha de color durante unos segundos. Si te ponen gotas dilatadoras, tendrás visión borrosa y deslumbramiento unas horas: no conduzcas hasta que pase.

## Resultados y su interpretación

| Resultado | Qué significa | Qué se hace |
|---|---|---|
| **Sin retinopatía que requiera derivación** | No se detecta retinopatía «más que leve» en las imágenes | Nueva revisión en el intervalo habitual (1-2 años según el riesgo y el programa) |
| **Retinopatía que requiere derivación** | Posible retinopatía moderada o peor, o edema macular | Cita con oftalmología (preferente o normal según el grado) |
| **Retinopatía que amenaza la visión** (si el sistema la distingue) | Posible retinopatía proliferativa o edema macular | Derivación **preferente** |
| **Imagen no valorable** | Pupila pequeña, catarata, parpadeo, mala técnica | Repetir con dilatación o derivar para exploración |

Un resultado negativo **no** sirve si tienes síntomas: ante una pérdida brusca de visión, una cortina o sombra o muchas moscas volantes nuevas con destellos, acude a **urgencias de inmediato**.

## Precisión: lo que dicen los estudios

| Estudio | Diseño | Resultado principal |
|---|---|---|
| **Gulshan y cols.**, *JAMA*, 2016 (Google) | Validación retrospectiva en dos bases de imágenes (EyePACS-1 y Messidor-2) | Área bajo la curva 0,99; sensibilidad 90,3 % y 87,0 %, especificidad 98,1 % y 98,5 % para retinopatía referible |
| **Ting y cols.**, *JAMA*, 2017 (Singapur) | Validación en poblaciones multiétnicas | Buen rendimiento en diez conjuntos de datos de distintos países |
| **Abràmoff y cols.**, *npj Digit Med*, 2018 (IDx-DR, hoy LumineticsCore) | Ensayo pivotal prospectivo en 10 centros de atención primaria de EE. UU., 900 personas | Sensibilidad 87,2 %, especificidad 90,7 %, imágenes valorables 96 %. Base de la autorización de la FDA de abril de 2018, el primer sistema diagnóstico autónomo con IA autorizado en cualquier campo de la medicina |
| **Ipp y cols.**, *JAMA Netw Open*, 2021 (EyeArt) | Prospectivo multicéntrico en EE. UU. | Sensibilidad en torno al 95 % para retinopatía «más que leve» y especificidad en torno al 85 % |
| **Heydon y cols.**, *Br J Ophthalmol*, 2021 | Evaluación en unas 30.000 personas del programa de cribado del NHS inglés | Detectó todos los casos de retinopatía moderada-grave y proliferativa de la muestra; permitiría reducir la carga de lectura humana |
| **Lee y cols.**, *Diabetes Care*, 2021 | Comparación de 7 algoritmos comerciales con imágenes reales de veteranos de EE. UU. | Sensibilidades muy variables (aprox. 51-86 %); alguno rindió peor que los lectores humanos |
| **Ensayo ACCESS** (Wolf y cols., *Nat Commun*, 2024) | Aleatorizado en jóvenes con diabetes | Con IA autónoma en la consulta, completaron el cribado el 100 % frente al 22 % con derivación convencional |

La lección del estudio de Lee es importante: **no todos los algoritmos son iguales**, y un buen resultado en el laboratorio no garantiza un buen resultado con otras cámaras, otras poblaciones u otras condiciones de trabajo. Una experiencia en Tailandia (Beede y cols., 2020) mostró que la iluminación de las salas, la conexión a internet y la organización del trabajo pueden dejar muchas imágenes sin valorar. La historia y los ensayos de los sistemas autónomos se cuentan con más detalle en [inteligencia artificial y retinografía autónoma](../../novedades/inteligencia-artificial-y-retinografia-autonoma/).

## Sensibilidad, especificidad y limitaciones

- **Falsos negativos:** se escapa una parte de la retinopatía, sobre todo leve o en la periferia que no sale en la foto. Por eso el cribado se repite periódicamente.
- **Falsos positivos:** generan derivaciones innecesarias y ansiedad, y pueden saturar las consultas.
- **Solo ve lo que se le enseñó:** un algoritmo de retinopatía diabética puede no avisar de un nevus, un desprendimiento, una [oclusión venosa](../../enfermedades/oclusion-de-la-vena-central-de-la-retina/) o un glaucoma visibles en la misma imagen. Algunos programas mantienen una lectura humana por este motivo.
- **Sesgos:** los sistemas entrenados con poblaciones poco diversas pueden rendir peor en otras etnias, edades o con otras cámaras («cambio de dominio»).
- **Imágenes no valorables:** más frecuentes con pupilas pequeñas, catarata y en personas mayores; son las que más riesgo tienen.
- **Sesgo de automatización:** los profesionales pueden confiar en exceso en la máquina y bajar la guardia.
- **Responsabilidad y regulación:** en la Unión Europea, estos programas son **productos sanitarios** (Reglamento (UE) 2017/745) y, como sistemas de IA de alto riesgo, quedan sujetos además al Reglamento europeo de inteligencia artificial (Reglamento (UE) 2024/1689), cuyas obligaciones se aplican de forma escalonada; el acuerdo político de 2026 sobre el paquete «Digital Omnibus» prevé aplazar las de alto riesgo para la IA integrada en productos regulados, como los sanitarios, hasta agosto de 2028. La Organización Mundial de la Salud publicó en 2021 una guía sobre ética y gobernanza de la IA en salud.
- **Privacidad:** las retinografías son datos de salud; pregunta dónde se procesan y se guardan.

## Riesgos

La retinografía no tiene riesgos físicos: el destello es inocuo. Si se usan gotas dilatadoras, de forma muy rara pueden desencadenar un [glaucoma agudo de ángulo cerrado](../../enfermedades/glaucoma-agudo-de-angulo-cerrado/) en ojos predispuestos (dolor intenso, ojo rojo, visión borrosa, halos y vómitos: urgencias). El riesgo principal de la IA es **clínico**: un falso negativo que retrase un tratamiento, o un circuito en el que nadie revise los positivos.

## Situación en España

En España, el [cribado de la retinopatía diabética](../../guias/cribado-de-retinopatia-diabetica-en-espana/) con retinografía no midriática en atención primaria está implantado en la mayoría de las comunidades autónomas, con lectura por médicos de familia formados, optometristas u oftalmólogos según el programa. Varios servicios de salud y hospitales han incorporado o pilotan sistemas de IA con marcado CE para priorizar la lectura; la implantación es desigual y no existe todavía un estándar nacional. En el Reino Unido, el NHS Diabetic Eye Screening Programme evalúa el uso de IA para sustituir parte de la primera lectura humana.

## Quién hace qué

| Profesional | Papel |
|---|---|
| **Médico y enfermera de familia** | Incluir a todas las personas con diabetes en el cribado, tomar o leer las retinografías, explicar el resultado, controlar glucosa, tensión y lípidos, y gestionar la derivación |
| **Óptico-optometrista** | En algunos programas toma o lee las imágenes; detecta y deriva hallazgos en sus revisiones |
| **Oftalmólogo** | Supervisa la calidad del programa, valora a los derivados y trata |
| **Técnicos y gestores** | Mantener cámaras, conexión, auditoría de resultados y protección de datos |

## Preguntas para la consulta

- ¿Quién revisa mis imágenes: una persona, un programa o ambos?
- Si sale positivo, ¿cuánto tardaré en ver al oftalmólogo?
- ¿Cada cuánto debo repetir el cribado?
- ¿Qué debo hacer si noto cambios en la vista antes de la próxima revisión?

## Fuentes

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
11. Organización Mundial de la Salud. [Ethics and governance of artificial intelligence for health](https://www.who.int/publications/i/item/9789240029200). 2021.
12. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, de inteligencia artificial. *Diario Oficial de la Unión Europea*.
