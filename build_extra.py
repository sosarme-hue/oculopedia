"""Oculopedia · páginas especiales: portada, páginas del proyecto, buscador, congresos, blog y 404."""
import html, json, os, re, unicodedata

esc = html.escape
ROOT = os.path.dirname(os.path.abspath(__file__))


def slugify(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def catalogo():
    """Filas de CATALOGO.txt: sección ES | sección EN | nº | slug ES | slug EN | título ES | título EN | grupo ES | grupo EN | img."""
    rows = []
    for line in open(os.path.join(ROOT, "CATALOGO.txt"), encoding="utf-8"):
        if "|" in line and not line.startswith("#"):
            rows.append(line.rstrip("\n").split("|"))
    return rows


def build(lang, g, allsec, search):
    for slug, _ in g["PROJECT"][lang]:
        if os.path.exists(os.path.join(g["pages_dir"](lang), slug + ".md")):
            g["simple_page"](lang, slug, search)
    congresos(lang, g, search)
    blog(lang, g, search)
    es_ = lang == "es"
    sp = "buscar/index.html" if es_ else "en/search/index.html"
    body = ('<header class="phead wrap"><span class="eyebrow">' + ("Buscador" if es_ else "Search") + '</span><h1>' + ("Buscar en Oculopedia" if es_ else "Search Oculopedia") + '</h1>'
            '<p class="lead">' + ("Escribe un síntoma, una enfermedad, una prueba, un tratamiento o una sigla (DMAE, OCT, PIO, LASIK…). Busca en títulos, apartados y texto de todas las fichas, y tolera faltas de ortografía." if es_ else "Type a symptom, a condition, a test, a treatment or an abbreviation (AMD, OCT, IOP, LASIK…). It searches titles, headings and text of every article and tolerates typos.") + '</p></header>'
            '<section class="wrap section srch-page"><div id="srch-page"><noscript>' + ("El buscador necesita JavaScript." if es_ else "The search needs JavaScript.") + '</noscript></div></section>')
    g["write"](sp, g["page"](lang, sp, "Buscar" if es_ else "Search", "Buscador de Oculopedia" if es_ else "Search Oculopedia", body, alt=("en/search/index.html" if es_ else "buscar/index.html")))
    home(lang, g, allsec)
    if lang == "es":
        out = ('<header class="phead wrap"><span class="eyebrow">404</span><h1>Página no encontrada</h1>'
               '<p class="lead">La dirección no existe o ha cambiado. Puedes volver a la portada o buscar en todos los temas.</p>'
               '<p><a class="btn primary" href="/">Volver a la portada</a></p></header>')
        h = g["page"]("es", "404.html", "Página no encontrada", "La página que buscas no existe.", out)
        h = h.replace('href="./', 'href="/').replace('src="./', 'src="/')
        g["write"]("404.html", h)


# ---------- Portada (sobre el diseño de Alex: /home/user/ref/oculo-home.html) ----------
# Tarjetas del mapa de la especialidad: (id, tipo, título ES, título EN, descripción ES, descripción EN, [(sección ES, números) …])
# Las enfermedades y la optometría siguen los grupos del catálogo; pruebas, tratamientos y fármacos se reparten en tarjetas más cortas.
GROUP_DESC = {
    "Córnea": ("La ventana transparente del ojo: queratocono, queratitis, distrofias y erosiones.", "The eye's clear window: keratoconus, keratitis, dystrophies and erosions."),
    "Superficie ocular y conjuntiva": ("Película lagrimal, ojo seco, conjuntivitis y lesiones de la conjuntiva.", "Tear film, dry eye, conjunctivitis and conjunctival lesions."),
    "Cristalino y catarata": ("Transparencia, posición y sustitución del cristalino.", "Lens clarity, position and replacement."),
    "Glaucoma y presión ocular": ("Nervio óptico, ángulo y seguimiento del riesgo de progresión.", "Optic nerve, angle and monitoring the risk of progression."),
    "Mácula": ("Visión central, detalle y cambios maculares.", "Central vision, detail and macular changes."),
    "Retina vascular y diabetes": ("Circulación retiniana, enfermedad sistémica y daño visual.", "Retinal circulation, systemic disease and visual damage."),
    "Vítreo y retina periférica": ("Tracción, roturas y desprendimientos de retina.", "Traction, tears and retinal detachment."),
    "Uveítis e inflamación intraocular": ("Localización, causa y repercusión de la inflamación del ojo.", "Where eye inflammation sits, its causes and impact."),
    "Neuroftalmología": ("Vías visuales, pupilas, nervios oculomotores y conexión con el cerebro.", "Visual pathways, pupils, eye-movement nerves and the brain."),
    "Oftalmología pediátrica y genética": ("Desarrollo visual, alteraciones congénitas y enfermedades hereditarias.", "Visual development, congenital conditions and inherited disease."),
    "Estrabismo y motilidad": ("Alineación, movimientos oculares y cooperación binocular.", "Alignment, eye movements and binocular cooperation."),
    "Párpados y vías lagrimales": ("Protección del ojo, posición de los párpados y drenaje de las lágrimas.", "Eye protection, eyelid position and tear drainage."),
    "Órbita": ("La cavidad que aloja el ojo: inflamación, infección y proptosis.", "The socket around the eye: inflammation, infection and proptosis."),
    "Tumores oculares": ("Tumores del ojo, los párpados, la conjuntiva y la órbita.", "Tumours of the eye, eyelids, conjunctiva and orbit."),
    "El ojo y otras enfermedades": ("Diabetes, hipertensión, enfermedades autoinmunes, infecciones y fármacos.", "Diabetes, hypertension, autoimmune disease, infections and medicines."),
    "Refracción y compensación óptica": ("Medir el error refractivo y relacionarlo con la función visual y las necesidades personales.", "Measuring refractive error and relating it to visual function and personal needs."),
    "Gafas y lentes de contacto": ("Adaptación, tolerancia, seguridad y seguimiento de la corrección.", "Fitting, tolerance, safety and follow-up of optical correction."),
    "Visión binocular y acomodación": ("Cómo enfocan y trabajan juntos los dos ojos.", "How the two eyes focus and work together."),
    "Baja visión y rehabilitación visual": ("Apoyos funcionales para aprovechar la visión y ganar autonomía.", "Functional support to make the most of vision and gain independence."),
    "Ejercicio profesional": ("La profesión, sus competencias y la coordinación con oftalmología.", "The profession, its scope and working with ophthalmology."),
}
SPLITS = [
    ("exploracion", "test", "Exploración y diagnóstico", "Examination and diagnosis", "Qué aporta cada exploración, qué mide y qué no permite concluir por sí sola.", "What each examination adds, what it measures and what it cannot establish on its own.", [("pruebas", [1, 2, 3, 4, 5, 6, 14, 16, 18, 19, 20, 21])]),
    ("imagen", "test", "Imagen y función visual", "Imaging and visual function", "Pruebas complementarias elegidas según la pregunta clínica.", "Additional tests chosen according to the clinical question.", [("pruebas", [7, 8, 9, 10, 11, 12, 13, 15, 17, 22, 23, 24, 25])]),
    ("cir-anterior", "treatment", "Catarata, córnea y cirugía refractiva", "Cataract, cornea and refractive surgery", "Procedimientos explicados con sus objetivos, límites y seguimiento.", "Procedures explained through their goals, limits and follow-up.", [("tratamientos", [1, 2, 3, 4, 5, 6, 15, 16])]),
    ("cir-retina", "treatment", "Retina y glaucoma: láser y cirugía", "Retina and glaucoma: laser and surgery", "Inyecciones, láser y cirugía para proteger la retina y el nervio óptico.", "Injections, laser and surgery to protect the retina and optic nerve.", [("tratamientos", [7, 8, 9, 10, 11, 12, 13, 14, 21, 23, 24])]),
    ("cir-anejos", "treatment", "Estrabismo, párpados y órbita", "Strabismus, eyelids and orbit", "Cirugía de los músculos, los párpados, las vías lagrimales y la órbita, y el tratamiento de la ambliopía.", "Surgery of the eye muscles, eyelids, tear ducts and orbit, and amblyopia treatment.", [("tratamientos", [17, 18, 19, 20, 22, 25, 26])]),
    ("far-superficie", "treatment", "Colirios: superficie, infección e inflamación", "Eye drops: surface, infection and inflammation", "Uso correcto, controles y precauciones. No iniciar ni cambiar colirios por cuenta propia.", "Correct use, monitoring and precautions. Do not start or change eye drops on your own.", [("farmacos", [1, 2, 3, 4, 5, 6, 7, 8, 22])]),
    ("far-glaucoma", "treatment", "Glaucoma, pupila y anestesia", "Glaucoma, pupil and anaesthesia", "Hipotensores oculares, midriáticos, ciclopléjicos y anestésicos tópicos.", "Pressure-lowering drops, mydriatics, cycloplegics and topical anaesthetics.", [("farmacos", [9, 10, 11, 12, 13, 14, 19])]),
    ("far-retina", "treatment", "Retina, miopía y biológicos", "Retina, myopia and biologics", "Anti-VEGF, inhibidores del complemento, implantes, atropina y biológicos, sin pautas individuales.", "Anti-VEGF, complement inhibitors, implants, atropine and biologics, without individual regimens.", [("farmacos", [15, 16, 17, 18, 20, 21])]),
]
CHECK = [("He anotado cuándo empezó el cambio, si fue brusco o progresivo y cómo afecta a mis actividades.", "I have noted when the change began, whether it was sudden or gradual and how it affects my activities."),
         ("Tengo una lista de colirios, medicamentos, alergias y enfermedades (diabetes, tensión, tiroides…).", "I have a list of eye drops, medicines, allergies and conditions (diabetes, blood pressure, thyroid…)."),
         ("Llevaré las gafas, las lentes de contacto y su graduación si la tengo.", "I will bring my glasses, contact lenses and prescription if I have it."),
         ("Llevaré informes y pruebas anteriores (OCT, campimetría, retinografías).", "I will bring previous reports and tests (OCT, visual fields, retinal photos)."),
         ("He pensado qué tareas visuales me cuestan: leer, conducir, pantallas, escaleras.", "I have thought about which visual tasks are hard: reading, driving, screens, stairs."),
         ("Quiero aclarar el plan, los controles y qué cambios me obligan a consultar antes.", "I want to clarify the plan, the follow-up and which changes mean I should come back sooner.")]
TERMS = [("Agudeza visual", "Visual acuity", "Capacidad de distinguir detalles en condiciones de medida definidas; se expresa en decimales o en fracción de Snellen.", "The ability to resolve detail under defined conditions; recorded as a decimal, a Snellen fraction or logMAR."),
         ("Refracción", "Refraction", "Medida del estado óptico del ojo para saber qué corrección necesita.", "Measuring the eye's optical state to find out what correction it needs."),
         ("Dioptría", "Dioptre", "Unidad de potencia óptica: el inverso de la distancia focal en metros.", "Unit of optical power: the reciprocal of focal length in metres."),
         ("Acomodación", "Accommodation", "Cambio de enfoque del cristalino para ver a distintas distancias; se pierde con la edad (presbicia).", "The lens changing focus for different distances; it declines with age (presbyopia)."),
         ("Presión intraocular", "Intraocular pressure", "Presión del líquido dentro del ojo; es un factor de riesgo del glaucoma, no un diagnóstico.", "The pressure of the fluid inside the eye; a risk factor for glaucoma, not a diagnosis."),
         ("Campo visual", "Visual field", "Extensión del espacio que se percibe con la mirada fija en un punto.", "The extent of space seen while looking straight at one point."),
         ("Baja visión", "Low vision", "Pérdida visual que no se corrige con gafas, lentillas ni cirugía y limita las actividades; se beneficia de rehabilitación.", "Sight loss not corrected by glasses, contact lenses or surgery that limits activities; rehabilitation helps.")]
QUIZ = [
    ("¿Medir la agudeza visual equivale a explorar todo el ojo?", "Does measuring visual acuity equal a full eye examination?", ["Sí", "No", "Solo si se mide sin gafas"], ["Yes", "No", "Only when measured without glasses"], 1,
     "La agudeza mide una parte de la función visual. La exploración ocular necesita además otras medidas, la lámpara de hendidura y el fondo de ojo según el caso.", "Acuity measures one aspect of visual function. An eye examination also needs other measurements, the slit lamp and a fundus examination as appropriate."),
    ("¿Una sola cifra de presión intraocular permite diagnosticar o descartar un glaucoma?", "Can one eye-pressure reading diagnose or exclude glaucoma?", ["Siempre", "No, hacen falta el nervio óptico, el campo visual y otras pruebas", "Solo si la cifra es redonda"], ["Always", "No, the optic nerve, visual field and other tests are needed", "Only if the number is round"], 1,
     "El diagnóstico integra el aspecto del nervio óptico, el campo visual, el ángulo y otros datos. Hay glaucomas con presión normal e hipertensión ocular sin glaucoma.", "Diagnosis brings together the optic nerve, visual field, angle and other findings. There is glaucoma with normal pressure and ocular hypertension without glaucoma."),
    ("¿Quién mide la refracción y adapta gafas y lentes de contacto?", "Who measures refraction and fits glasses and contact lenses?", ["El óptico-optometrista (y también el oftalmólogo)", "Solo el cirujano", "Solo el neurólogo"], ["The optometrist (and also the ophthalmologist)", "Only the surgeon", "Only the neurologist"], 0,
     "Son tareas propias de la optometría, que deriva al oftalmólogo cuando detecta signos de enfermedad. Las competencias concretas dependen de cada país.", "These are core optometry tasks, with referral to an ophthalmologist when signs of disease are found. The exact scope depends on each country."),
    ("¿Una pantalla sin calibrar puede dar una graduación fiable?", "Can an uncalibrated screen give a reliable prescription?", ["Sí", "No", "Sí, si se amplía la letra"], ["Yes", "No", "Yes, if the letters are enlarged"], 1,
     "El tamaño, la distancia, la luz y la acomodación deben controlarse; una graduación necesita una refracción hecha por un profesional.", "Size, distance, lighting and accommodation must be controlled; a prescription needs a refraction by a professional."),
    ("¿Corregir la miopía y frenar su progresión son el mismo objetivo?", "Are correcting myopia and slowing its progression the same goal?", ["Sí, siempre", "No", "Solo en adultos"], ["Yes, always", "No", "Only in adults"], 1,
     "Las gafas convencionales enfocan la imagen; para frenar la miopía infantil se usan lentes de diseño especial, ortoqueratología, atropina en baja dosis y más tiempo al aire libre.", "Standard glasses focus the image; to slow childhood myopia, special lens designs, orthokeratology, low-dose atropine and more time outdoors are used."),
    ("¿La baja visión se limita a elegir una lupa?", "Is low-vision care just about choosing a magnifier?", ["Sí", "Solo si la persona lee", "No: incluye objetivos, entorno, ayudas y entrenamiento"], ["Yes", "Only if the person reads", "No: it includes goals, environment, aids and training"], 2,
     "La rehabilitación visual busca función y autonomía, con ayudas, iluminación, contraste y entrenamiento adaptados a cada actividad.", "Vision rehabilitation aims for function and independence, with aids, lighting, contrast and training adapted to each activity."),
    ("¿Un mapa de colores de la OCT sustituye la interpretación profesional?", "Does an OCT colour map replace professional interpretation?", ["No", "Sí, si sale en verde", "Sí, si el aparato es nuevo"], ["No", "Yes, if it is green", "Yes, if the machine is new"], 0,
     "La calidad de la imagen, la segmentación y la base de datos de referencia importan; un color o un grosor no es un diagnóstico.", "Image quality, segmentation and the reference database matter; a colour or a thickness is not a diagnosis."),
    ("Si aparecen de pronto muchas moscas volantes nuevas, destellos o una cortina…", "If many new floaters, flashes or a curtain suddenly appear…", ["Conviene esperar a la próxima revisión de gafas", "Hace falta atención inmediata", "Basta con una foto del ojo"], ["Wait for the next glasses check", "Immediate care is needed", "A photo of the eye is enough"], 1,
     "Pueden indicar un desgarro o un desprendimiento de retina. Hay que acudir de inmediato para una exploración con la pupila dilatada.", "They can mean a retinal tear or detachment. Seek care immediately for a dilated eye examination."),
]


def home(lang, g, allsec):
    E = g["esc"]
    es = lang == "es"
    L = (lambda a, b: a if es else b)
    path = "" if es else "en/"
    r = "./" if es else "../"
    S_EN = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))
    ES_ITEMS = {sec: {i["slug"] for i in its} for sec, its in g["ALLSEC_ES"].items()}
    cat = catalogo()
    by_num = {(row[0], int(row[2])): row for row in cat}
    count = lambda sec: sum(1 for row in cat if row[0] == sec)

    def link(ses, slug):
        """(url relativa desde la portada, sólo en español) o (None, False) si la ficha aún no existe."""
        es_ok = slug in ES_ITEMS.get(ses, set())
        if es:
            return (f"{ses}/{slug}/", False) if es_ok else (None, False)
        en = g["PAIR"].get(f"{ses}/{slug}/")
        if en and en.split("/")[0] in g["avail"]("en"):
            return en, False
        return (f"../{ses}/{slug}/", True) if es_ok else (None, False)

    S_MENU = {a[0]: b[1] for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"][lang])}

    def sec_url(ses):
        """Índice de la sección; si aún no tiene fichas, el buscador con el nombre de la sección (nunca un enlace roto)."""
        if es and ses in g["avail"]("es"):
            return f"{ses}/"
        if not es and S_EN[ses] in g["avail"]("en"):
            return f"{S_EN[ses]}/"
        if not es and ses in g["avail"]("es"):
            return f"../{ses}/"
        from urllib.parse import quote
        return ("buscar/?q=" if es else "search/?q=") + quote(S_MENU[ses])

    def href(ref, fallback=None):
        ses, slug = ref.split("/")
        u, _ = link(ses, slug)
        return u or fallback or sec_url(ses)

    # ----- cifras del catálogo -----
    n_enf, n_opt, n_pru, n_tra, n_far, n_sin = (count(s) for s in ("enfermedades", "optometria", "pruebas", "tratamientos", "farmacos", "sintomas"))
    n_all = len(cat)

    # ----- héroe -----
    chips = [("Catarata", "Cataract", "enfermedades/catarata-relacionada-con-la-edad"), ("Glaucoma", "Glaucoma", "enfermedades/glaucoma-vision-general"),
             ("Miopía", "Myopia", "optometria/miopia"), ("Ojo seco", "Dry eye", "enfermedades/ojo-seco"), ("DMAE", "AMD", "enfermedades/degeneracion-macular-asociada-a-la-edad"),
             ("Ojo rojo", "Red eye", "sintomas/ojo-rojo")]
    chips_h = "".join(f'<a href="{href(ref)}">{E(L(a, b))}</a>' for a, b, ref in chips)
    helm = href("personajes/hermann-von-helmholtz")
    anat = href("ojo-y-vision/anatomia-del-ojo")
    eye_alt = L("Esquema anatómico del ojo humano en corte: córnea, cámaras anterior y posterior, pupila, iris, cristalino, cuerpo ciliar, ligamento suspensorio, humor vítreo, retina, mácula, fóvea, coroides, esclera, papila y nervio óptico. La animación muestra la luz enfocándose sobre la retina, en la fóvea, y la señal saliendo por el nervio óptico.",
                "Anatomical cross-section of the human eye: cornea, anterior and posterior chambers, pupil, iris, lens, ciliary body, suspensory ligament, vitreous humour, retina, macula, fovea, choroid, sclera, optic disc and optic nerve. The animation shows light focusing on the retina at the fovea and the signal leaving through the optic nerve.")
    fig = (f'<figure class="ofig oeye"><div class="oeye-bg"><img src="{r}assets/img/ojo-{lang}.svg" data-still="{r}assets/img/ojo-{lang}-fijo.svg" width="492" height="469" alt="{E(eye_alt)}" fetchpriority="high" decoding="async">'
           f'<div class="oeye-ctl"><button type="button" data-a11y="rm" aria-pressed="false">{L("Detener animación", "Stop animation")}</button>'
           f'<button type="button" data-zoom="{r}assets/img/ojo-{lang}.svg" data-zoom-still="{r}assets/img/ojo-{lang}-fijo.svg">{L("Ampliar esquema", "Enlarge diagram")}</button></div></div>'
           f'<figcaption><span class="eyebrow">{L("Anatomía del ojo humano", "Anatomy of the human eye")}</span><strong>{L("Cómo enfoca el ojo la luz.", "How the eye focuses light.")}</strong>'
           f'<p>{L("La córnea y el cristalino enfocan la imagen sobre la retina. En la fóvea, que recibe la imagen de lo que miramos, los conos permiten ver los detalles con gran precisión; en otras zonas, los bastones ayudan a ver con poca luz. La información llega al cerebro a través del nervio óptico.", "The cornea and lens focus the image on the retina. At the fovea, which receives the image of what we look at, cones let us see fine detail with great precision; elsewhere, rods help us see in dim light. The information reaches the brain through the optic nerve.")}</p>'
           f'<p><a href="{anat}">{L("Ver la anatomía del ojo →", "Explore the anatomy of the eye →")}</a></p>'
           f'<a href="https://commons.wikimedia.org/wiki/File:Schematic_diagram_of_the_human_eye_en.svg" target="_blank" rel="noopener">{L("Esquema: Rhcastilhos y Jmarchn, Wikimedia Commons · Dominio público · traducción y animación de Oculopedia", "Diagram: Rhcastilhos and Jmarchn, Wikimedia Commons · Public domain · animation by Oculopedia")}</a></figcaption></figure>'
           f'<dialog class="ozoom" id="oeye-zoom" aria-label="{L("Esquema del ojo ampliado", "Enlarged eye diagram")}"><div class="ozoom-bar"><span>{L("Anatomía del ojo humano", "Anatomy of the human eye")}</span><a href="{r}assets/img/ojo-{lang}-fijo.svg" target="_blank" rel="noopener">{L("Abrir en pestaña nueva", "Open in a new tab")}</a><button type="button" data-a11y="rm" aria-pressed="false">{L("Detener animación", "Stop animation")}</button><button type="button" data-close>{L("Cerrar ✕", "Close ✕")}</button></div>'
           f'<img src="" width="492" height="469" alt="{E(eye_alt)}"></dialog>')
    stats = [(str(n_enf), L("enfermedades y problemas oculares", "eye conditions")), (str(n_opt), L("temas propios de optometría", "dedicated optometry topics")),
             (f"{n_pru} + {n_tra}", L("pruebas y tratamientos", "tests and treatments")), (str(n_all), L("temas, en español y en inglés", "topics, in Spanish and English"))]
    stats_h = "".join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in stats)
    hero = (f'<div class="ohero" id="inicio"><div class="wrap"><div class="ohero-grid"><div><p class="eyebrow">{L("Salud ocular", "Eye health")}</p>'
            f'<h1>{L("Ver bien, cuidar los ojos.<br><em>Oftalmología y optometría.</em>", "See well, care for your eyes.<br><em>Ophthalmology and optometry.</em>")}</h1>'
            f'<p class="olead">{L("Cómo funciona el ojo, por qué enferma y cómo se protege la visión. Oftalmología y optometría basadas en la evidencia: enfermedades oculares, diagnóstico y tratamiento, refracción, visión binocular, lentes de contacto y rehabilitación visual, con fuentes científicas citadas.", "How the eye works, why it falls ill and how sight is protected. Evidence-based ophthalmology and optometry: eye diseases, diagnosis and treatment, refraction, binocular vision, contact lenses and vision rehabilitation, with cited scientific sources.")}</p>'
            f'<form class="search" id="hero-search" role="search"><input id="hero-q" type="search" placeholder="{L("Busca catarata, miopía, glaucoma…", "Search cataract, myopia, glaucoma…")}" aria-label="{L("Buscar en Oculopedia", "Search Oculopedia")}" autocomplete="off"><button type="submit">{L("Buscar", "Search")}</button></form>'
            f'<div class="ochips">{chips_h}</div>'
            f'<div class="oa11y" role="group" aria-label="{L("Lectura accesible", "Accessible reading")}"><span class="oa11y-t"><b aria-hidden="true">Aa</b> {L("Lectura accesible", "Accessible reading")}</span>'
            f'<button type="button" data-a11y="fs-" aria-label="{L("Reducir el texto", "Smaller text")}">A−</button><span class="a11yv" aria-live="polite">100 %</span><button type="button" data-a11y="fs+" aria-label="{L("Aumentar el texto", "Larger text")}">A+</button>'
            f'<button type="button" data-a11y="hc" aria-pressed="false">{L("Alto contraste", "High contrast")}</button><button type="button" data-a11y="rm" aria-pressed="false">{L("Detener animaciones", "Stop animations")}</button></div>'
            f'<p class="onote">{L("Para pacientes, estudiantes y profesionales. Una fotografía, una pantalla o un cuestionario no sustituyen una exploración ocular.", "For patients, students and professionals. A photograph, a screen or a questionnaire cannot replace an eye examination.")}</p></div>'
            f'{fig}</div><div class="ostats">{stats_h}</div></div></div>')

    # ----- aviso: la pérdida súbita de visión no espera -----
    band = (f'<div class="oband" id="urgente"><div class="wrap"><b>{L("La pérdida súbita de visión no espera", "Sudden loss of vision cannot wait")}</b><div>'
            f'<p>{L("Atención inmediata, sin esperar unas horas: pérdida brusca de visión, cortina o sombra nueva o muchas moscas volantes nuevas con destellos (posible desprendimiento de retina) y quemadura química (lava el ojo con agua abundante y ve a urgencias). Un ojo rojo con dolor intenso también se valora en urgencias. Esta web no hace triaje: ante la duda, urgencias o 112.", "Immediate care, not in a few hours: sudden loss of vision, a new curtain or shadow, or many new floaters with flashes (possible retinal detachment), and a chemical injury (rinse the eye with plenty of water and go to emergency care). A red eye with severe pain also needs emergency assessment. This site does not triage: if in doubt, go to A&E or eye casualty, or call 112 in Europe or your local emergency number.")}</p>'
            f'<a href="{href("urgencias/perdida-brusca-de-vision-actuacion-inmediata")}">{L("Pérdida brusca de visión: qué hacer", "Sudden vision loss: what to do")}</a> · '
            f'<a href="{href("urgencias/urgencias-oculares-cuando-ir-ya")}">{L("Urgencias oculares: cuándo ir ya", "Eye emergencies: when to go now")}</a> · '
            f'<a href="https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/retinal-detachment" target="_blank" rel="noopener">National Eye Institute ↗</a></div></div></div>')

    # ----- del síntoma al contexto -----
    SYM = [("Visión borrosa", "Blurred vision", "Refracción, medios ópticos y otras causas.", "Refraction, optical media and other causes.", "sintomas/vision-borrosa"),
           ("Ojo rojo o irritado", "Red or irritated eye", "Superficie, inflamación y contexto clínico.", "Surface, inflammation and clinical context.", "sintomas/ojo-rojo"),
           ("Moscas volantes y destellos", "Floaters and flashes", "Vítreo y retina: leer sin retrasar la consulta urgente.", "Vitreous and retina: read without delaying urgent care.", "sintomas/moscas-volantes-y-destellos"),
           ("Visión doble", "Double vision", "Alineación, motilidad y evaluación profesional.", "Alignment, motility and professional assessment.", "sintomas/vision-doble"),
           ("Cambios de visión central", "Central vision changes", "Mácula, distorsión y pérdida de detalle.", "Macula, distortion and loss of detail.", "sintomas/vision-distorsionada"),
           ("Visión en la infancia", "Children's vision", "Desarrollo, ambliopía y colaboración entre profesionales.", "Development, amblyopia and working together.", "ojo-y-vision/el-desarrollo-de-la-vision-en-la-infancia"),
           ("Molestias con lentillas", "Contact lens discomfort", "Adaptación, tolerancia y seguridad.", "Fitting, tolerance and safety.", "optometria/higiene-y-complicaciones-de-las-lentillas"),
           ("Dificultades en la vida diaria", "Daily living difficulties", "Baja visión, ayudas y accesibilidad.", "Low vision, aids and accessibility.", "optometria/baja-vision-evaluacion-funcional")]
    sym_h = "".join(f'<a href="{href(ref)}"><strong>{E(L(a, b))}</strong><span>{E(L(c, d))}</span></a>' for a, b, c, d, ref in SYM)
    sintomas = (f'<section class="osec" id="orientacion"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Del síntoma al contexto", "From symptoms to context")}</p><h2>{L("¿Qué necesitas comprender?", "What would you like to understand?")}</h2></div>'
                f'<p>{L("Accesos para orientar la lectura. No clasifican la gravedad ni diagnostican una causa: cada ficha explica los signos de alarma y quién debe valorarlo.", "Ways into the encyclopedia. They do not grade severity or diagnose a cause: each article explains warning signs and who should assess it.")}</p></div>'
                f'<div class="osym">{sym_h}</div><p class="omore"><a href="{sec_url("sintomas")}">{L(f"Los {n_sin} síntomas oculares →", f"All {n_sin} eye symptoms →")}</a></p></div></section>')

    # ----- mapa de la especialidad -----
    cards = []
    for sec, kind in (("enfermedades", "disease"), ("optometria", "optometry")):
        order = []
        for row in cat:
            if row[0] == sec and row[7] not in order:
                order.append(row[7])
        for grp in order:
            rows = [row for row in cat if row[0] == sec and row[7] == grp]
            d = GROUP_DESC.get(grp, ("", ""))
            cards.append((slugify(grp), kind, grp, rows[0][8], d[0], d[1], rows))
    for cid, kind, tes, ten, des, den, refs in SPLITS:
        rows = [by_num[(s, n)] for s, nums in refs for n in nums if (s, n) in by_num]
        cards.append((cid, kind, tes, ten, des, den, rows))
    KIND = {"disease": L("Enfermedades", "Conditions"), "optometry": L("Optometría", "Optometry"), "test": L("Pruebas", "Tests"), "treatment": L("Tratamientos", "Treatments")}
    total = 0
    card_h = []
    for cid, kind, tes, ten, des, den, rows in cards:
        tl = []
        for row in rows:
            u, es_only = link(row[0], row[3])
            t = row[5] if es else row[6]
            if u:
                tl.append(f'<a href="{u}"' + (' hreflang="es"' if es_only else "") + f'>{E(t)}' + (' <small>(ES)</small>' if es_only else "") + '</a>')
            else:
                tl.append(f'<span>{E(t)}</span>')
            total += 1
        card_h.append(f'<article class="ocard" data-k="{kind}" data-id="{cid}"><span class="otag">{E(KIND[kind])}</span><h3>{E(L(tes, ten))}</h3><p>{E(L(des, den))}</p><div class="otopics">{"".join(tl)}</div></article>')
    scopes = [("all", L("Todo", "All"))] + [(k, v) for k, v in KIND.items()]
    scope_h = "".join(f'<button type="button" data-scope="{k}" aria-pressed="{"true" if k == "all" else "false"}">{E(v)}</button>' for k, v in scopes)
    opts = f'<option value="">{L("Todas las áreas", "All areas")}</option>' + "".join(f'<option value="{c[0]}" data-k="{c[1]}">{E(L(c[2], c[3]))}</option>' for c in cards)
    secl = " · ".join(f'<a href="{sec_url(s[0])}">{E(t[1])}</a>' for s, t in zip(g["SECTIONS"]["es"], g["SECTIONS"][lang]))
    mapa = (f'<section class="osec" id="catalogo"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("El mapa de la especialidad", "The map of the specialty")}</p><h2>{L("Explora la enciclopedia.", "Explore the encyclopedia.")}</h2></div>'
            f'<p>{L(f"{n_enf} enfermedades y problemas oculares, {n_opt} temas de optometría, {n_pru} pruebas y {n_tra + n_far} tratamientos y fármacos. Cada tema enlaza con su ficha completa, con fuentes y fecha de actualización.", f"{n_enf} eye conditions, {n_opt} optometry topics, {n_pru} tests and {n_tra + n_far} treatments and medicines. Each topic links to its full article, with sources and an update date.")}</p></div>'
            f'<div class="oscope" role="group" aria-label="{L("Tipo de contenido", "Content type")}">{scope_h}</div>'
            f'<div class="ofilter"><input type="search" id="oc-q" aria-label="{L("Filtrar temas", "Filter topics")}" placeholder="{L(f"Filtrar entre {total} temas…", f"Filter {total} topics…")}"><select id="oc-area" aria-label="{L("Área", "Area")}">{opts}</select><button type="button" class="obtn" id="oc-reset">{L("Restablecer", "Reset")}</button></div>'
            f'<p class="ocount" id="oc-n" role="status" aria-live="polite"></p><div class="ogrid" id="oc-cards">{"".join(card_h)}</div>'
            f'<p class="oalt" id="oc-alt" hidden></p><p class="ocount" id="oc-none" hidden>{L("No hay coincidencias. Prueba otro término o restablece los filtros.", "No matches. Try another term or reset the filters.")}</p>'
            f'<div class="oall"><button type="button" class="obtn" id="oc-more" hidden>{L("Ver todas las áreas", "Show all areas")}</button></div>'
            f'<p class="onote">{L("Todas las secciones: ", "All sections: ")}{secl}</p></div></section>')
    mapa_js = ("<script>(function(){var C=document.getElementById('oc-cards');if(!C)return;var cards=[].slice.call(C.children),scope='all',exp=false,"
               "q=document.getElementById('oc-q'),ar=document.getElementById('oc-area'),n=document.getElementById('oc-n'),more=document.getElementById('oc-more'),none=document.getElementById('oc-none'),"
               "sb=[].slice.call(document.querySelectorAll('.och .oscope button')),ES=" + json.dumps(es) + ";"
               "function nm(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();}"
               "cards.forEach(function(c){c._t=[].slice.call(c.querySelectorAll('.otopics>*'));c._h=nm(c.querySelector('h3').textContent);});"
               "function opts(){[].slice.call(ar.options).forEach(function(o){o.hidden=!!(o.value&&scope!=='all'&&o.dataset.k!==scope);});if(ar.selectedOptions[0]&&ar.selectedOptions[0].hidden)ar.value='';}"
               "cards.forEach(function(c){var b=document.createElement('button');b.type='button';b.className='omoret';b.hidden=true;b.addEventListener('click',function(){c._x=true;run();});c.appendChild(b);c._b=b;});"
               "var alt=document.getElementById('oc-alt');"
               "function run(){var s=nm(q.value.trim()),a=ar.value,nt=0,ng=0,shown=0,hits=[];cards.forEach(function(c){var ok=(scope==='all'||c.dataset.k===scope)&&(!a||c.dataset.id===a),v=0,lim=!s&&!a&&!exp&&!c._x;"
               "c._t.forEach(function(t){var m=ok&&(!s||nm(t.textContent).indexOf(s)>=0);t.hidden=!m||(lim&&v>=6);if(m)v++;});"
               "c._b.hidden=!(lim&&v>6);c._b.textContent=ES?('Ver los '+v+' temas'):('Show all '+v+' topics');"
               "if(ok&&s&&v===0&&c._h.indexOf(s)>=0)hits.push(c);ok=ok&&v>0;if(ok){ng++;nt+=v;}"
               "c.hidden=!ok||(!exp&&!s&&!a&&shown>=6);if(ok&&!c.hidden)shown++;});"
               "alt.innerHTML='';alt.hidden=!hits.length;if(hits.length){alt.appendChild(document.createTextNode(ES?'Áreas cuyo nombre coincide: ':'Areas whose name matches: '));hits.forEach(function(c){var b=document.createElement('button');b.type='button';b.className='obtn';"
               "b.textContent=c.querySelector('h3').textContent;b.addEventListener('click',function(){q.value='';ar.value=c.dataset.id;exp=true;run();});alt.appendChild(b);});}"
               "more.hidden=exp||!!s||!!a||ng<=6;none.hidden=ng>0||hits.length>0;n.textContent=ES?(nt+(nt===1?' tema':' temas')+' en '+ng+(ng===1?' área':' áreas')):(nt+(nt===1?' topic':' topics')+' in '+ng+(ng===1?' area':' areas'));}"
               "sb.forEach(function(b){b.addEventListener('click',function(){scope=b.dataset.scope;sb.forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});opts();run();});});"
               "q.addEventListener('input',run);ar.addEventListener('change',function(){exp=true;run();});more.addEventListener('click',function(){exp=true;run();});"
               "document.getElementById('oc-reset').addEventListener('click',function(){scope='all';exp=false;cards.forEach(function(c){c._x=false;});q.value='';ar.value='';sb.forEach(function(x){x.setAttribute('aria-pressed',String(x.dataset.scope==='all'));});opts();run();});"
               "[].slice.call(document.querySelectorAll('.och [data-area]')).forEach(function(l){l.addEventListener('click',function(e){e.preventDefault();scope='all';q.value='';ar.value=l.dataset.area;exp=true;"
               "sb.forEach(function(x){x.setAttribute('aria-pressed',String(x.dataset.scope==='all'));});opts();run();document.getElementById('catalogo').scrollIntoView();ar.focus({preventScroll:true});});});"
               "run();})();</script>")

    # ----- optometría -----
    OPT = [("Refracción y compensación óptica", "Medir el error refractivo y relacionarlo con la función visual y las necesidades personales.", "Measuring refractive error and relating it to visual function and personal needs."),
           ("Gafas y lentes de contacto", "Adaptación, tolerancia, seguridad y seguimiento de la corrección.", "Fitting, tolerance, safety and follow-up of optical correction."),
           ("Visión binocular y acomodación", "Cómo enfocan y trabajan juntos los dos ojos, la fatiga visual y la visión en el aprendizaje.", "How the two eyes focus and work together, eye strain and vision for learning."),
           ("Baja visión y rehabilitación visual", "Apoyos funcionales para aprovechar la visión y favorecer la autonomía.", "Functional support to make the most of vision and gain independence.")]
    en_grp = {row[7]: row[8] for row in cat}
    opt_url = sec_url("optometria")
    opt_h = "".join(f'<article><h3>{E(L(gname, en_grp.get(gname, gname)))}</h3><p>{E(L(a, b))}</p><a class="obtn" href="{opt_url}#{slugify(L(gname, en_grp.get(gname, gname)))}">{L("Explorar esta área", "Explore this area")}</a></article>' for gname, a, b in OPT)
    who = [(L("Oftalmólogo", "Ophthalmologist"), L("Médico especialista: diagnostica y trata las enfermedades del ojo, con fármacos, láser y cirugía.", "A medical specialist who diagnoses and treats eye disease with medicines, laser and surgery.")),
           (L("Óptico-optometrista", "Optometrist"), L("Refracción, gafas, lentes de contacto, visión binocular y baja visión; detecta y deriva.", "Refraction, glasses, contact lenses, binocular vision and low vision; detects and refers.")),
           (L("Médico y enfermera de familia", "GP and practice nurse"), L("Ojo rojo, cribado de la retinopatía diabética, control de la diabetes y la tensión, y derivación.", "Red eye, diabetic eye screening, control of diabetes and blood pressure, and referral."))]
    who_h = "".join(f'<div><b>{E(a)}</b>{E(b)}</div>' for a, b in who)
    optom = (f'<section class="osec ooptic" id="optometria"><div class="wrap ooptic-layout"><div><p class="eyebrow">{L("Sección propia · Optometría", "A section of its own · Optometry")}</p>'
             f'<h2>{L("Ver mejor.<br>Funcionar mejor.", "See better.<br>Function better.")}</h2>'
             f'<p class="olead">{L(f"{n_opt} fichas con identidad propia: evaluación refractiva, compensación óptica, visión binocular, adaptación de lentes de contacto, control de la miopía y baja visión. La atención se coordina con oftalmología cuando hace falta.", f"{n_opt} articles with their own identity: refractive assessment, optical correction, binocular vision, contact lens fitting, myopia control and low vision. Care is coordinated with ophthalmology when needed.")}</p>'
             f'<p class="onote">{L("Las competencias y la regulación profesional varían según el país. Cada ficha distingue detección, derivación y tratamiento.", "Professional scope and regulation vary by country. Each article separates detection, referral and treatment.")}</p>'
             f'<p><a class="obtn primary" href="{opt_url}">{L("Ir a Optometría", "Go to Optometry")}</a> <a class="obtn" href="{href("ojo-y-vision/oftalmologia-optometria-y-atencion-primaria-quien-hace-que")}">{L("Quién hace qué", "Who does what")}</a></p></div>'
             f'<div><div class="ooptic-grid">{opt_h}</div><div class="owho">{who_h}</div></div></div></section>')

    # ----- pruebas -----
    PRU = [("OCT", "OCT", "Capas de la retina y del nervio óptico; los mapas de color no sustituyen la interpretación.", "Layers of the retina and optic nerve; colour maps do not replace interpretation.", "pruebas/tomografia-de-coherencia-optica"),
           ("Campimetría", "Visual field testing", "Sensibilidad del campo visual, fiabilidad y comparación a lo largo del tiempo.", "Visual field sensitivity, reliability and comparison over time.", "pruebas/campimetria"),
           ("Topografía corneal", "Corneal topography", "Forma de la córnea y calidad óptica, clave en queratocono y cirugía refractiva.", "Corneal shape and optical quality, key in keratoconus and refractive surgery.", "pruebas/topografia-y-tomografia-corneal"),
           ("Fondo de ojo", "Fundus examination", "Retina, mácula, vasos y papila, con la pupila dilatada cuando hace falta.", "Retina, macula, vessels and optic disc, with dilated pupils when needed.", "pruebas/fondo-de-ojo-y-dilatacion-de-la-pupila"),
           ("Biometría ocular", "Ocular biometry", "Medidas para calcular la lente intraocular y vigilar la miopía.", "Measurements to calculate the intraocular lens and monitor myopia.", "pruebas/biometria-ocular"),
           ("Visión del color", "Colour vision", "Color, contraste y función visual más allá de leer letras.", "Colour, contrast and visual function beyond reading letters.", "pruebas/test-de-vision-del-color")]
    pru_h = "".join(f'<a class="ocard" href="{href(ref)}"><h3>{E(L(a, b))}</h3><p>{E(L(c, d))}</p><span class="more">{L("Leer la ficha →", "Read the article →")}</span></a>' for a, b, c, d, ref in PRU)
    pruebas = (f'<section class="osec" id="pruebas"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Medir no es interpretar", "Measuring is not interpreting")}</p><h2>{L("Exploración, imagen y función.", "Examination, imaging and function.")}</h2></div>'
               f'<p>{L("Cada prueba responde a una pregunta y debe leerse con la exploración, la calidad de la medición y el contexto de la persona.", "Each test answers a question and must be read alongside the examination, the quality of the measurement and the person’s context.")}</p></div>'
               f'<div class="ocards2">{pru_h}</div>'
               f'<p class="onote">{L("Esta web no incluye optotipos calibrados, rejillas diagnósticas, pruebas de color ni graduación en línea: el tamaño y la calibración de una pantalla condicionan cualquier medición.", "This site has no calibrated eye charts, diagnostic grids, colour tests or online prescriptions: screen size and calibration affect any measurement.")} '
               f'<a href="{sec_url("pruebas")}">{L(f"Las {n_pru} pruebas →", f"All {n_pru} tests →")}</a></p></div></section>')

    # ----- tratamientos -----
    TX = [("Medicamentos", "Medicines", "Uso correcto, controles y precauciones. No iniciar ni cambiar colirios por cuenta propia.", "Correct use, monitoring and precautions. Do not start or change eye drops on your own.", "farmacos/colirios-como-ponerlos-bien"),
          ("Láser", "Laser", "Indicaciones distintas para retina, glaucoma, cápsula posterior y córnea.", "Different uses in the retina, glaucoma, the posterior capsule and the cornea.", "tratamientos/fotocoagulacion-con-laser-de-la-retina"),
          ("Cirugía", "Surgery", "Preparación, consentimiento, objetivos y seguimiento individualizados.", "Preparation, consent, goals and individual follow-up.", "tratamientos/cirugia-de-catarata"),
          ("Rehabilitación", "Rehabilitation", "Ayudas y adaptación para la actividad diaria y la participación.", "Aids and adaptation for daily activities and participation.", "optometria/rehabilitacion-visual-tras-ictus-y-en-dmae")]
    tx_h = "".join(f'<a href="{href(ref)}"><h3>{E(L(a, b))}</h3><p>{E(L(c, d))}</p></a>' for a, b, c, d, ref in TX)
    trat = (f'<section class="osec odark" id="tratamientos"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("De la indicación al seguimiento", "From indication to follow-up")}</p><h2>{L("Tratamientos que necesitan contexto.", "Treatments that need context.")}</h2></div>'
            f'<p>{L("Objetivos, alternativas, seguridad y expectativas. Ningún colirio, lente o procedimiento sirve para todas las personas, y aquí no hay pautas ni dosis individuales.", "Goals, alternatives, safety and expectations. No eye drop, lens or procedure suits everyone, and there are no individual regimens or doses here.")}</p></div>'
            f'<div class="osteps">{tx_h}</div><div class="oactions"><a class="obtn" href="{sec_url("farmacos")}">{L("Fármacos oculares", "Eye medicines")}</a><a class="obtn" href="{sec_url("tratamientos")}">{L("Láser y cirugía", "Laser and surgery")}</a><a class="obtn" href="{sec_url("novedades")}">{L("Novedades y avances", "News and advances")}</a></div></div></section>')

    # ----- aprender: Medpedia + muestra de 8 preguntas -----
    ex_ok = ("examenes" if es else "exams") in g["avail"](lang)
    free = f'<a class="obtn" href="{"examenes/" if es else "exams/"}">{L("Probar 5 preguntas gratis", "Try 5 free questions")}</a>' if ex_ok else ""
    mp_p = L("Prueba gratis 5 preguntas aquí. En Medpedia tienes los 5 exámenes completos de oftalmología y optometría, de 200 preguntas cada uno, con la explicación de cada respuesta, las fichas para repasar y el resultado en PDF. La suscripción anual de 45 € incluye todas las especialidades de la red de enciclopedias médicas.",
             "Try 5 free questions here. Medpedia has the 5 full ophthalmology and optometry exams, 200 questions each, with an explanation for every answer, the articles to revise and a PDF result. The €45 annual subscription covers every specialty in the medical encyclopedia network.")
    quiz_data = [[q[0] if es else q[1], q[2] if es else q[3], q[4], q[5] if es else q[6]] for q in QUIZ]
    aprender = (f'<section class="osec" id="aprender"><div class="wrap"><div class="ompband"><p class="eyebrow">{L("Aprende haciendo exámenes · Medpedia", "Learn by doing exams · Medpedia")}</p><h2>{L("Estudia oftalmología y optometría con 1.000 preguntas tipo test", "Study ophthalmology and optometry with 1,000 multiple-choice questions")}</h2>'
                f'<p>{E(mp_p)}</p><p class="ompbtns">{free.replace('class="obtn"', 'class="obtn mpfree"')}<a class="obtn mpgo" href="https://medpedia.net/cuenta/?banco=oftalmologia" target="_blank" rel="noopener">{L("Ver los exámenes completos en Medpedia ↗", "See the full exams on Medpedia ↗")}</a></p>'
                f'<p class="mini">{L("Sin promesas de acreditación oficial. Las preguntas no sustituyen el temario de MIR, EIR ni de otros exámenes.", "No claim of official accreditation. Questions do not replace the syllabus of MIR, EIR or other examinations.")}</p></div></div></section>')
    TQ = dict(q=L("Pregunta ", "Question "), next=L("Siguiente pregunta", "Next question"), res=L("Ver resultado", "See result"), ok=L("Correcto. ", "Correct. "), ko=L("Repasa el concepto. ", "Review this concept. "),
              done=L("Muestra completada", "Sample complete"), learn=L("Aprender de cada explicación.", "Learn from every explanation."), edu=L("Resultado educativo. No acredita competencia profesional.", "Educational result. It does not certify professional competence."), again=L("Repetir la muestra", "Try again"))
    quiz_js = ("<script>(function(){var Q=" + json.dumps(quiz_data, ensure_ascii=False) + ",T=" + json.dumps(TQ, ensure_ascii=False) + ",i=0,sc=0,done=false,$=function(x){return document.getElementById(x);};if(!$('oq'))return;"
               "function e(s){return String(s).replace(/[&<>\"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;'}[c];});}"
               "function show(){var q=Q[i],ans=false;$('oq-n').textContent=T.q+(i+1)+' / '+Q.length;$('oq-t').textContent=q[0];$('oq-f').textContent='';$('oq-next').disabled=true;$('oq-next').textContent=i===Q.length-1?T.res:T.next;"
               "$('oq-a').innerHTML=q[1].map(function(o,k){return '<button type=\"button\" class=\"oanswer\" data-k=\"'+k+'\">'+e(o)+'</button>';}).join('');"
               "[].slice.call($('oq-a').children).forEach(function(b){b.addEventListener('click',function(){if(ans)return;ans=true;var k=+b.dataset.k,ok=k===q[2];if(ok)sc++;"
               "[].slice.call($('oq-a').children).forEach(function(x){x.disabled=true;if(+x.dataset.k===q[2])x.classList.add('correct');else if(x===b)x.classList.add('wrong');});"
               "$('oq-f').textContent=(ok?T.ok:T.ko)+q[3];$('oq-next').disabled=false;});});}"
               "$('oq-next').addEventListener('click',function(){if(done){i=0;sc=0;done=false;show();return;}if(i===Q.length-1){done=true;$('oq-n').textContent=T.done;$('oq-t').textContent=T.learn;"
               "$('oq-a').innerHTML='<p style=\"font:36px Georgia,serif;margin:0\">'+sc+' / '+Q.length+'</p>';$('oq-f').textContent=T.edu;$('oq-next').textContent=T.again;}else{i++;show();}});show();})();</script>")

    # ----- biblioteca de referencia -----
    RES = [("American Academy of Ophthalmology", L("Información para pacientes y Preferred Practice Patterns.", "Patient information and Preferred Practice Patterns."), "https://www.aao.org/eye-health"),
           ("National Eye Institute", L("Información de salud visual y recursos educativos (NIH).", "Eye health information and educational resources (NIH)."), "https://www.nei.nih.gov/"),
           (L("Sociedad Española de Oftalmología", "Spanish Society of Ophthalmology"), L("Actividad profesional, protocolos y documentación de la especialidad.", "Professional activity, protocols and specialty documents."), "https://www.oftalmoseo.com/"),
           ("European Glaucoma Society", L("Terminology and Guidelines for Glaucoma.", "Terminology and Guidelines for Glaucoma."), "https://www.eugs.org/"),
           ("College of Optometrists", L("Guías para la práctica optométrica (marco británico).", "Guidance for optometric practice (UK framework)."), "https://www.college-optometrists.org/clinical-guidance"),
           ("World Council of Optometry", L("Profesión, formación y salud visual en el mundo.", "The profession, education and eye health worldwide."), "https://worldcouncilofoptometry.info/")]
    res_h = "".join(f'<a href="{u}" target="_blank" rel="noopener"><strong>{E(a)} ↗</strong><span>{E(b)}</span></a>' for a, b, u in RES)
    biblio = (f'<section class="osec" id="guias"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Biblioteca de referencia", "Reference library")}</p><h2>{L("Guías, consensos y evidencia.", "Guidelines, consensus and evidence.")}</h2></div>'
              f'<p>{L("Las fuentes en las que se apoyan las fichas. Consulta la versión, la población y las indicaciones de cada documento antes de aplicarlo.", "The sources behind the articles. Check the version, population and scope of each document before applying it.")}</p></div>'
              f'<div class="ores">{res_h}</div><p class="onote">{L("Los enlaces no implican aval ni revisión externa del proyecto.", "Links do not imply endorsement or external review of the project.")} '
              f'<a href="{sec_url("guias")}">{L("Guías y sociedades científicas →", "Guidelines and scientific societies →")}</a> · <a href="{g["PROJECT"][lang][2][0]}/">{L("Todas las fuentes →", "All sources →")}</a></p></div></section>')

    # ----- la visión en la vida diaria -----
    VIDA = [("Infancia y aprendizaje", "Childhood and learning", "Desarrollo visual y corrección adecuada, sin atribuir cualquier dificultad escolar a un problema visual.", "Visual development and the right correction, without blaming every school difficulty on vision.", "optometria/vision-y-aprendizaje-escolar"),
            ("Trabajo y pantallas", "Work and screens", "Organización de tareas, confort y evaluación cuando hay molestias persistentes.", "Task organisation, comfort and assessment when symptoms persist.", "optometria/fatiga-visual-digital"),
            ("Envejecimiento y autonomía", "Ageing and independence", "Conectar salud ocular, ayudas, movilidad y participación.", "Connecting eye health, aids, mobility and participation.", "ojo-y-vision/la-vista-en-las-personas-mayores"),
            ("Protección ocular", "Eye protection", "Prevención de lesiones y protección adaptada al trabajo o al deporte.", "Preventing injuries with protection suited to work or sport.", "ojo-y-vision/proteccion-ocular-en-el-trabajo-y-el-deporte"),
            ("Diabetes y salud general", "Diabetes and general health", "Coordinar el cribado de la retina con el control de la diabetes y la tensión.", "Coordinating retinal screening with control of diabetes and blood pressure.", "enfermedades/diabetes-y-ojos"),
            ("Lentillas y seguridad", "Contact lenses and safety", "Adaptación y seguimiento profesional; las molestias no deben normalizarse.", "Professional fitting and follow-up; discomfort should never be normalised.", "optometria/higiene-y-complicaciones-de-las-lentillas")]
    vida_h = "".join(f'<a class="ocard" href="{href(ref)}"><h3>{E(L(a, b))}</h3><p>{E(L(c, d))}</p></a>' for a, b, c, d, ref in VIDA)
    vida = (f'<section class="osec" id="cuidar"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("La visión en la vida diaria", "Vision in daily life")}</p><h2>{L("Cuidar sin promesas imposibles.", "Care without impossible promises.")}</h2></div>'
            f'<p>{L("Prevención, accesibilidad y hábitos con información comprensible. La frecuencia de las revisiones depende del riesgo, la edad y la situación clínica.", "Prevention, accessibility and habits explained clearly. How often you need checks depends on risk, age and clinical situation.")}</p></div>'
            f'<div class="ocards2">{vida_h}</div><p class="omore"><a href="{href("ojo-y-vision/revisiones-oculares-a-lo-largo-de-la-vida")}">{L("Revisiones oculares a lo largo de la vida →", "Eye checks throughout life →")}</a></p></div></section>')

    # ----- preparar la visita -----
    chk = "".join(f'<label><input type="checkbox"> <span>{E(L(a, b))}</span></label>' for a, b in CHECK)
    gl = "".join(f'<dt>{E(L(a, b))}</dt><dd>{E(L(c, d))}</dd>' for a, b, c, d in TERMS)
    visita = (f'<section class="osec" id="consulta"><div class="wrap ohalf"><div><p class="eyebrow">{L("Preparar la visita", "Preparing for the appointment")}</p><h2>{L("Lleva preguntas.<br>Vuelve con un plan.", "Bring questions.<br>Leave with a plan.")}</h2>'
              f'<p class="olead">{L("Una lista para ordenar la conversación, no para valorar síntomas ni decidir la urgencia. No se guarda ni se envía ningún dato.", "A list to organise the conversation, not to assess symptoms or decide urgency. Nothing is stored or sent.")}</p>'
              f'<p><a href="{href("preguntas-frecuentes/oftalmologo-optico-optometrista-o-medico-de-familia")}">{L("¿Oftalmólogo, óptico-optometrista o médico de familia? →", "Ophthalmologist, optometrist or GP? →")}</a></p>'
              f'<details><summary>{L("Glosario esencial", "Essential glossary")}</summary><dl class="ogloss">{gl}</dl></details></div>'
              f'<div class="ocard"><div class="ocheck" id="oc-check">{chk}</div><p class="oresult" role="status" aria-live="polite"><span id="oc-checkn">0</span> {L(f"de {len(CHECK)} aspectos preparados. No es una valoración de salud.", f"of {len(CHECK)} points prepared. This is not a health assessment.")}</p>'
              f'<button type="button" class="obtn" id="oc-checkx">{L("Borrar selección", "Clear selection")}</button></div></div></section>')
    visita_js = ("<script>(function(){var b=document.getElementById('oc-check');if(!b)return;var o=document.getElementById('oc-checkn');function c(){o.textContent=b.querySelectorAll('input:checked').length;}"
                 "b.addEventListener('change',c);document.getElementById('oc-checkx').addEventListener('click',function(){[].slice.call(b.querySelectorAll('input')).forEach(function(i){i.checked=false;});c();});})();</script>")

    # ----- novedades y blog -----
    def mini(ses, nums):
        out = []
        sec = ses if es else S_EN[ses]
        for it in allsec.get(sec, []):
            if int(it["num"]) in nums:
                out.append(f'<a class="ocard" href="{sec}/{it["slug"]}/"><span class="otag">{E(it.get("grupo", ""))}</span><h3>{E(it["title"])}</h3><p>{E(it["desc"])}</p></a>')
        return "".join(out)
    nov = mini("novedades", [1, 2, 6])
    nov = (f'<section class="osec"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Novedades", "Advances")}</p><h2>{L("Lo último en oftalmología.", "The latest in ophthalmology.")}</h2></div>'
           f'<p>{L("Estudios clave, aprobaciones y límites de cada avance, contados con cifras y fechas.", "Key trials, approvals and the limits of each advance, with figures and dates.")}</p></div><div class="ocards2">{nov}</div>'
           f'<p class="omore"><a href="{sec_url("novedades")}">{L("Todas las novedades →", "All advances →")}</a></p></div></section>') if nov else ""
    posts = blog_posts(lang, g)[:3]
    bl = "".join(f'<a class="ocard" href="blog/{p["slug"]}/"><span class="otag">{g["fdate"](p["date"], lang)}</span><h3>{E(p["title"])}</h3><p>{E(p["desc"])}</p></a>' for p in posts)
    bl = (f'<section class="osec" id="blog"><div class="wrap"><div class="ohead"><div><p class="eyebrow">Blog</p><h2>{L("Para leer con calma.", "Worth reading slowly.")}</h2></div>'
          f'<p>{L("Entradas sobre temas de actualidad en salud visual, con sus fuentes.", "Posts on topical eye health questions, with their sources.")}</p></div><div class="ocards2">{bl}</div>'
          f'<p class="omore"><a href="blog/">{L("Todas las entradas →", "All posts →")}</a></p></div></section>') if bl else ""

    # ----- historia y personas -----
    HIST = [("1851", "Hermann von Helmholtz", L("Inventa el oftalmoscopio: por primera vez se ve la retina de una persona viva.", "Invents the ophthalmoscope: for the first time the living retina can be seen."), "personajes/hermann-von-helmholtz"),
            ("1854", "Albrecht von Graefe", L("Funda el Archiv für Ophthalmologie y consolida la oftalmología clínica.", "Founds the Archiv für Ophthalmologie and establishes clinical ophthalmology."), "personajes/albrecht-von-graefe"),
            ("1862", "Herman Snellen", L("Publica sus optotipos: la agudeza visual se mide igual en todo el mundo.", "Publishes his test types: visual acuity is measured the same way everywhere."), "personajes/herman-snellen"),
            ("1911", "Allvar Gullstrand", L("Premio Nobel por la óptica del ojo y la formación de la imagen.", "Nobel Prize for the optics of the eye and how images form."), "personajes/allvar-gullstrand")]
    hist_h = "".join(f'<a href="{href(ref)}"><b>{y}</b><h3>{E(n)}</h3><p>{E(d)}</p></a>' for y, n, d, ref in HIST)
    historia = (f'<section class="osec" id="historia"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("Historia y personas", "History and people")}</p><h2>{L("De observar a comprender.", "From observing to understanding.")}</h2></div>'
                f'<p>{L("Óptica, fisiología, exploración y práctica clínica: de Alhacén y las primeras gafas a la facoemulsificación, el láser y los anti-VEGF.", "Optics, physiology, examination and clinical practice: from Alhazen and the first spectacles to phacoemulsification, lasers and anti-VEGF.")}</p></div>'
                f'<div class="otime">{hist_h}</div><p class="omore"><a href="{sec_url("historia")}">{L("Historia de la oftalmología →", "History of ophthalmology →")}</a> · <a href="{sec_url("personajes")}">{L("Las personas detrás de la oftalmología →", "The people behind ophthalmology →")}</a></p></div></section>')

    # ----- red de pedias -----
    NET = [("Medpedia", "https://medpedia.net/"), ("Atención Primaria", "https://atencionprimaria.org/"), ("Cardiolopedia", "https://cardiolopedia.com/"), ("Dermatolopedia", "https://dermatolopedia.org/"), ("Enfermeria.si", "https://enfermeria.si/"), ("Epidemiopedia", "https://epidemiopedia.com/"), ("Farmacos.ai", "https://farmacos.ai/"), ("Gastroenteropedia", "https://gastroenteropedia.com/"), ("Geneticapedia", "https://geneticapedia.com/"), ("Gynecolopedia", "https://gynecolopedia.com/"), ("Hormonapedia", "https://hormonapedia.com/"), ("Medicapedia", "https://medicapedia.org/"), ("Microbiolopedia", "https://microbiolopedia.com/"), ("Neurolopedia", "https://neurolopedia.com/"), ("Oncolopedia", "https://oncolopedia.com/"), ("Pediatripedia", "https://pediatripedia.com/"), ("Psycholopedia", "https://psycholopedia.com/"), ("Pulmonopedia", "https://pulmonopedia.com/"), ("Rheumatopedia", "https://rheumatopedia.com/"), ("Uronephropedia", "https://uronephropedia.com/")]
    net_h = "".join(f'<a href="{u}" target="_blank" rel="noopener">{a}</a>' for a, u in NET)
    red = (f'<section class="osec odark" id="red"><div class="wrap"><div class="ohead"><div><p class="eyebrow">{L("La red de pedias médicas", "The medical encyclopedia network")}</p><h2>{L("El ojo no está aislado.", "The eye is not isolated.")}</h2></div>'
           f'<p>{L("La diabetes, la tensión arterial, las enfermedades autoinmunes y neurológicas, las infecciones y los fármacos se ven en los ojos. La red conecta cada especialidad; Medpedia reúne la formación.", "Diabetes, blood pressure, autoimmune and neurological disease, infections and medicines all show in the eyes. The network connects each specialty; Medpedia brings the training together.")}</p></div>'
           f'<div class="onet">{net_h}</div></div></section>')

    # ----- proyecto y preguntas -----
    P0, P1, P2 = (g["PROJECT"][lang][k][0] for k in range(3))
    faqs = [(L("¿Incluye optometría de verdad?", "Does it really cover optometry?"), L(f"Sí. Tiene una sección propia con {n_opt} fichas sobre refracción, gafas y lentes de contacto, visión binocular, baja visión y la profesión, conectadas con las pruebas, las enfermedades y los tratamientos.", f"Yes. It has its own section with {n_opt} articles on refraction, glasses and contact lenses, binocular vision, low vision and the profession, linked to tests, conditions and treatments.")),
            (L("¿Puedo graduarme la vista con esta web?", "Can I get my prescription from this site?"), L("No. No incluye optotipos calibrados ni da graduaciones. La refracción necesita medidas, exploración y un profesional.", "No. It has no calibrated charts and gives no prescriptions. Refraction needs measurements, an examination and a professional.")),
            (L("¿Quién la escribe y quién la revisa?", "Who writes and reviews it?"), L("La escribe Alejandro Rosàs, médico de familia. Cada ficha cita sus fuentes, muestra su fecha de actualización e indica si la revisión clínica independiente por especialistas está pendiente.", "It is written by Alejandro Rosàs, a family physician. Every article cites its sources, shows its update date and says whether independent clinical review by specialists is still pending.")),
            (L("¿Ofrece diagnóstico por fotografías?", "Does it diagnose from photos?"), L("No. No permite subir imágenes ni recoge datos clínicos. Ante un problema ocular real, consulta a un profesional.", "No. You cannot upload images and no clinical data are collected. For a real eye problem, see a professional."))]
    faq_h = "".join(f'<details><summary>{E(a)}</summary><p>{E(b)}</p></details>' for a, b in faqs)
    proyecto = (f'<section class="osec" id="proyecto"><div class="wrap oedit"><div><p class="eyebrow">{L("Un proyecto de Alejandro Rosàs", "A project by Alejandro Rosàs")}</p><h2>{L("Claridad, fuentes y revisión identificable.", "Clarity, sources and identifiable review.")}</h2>'
                f'<p>{L("Una enciclopedia independiente de la red de pedias médicas, escrita por un médico de familia con más de 38 años en atención primaria, desde donde empiezan muchas consultas sobre los ojos: el ojo rojo, la vista que cambia, el cribado de la retinopatía diabética, la duda de a quién acudir.", "An independent encyclopedia in the network of medical pedias, written by a family physician with over 38 years in primary care, where many eye questions begin: the red eye, changing eyesight, diabetic eye screening, the question of who to see.")}</p>'
                f'<p>{L("Cada ficha documenta autoría, bibliografía y fecha de actualización, distingue cribado de diagnóstico y explica qué hace el oftalmólogo, el óptico-optometrista y el equipo de atención primaria. No sustituye la atención individual.", "Every article documents authorship, references and update date, separates screening from diagnosis and explains what the ophthalmologist, the optometrist and the primary care team each do. It does not replace individual care.")}</p>'
                f'<p><a href="{P0}/">{L("Quién está detrás →", "About →")}</a> · <a href="{P1}/">{L("Enfoque editorial →", "Editorial approach →")}</a> · <a href="{P2}/">{L("Fuentes →", "Sources →")}</a></p></div>'
                f'<div>{faq_h}<p class="omore"><a href="{sec_url("preguntas-frecuentes")}">{L("Más preguntas frecuentes →", "More frequently asked questions →")}</a></p></div></div></section>')

    body = ('<div class="och">' + hero + band + sintomas + mapa + mapa_js + optom + pruebas + trat + biblio + aprender + vida + visita + visita_js
            + nov + bl + historia + red + proyecto + '</div>')
    title = L("Oculopedia · Salud ocular. Ver bien, cuidar los ojos: oftalmología y optometría", "Oculopedia · Eye health. See well, care for your eyes: ophthalmology and optometry")
    desc = L("Salud ocular. Ver bien, cuidar los ojos. Enciclopedia de oftalmología y optometría en español y en inglés: síntomas, enfermedades oculares, urgencias, refracción, lentes de contacto, pruebas, tratamientos, fármacos y baja visión, con fuentes científicas actuales.",
             "Eye health. See well, care for your eyes. An encyclopedia of ophthalmology and optometry in English and Spanish: symptoms, eye conditions, emergencies, refraction, contact lenses, tests, treatments, medicines and low vision, with up-to-date scientific sources.")
    g["write"](path, g["page"](lang, path, title, desc, body, full_title=True))


# ---------- Congresos / Congresses ----------
MES = {"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
       "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}
TIPO = {"es": {"internacional": "Internacional", "europeo": "Europa", "americano": "América", "nacional": "Nacional", "asia-pacifico": "Asia-Pacífico", "especializado": "Especializado"},
        "en": {"internacional": "International", "europeo": "Europe", "americano": "Americas", "nacional": "National", "asia-pacifico": "Asia-Pacific", "especializado": "Specialist"}}


def _fechas(lang, a, b):
    import datetime as dt
    if not a:
        return "Fecha por anunciar" if lang == "es" else "Dates to be announced"
    A = dt.date.fromisoformat(a); B = dt.date.fromisoformat(b or a)
    m = MES[lang]
    if lang == "es":
        if A == B: return f"{A.day} de {m[A.month-1]} de {A.year}"
        if A.month == B.month and A.year == B.year: return f"{A.day}-{B.day} de {m[A.month-1]} de {A.year}"
        if A.year == B.year: return f"{A.day} de {m[A.month-1]} - {B.day} de {m[B.month-1]} de {A.year}"
        return f"{A.day} de {m[A.month-1]} de {A.year} - {B.day} de {m[B.month-1]} de {B.year}"
    if A == B: return f"{A.day} {m[A.month-1]} {A.year}"
    if A.month == B.month and A.year == B.year: return f"{A.day}-{B.day} {m[A.month-1]} {A.year}"
    if A.year == B.year: return f"{A.day} {m[A.month-1]} - {B.day} {m[B.month-1]} {A.year}"
    return f"{A.day} {m[A.month-1]} {A.year} - {B.day} {m[B.month-1]} {B.year}"


# Campos que Google pide en Event (Search Console, 17-12-2026): description, image, performer y offers.
MESES_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
MESES_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def _f(iso, es):
    y, m, d = int(iso[:4]), int(iso[5:7]), int(iso[8:10])
    return f"{d} de {MESES_ES[m-1]} de {y}" if es else f"{d} {MESES_EN[m-1]} {y}"


def completar_evento(it, lang, img, tema=""):
    """Añade a un Event los campos que pide Google sin inventar datos (no hay precio: solo el enlace de inscripción)."""
    es = lang == "es"
    url = it.get("url") or ""
    if not url:
        it.pop("url", None)
    org = dict(it.get("organizer") or {})
    if not org.get("url"):
        org.pop("url", None)
    if org.get("name"):
        it["organizer"] = org
    else:
        it.pop("organizer", None)
    loc = it.get("location") or {}
    lugar = loc.get("address") if isinstance(loc.get("address"), str) else loc.get("name", "")
    a, b = it.get("startDate", ""), it.get("endDate") or it.get("startDate", "")
    if a:
        if a == b:
            fe = f"el {_f(a, es)}" if es else f"on {_f(a, es)}"
        elif a[:7] == b[:7]:
            fe = f"del {int(a[8:10])} al {_f(b, es)}" if es else f"{int(a[8:10])}-{_f(b, es)}"
        elif a[:4] == b[:4]:
            fe = f"del {_f(a, es)[:-8]} al {_f(b, es)}" if es else f"{_f(a, es)[:-5]} - {_f(b, es)}"
        else:
            fe = f"del {_f(a, es)} al {_f(b, es)}" if es else f"{_f(a, es)} - {_f(b, es)}"
    else:
        fe = ""
    if not it.get("description"):
        if es:
            t = "Congreso" + (f" organizado por {org['name']}" if org.get("name") else "") + (f" en {lugar}" if lugar else "") + (f", {fe}" if fe else "") + "."
            if tema:
                t += f" Tema: {tema}."
            t += " Fechas, programa e inscripción en la web oficial."
        else:
            t = "Congress" + (f" organised by {org['name']}" if org.get("name") else "") + (f" in {lugar}" if lugar else "") + (f", {fe}" if fe else "") + "."
            if tema:
                t += f" Topic: {tema}."
            t += " Dates, programme and registration on the official website."
        it["description"] = t
    if img and not it.get("image"):
        it["image"] = [img]
    if org.get("name") and not it.get("performer"):
        it["performer"] = {"@type": "Organization", "name": org["name"]}
    if url and not it.get("offers"):
        it["offers"] = {"@type": "Offer", "url": url}
    return it


def congresos(lang, g, search):
    import datetime as dt
    f = os.path.join(g["SRC"], "eventos.json")
    if not os.path.exists(f):
        return
    esc = g["esc"]
    ev = json.load(open(f, encoding="utf-8"))
    hoy = g["TODAY"]
    ev = [e for e in ev if not e.get("fin") or e["fin"] >= hoy]
    ev.sort(key=lambda e: (e.get("inicio") or "9999", e["nombre"]))
    lp = "en/" if lang == "en" else ""
    path = lp + ("congresos/" if lang == "es" else "congresses/")
    es = lang == "es"
    title = "Congresos de oftalmología y optometría" if es else "Ophthalmology and optometry congresses"
    desc = ("Calendario de congresos y reuniones de oftalmología y optometría: retina, glaucoma, córnea y superficie ocular, cirugía refractiva y de catarata, oftalmología infantil, contactología y baja visión, en España, Europa y el resto del mundo."
            if es else "A calendar of ophthalmology and optometry congresses and meetings: retina, glaucoma, cornea and ocular surface, cataract and refractive surgery, paediatric ophthalmology, contact lenses and low vision, in Spain, Europe and worldwide.")
    tipos = []
    cards, ld, cur = [], [], None
    for i, e in enumerate(ev):
        t = e.get("tipo", "internacional")
        if t not in tipos: tipos.append(t)
        ym = (e.get("inicio") or "")[:7]
        if ym != cur:
            cur = ym
            if ym:
                y, mth = int(ym[:4]), int(ym[5:7])
                h = (f"{MES[lang][mth-1].capitalize()} {y}" if es else f"{MES[lang][mth-1]} {y}")
            else:
                h = "Fecha por anunciar" if es else "Dates to be announced"
            cards.append(f'<h2 class="ev-mes" data-ym="{ym}">{esc(h)}</h2>')
        lugar = ", ".join(x for x in [e.get("ciudad", ""), e.get("pais_" + lang, "")] if x)
        tema = e.get("tema_" + lang, "")
        mod = e.get("modalidad", "")
        modl = {"presencial": ("Presencial", "In person"), "híbrido": ("Híbrido", "Hybrid"), "hibrido": ("Híbrido", "Hybrid"), "online": ("En línea", "Online")}.get(mod, ("", ""))[0 if es else 1]
        aviso = "" if e.get("verificado", True) else (' <span class="ev-tag">' + ("pendiente de confirmar" if es else "to be confirmed") + "</span>")
        cards.append(f'''<article class="card ev" data-fin="{e.get('fin') or ''}" data-ym="{ym}" data-tipo="{t}">
<p class="ev-fecha">{esc(_fechas(lang, e.get('inicio'), e.get('fin')))}{aviso}</p>
<h3>{f'<a href="{esc(e["url"])}" rel="noopener" target="_blank">{esc(e["nombre"])}</a>' if e.get("url") else esc(e["nombre"])}</h3>
<p class="ev-meta">{esc(e.get('org', ''))}{' · ' if e.get('org') and lugar else ''}{esc(lugar)}{' · ' + modl if modl else ''} · <span class="ev-tipo">{esc(TIPO[lang].get(t, t))}</span></p>
{f'<p class="ev-tema">{esc(tema)}</p>' if tema else ''}</article>''')
        if e.get("inicio"):
            ld.append({"@type": "Event", "name": e["nombre"], "startDate": e["inicio"], "endDate": e.get("fin") or e["inicio"],
                       "eventAttendanceMode": "https://schema.org/" + ("MixedEventAttendanceMode" if mod.startswith("h") else "OnlineEventAttendanceMode" if mod == "online" else "OfflineEventAttendanceMode"),
                       "eventStatus": "https://schema.org/EventScheduled", "url": e.get("url") or "",
                       "location": {"@type": "Place", "name": lugar or e["nombre"], "address": lugar or ""},
                       "organizer": {"@type": "Organization", "name": e.get("org", ""), "url": e.get("url") or ""}})
            completar_evento(ld[-1], lang, "https://oculopedia.com/assets/og-oculopedia.jpg", e.get("tema_" + lang, ""))
    orden = ["internacional", "europeo", "americano", "asia-pacifico", "nacional", "especializado"]
    tipos.sort(key=lambda t: orden.index(t) if t in orden else 99)
    chips = '<button class="chip ev-f on" data-t="">' + ("Todos" if es else "All") + "</button>" + "".join(
        f'<button class="chip ev-f" data-t="{t}">{esc(TIPO[lang].get(t, t))}</button>' for t in tipos)
    upd = g["TODAY"]
    vacia = ("" if ev else '<p class="disclaim">' + ("Estamos preparando el calendario: los congresos se añadirán después de comprobar sus fechas y sedes en las webs oficiales. Mientras tanto, consulta la agenda de la Sociedad Española de Oftalmología y de las sociedades internacionales enlazadas en las fuentes." if es
             else "The calendar is being prepared: congresses will be added once their dates and venues have been checked on the official websites. In the meantime, see the meeting calendars of the Spanish Society of Ophthalmology and the international societies listed in our sources.") + "</p>")
    nota = (f"Fechas tomadas de las webs oficiales de cada congreso; las marcadas «pendiente de confirmar» proceden de otras fuentes. La lista se revisa cada semana (última revisión: {_fechas('es', upd, upd)}). Confirma siempre fechas, sede e inscripción en la web del congreso. Oculopedia no organiza ni patrocina estos eventos."
            if es else f"Dates taken from each congress's official website; those marked «to be confirmed» come from other sources. The list is reviewed every week (last review: {_fechas('en', upd, upd)}). Always confirm dates, venue and registration on the congress website. Oculopedia does not organise or sponsor these events.")
    body = f'''<header class="phead wrap"><span class="eyebrow">{"Agenda" if es else "Calendar"}</span><h1>{esc(title)}</h1><p class="lead">{esc(desc)}</p></header>
<style>.ev-filtros{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}}.ev-f{{font:inherit;font-size:14px;font-weight:600;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:var(--card,#fff);color:var(--ink);cursor:pointer}}.ev-f.on{{background:var(--accent);color:#fff;border-color:var(--accent)}}.ev-mes{{font-size:22px;margin:28px 0 12px}}.ev{{margin:0 0 12px;padding:18px 20px}}.ev h3{{margin:4px 0 6px;font-size:20px}}.ev-fecha{{margin:0;font-weight:700;color:var(--gold);font-size:14px;letter-spacing:.3px}}.ev-meta,.ev-tema{{margin:0;color:var(--muted,#55706b);font-size:15px}}.ev-tema{{margin-top:6px}}.ev-tag{{font-weight:600;color:#8a5a14;background:#f6ecd9;border-radius:8px;padding:1px 8px;font-size:12px;margin-left:6px}}</style>
<section class="wrap narrow section" style="padding-top:0">
{vacia}<div class="ev-filtros" role="group" aria-label="{"Filtrar por ámbito" if es else "Filter by scope"}"{" hidden" if not ev else ""}>{chips}</div>
<div id="ev-lista">{"".join(cards)}</div>
<p class="mini" id="ev-vacio" hidden{' data-vacia="1"' if not ev else ''}>{"No hay congresos próximos en este filtro." if es else "No upcoming congresses for this filter."}</p>
<p class="mini" style="margin-top:24px">{esc(nota)}</p>
</section>
<script>(function(){{var hoy=new Date().toISOString().slice(0,10),t='';function f(){{var vis={{}},n=0;document.querySelectorAll('.ev').forEach(function(a){{var ok=(!a.dataset.fin||a.dataset.fin>=hoy)&&(!t||a.dataset.tipo===t);a.hidden=!ok;if(ok){{vis[a.dataset.ym]=1;n++;}}}});document.querySelectorAll('.ev-mes').forEach(function(h){{h.hidden=!vis[h.dataset.ym];}});var v=document.getElementById('ev-vacio');v.hidden=n>0||!!v.dataset.vacia;}}document.querySelectorAll('.ev-f').forEach(function(b){{b.addEventListener('click',function(){{t=b.dataset.t;document.querySelectorAll('.ev-f').forEach(function(x){{x.classList.toggle('on',x===b);}});f();}});}});f();}})();</script>'''
    extra = {"mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": x} for i, x in enumerate(ld)]}}
    html_ = g["page"](lang, path, title, desc, body, ldtype="CollectionPage", extra_ld=extra)
    g["write"](path, html_)
    search.append({"t": title, "d": desc, "u": path[len(lp):], "k": "congresos eventos oftalmología optometría" if es else "congresses events ophthalmology optometry", "n": " ".join(e["nombre"] for e in ev)[:400]})


# ---------- Blog: src/blog/<lang>/AAAA-MM-DD-slug.md (nunca se borran entradas; la más reciente primero) ----------
def blog_posts(lang, g):
    d = g["blog_dir"](lang)
    out = []
    if not os.path.isdir(d):
        return out
    for fn in sorted(os.listdir(d), reverse=True):
        m = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)\.md$", fn)
        if not m:
            continue
        meta, body = g["read_md"](os.path.join(d, fn))
        meta.update(date=m.group(1), slug=m.group(2), body=body)
        if meta.get("date") <= g["TODAY"] or os.environ.get("BLOG_FUTURO") == "1":
            out.append(meta)
    return out


def blog(lang, g, search):
    posts = blog_posts(lang, g)
    if not posts:
        return
    es = lang == "es"
    lp = "" if es else "en/"
    t = g["T"][lang]
    cards = []
    for p in posts:
        path = f"{lp}blog/{p['slug']}/"
        r = g["prefix"](path)
        src_ = p["body"] if es else g["en_links"](p["body"], "blog")
        body = g["md"](src_, lang)
        fig = ""
        if p.get("img") and g["has_img"](p["img"]):
            fig = g["figure"](p["img"], p.get("img_alt", p["title"]), p.get("img_pie", ""), lang, "fig hero")
        disc = f'<p class="disclaim">{t["disclaimer"]}</p>' if p.get("health") == "si" else ""
        fd = g["fdate"](p["date"], lang)
        head = (f'<header class="phead wrap"><nav class="crumbs" aria-label="breadcrumb"><a href="{r}{lp}">{"Inicio" if es else "Home"}</a> › <a href="../">Blog</a></nav>'
                f'<span class="eyebrow">Blog · <time datetime="{p["date"]}">{fd}</time></span><h1>{esc(p["title"])}</h1><p class="lead">{esc(p["desc"])}</p>'
                f'<p class="byline"><a href="{r}{lp}{g["PROJECT"][lang][0][0]}/">{esc(t["by"])}</a></p></header>')
        html_ = head + f'<div class="wrap article"><article class="prose">{disc}{fig}{body}</article></div>'
        html_ = html_.replace("@@R@@", r)
        g["write"](path + "index.html", g["page"](lang, path, p["title"], p["desc"], html_, ldtype="BlogPosting", og_type="article",
                   extra_ld={"datePublished": p["date"], "headline": p["title"], "author": {"@type": "Person", "name": "Alejandro Rosàs"}},
                   og_img=p.get("img") if p.get("img") and g["has_img"](p["img"]) else None))
        search.append({"t": p["title"], "d": p["desc"], "u": path[len(lp):], "k": "Blog", "n": g["strip_tags"](html_)[:1200]})
        img = f'<span class="cimg"><img src="../{"../" if not es else ""}assets/img/{p["img"]}.jpg" alt="" width="640" height="360" loading="lazy" decoding="async"></span>' if p.get("img") and g["has_img"](p["img"]) else ""
        cards.append(f'<a class="card post" href="./{p["slug"]}/">{img}<span class="tag"><time datetime="{p["date"]}">{fd}</time></span><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{"Leer →" if es else "Read →"}</span></a>')
    path = f"{lp}blog/"
    title = "Blog de Oculopedia" if es else "Oculopedia blog"
    desc = ("Entradas sobre salud visual: estudios recientes explicados, miopía, pantallas, urgencias oculares, mitos frecuentes e historia de la oftalmología. Las entradas anteriores se conservan siempre."
            if es else "Posts on eye health: recent studies explained, myopia, screens, eye emergencies, common myths and the history of ophthalmology. Older posts always stay.")
    body = (f'<header class="phead wrap"><span class="eyebrow">Blog</span><h1>{title}</h1><p class="lead">{desc}</p><p><a href="./feed.xml">RSS</a></p></header>'
            f'<section class="wrap section" style="padding-top:0"><div class="grid">{"".join(cards)}</div></section>')
    g["write"](path + "index.html", g["page"](lang, path, title, desc, body, alt=("en/blog/" if es else "blog/")))
    site = g["SITE"]
    items = "".join(f'<item><title>{esc(p["title"])}</title><link>{site}{lp}blog/{p["slug"]}/</link><guid>{site}{lp}blog/{p["slug"]}/</guid><pubDate>{p["date"]}</pubDate><description>{esc(p["desc"])}</description></item>' for p in posts[:30])
    rss = f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{title}</title><link>{site}{lp}blog/</link><description>{esc(desc)}</description><language>{lang}</language>{items}</channel></rss>'
    os.makedirs(os.path.join(g["OUT"], path), exist_ok=True)
    open(os.path.join(g["OUT"], path, "feed.xml"), "w", encoding="utf-8").write(rss)


