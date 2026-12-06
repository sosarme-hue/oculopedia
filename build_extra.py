"""Pediatripedia · páginas especiales: portada, páginas del proyecto, congresos y 404."""
import html, json, os, re, unicodedata

esc = html.escape
ROOT = os.path.dirname(os.path.abspath(__file__))


def slugify(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def catalogo():
    rows = []
    for line in open(os.path.join(ROOT, "CATALOGO.txt"), encoding="utf-8"):
        if "|" in line and not line.startswith("#"):
            rows.append(line.rstrip("\n").split("|"))
    return rows


def build(lang, g, allsec, search):
    for slug, _ in g["PROJECT"][lang]:
        if os.path.exists(os.path.join(g["SRC"], lang, "pages", slug + ".md")):
            g["simple_page"](lang, slug, search)
    congresos(lang, g, search)
    blog(lang, g, search)
    es_ = lang == "es"
    sp = "buscar/index.html" if es_ else "en/search/index.html"
    body = ('<header class="phead wrap"><span class="eyebrow">' + ("Buscador" if es_ else "Search") + '</span><h1>' + ("Buscar en Pediatripedia" if es_ else "Search Pediatripedia") + '</h1>'
            '<p class="lead">' + ("Escribe una enfermedad, una prueba, un tratamiento o una sigla (VRS, TDAH, OMA, RCP, ITU…). Busca en títulos, apartados y texto de todas las fichas, y tolera faltas de ortografía." if es_ else "Type a condition, a test, a treatment or an acronym (RSV, ADHD, UTI, CPR…). It searches titles, headings and text of every article and tolerates typos.") + '</p></header>'
            '<section class="wrap section srch-page"><div id="srch-page"><noscript>' + ("El buscador necesita JavaScript." if es_ else "The search needs JavaScript.") + '</noscript></div></section>')
    g["write"](sp, g["page"](lang, sp, "Buscar" if es_ else "Search", "Buscador de Pediatripedia" if es_ else "Search Pediatripedia", body, alt=("en/search/index.html" if es_ else "buscar/index.html")))
    home(lang, g, allsec)
    if lang == "es":
        t = g["T"]["es"]
        out = ('<header class="phead wrap"><span class="eyebrow">404</span><h1>Página no encontrada</h1>'
               '<p class="lead">La dirección no existe o ha cambiado. Puedes volver a la portada o buscar en todos los temas.</p>'
               '<p><a class="btn primary" href="/">Volver a la portada</a></p></header>')
        h = g["page"]("es", "404.html", "Página no encontrada", "La página que buscas no existe.", out)
        h = h.replace('href="./', 'href="/').replace('src="./', 'src="/')
        g["write"]("404.html", h)


def _urls(lang, g, ses, sles_by_num):
    """Devuelve {num: url relativa desde la portada de ese idioma} para las fichas que existen."""
    es_items = {i["num"]: i["slug"] for i in g["ALLSEC_ES"].get(ses, [])}
    sen = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))[ses]
    out = {}
    for num, slug in es_items.items():
        if lang == "es":
            out[num] = f"{ses}/{slug}/"
        else:
            en = g["PAIR"].get(f"{ses}/{slug}/")
            out[num] = en if en else f"../{ses}/{slug}/"
    return out


HOME = {
    "es": dict(
        title="Pediatripedia · Pediatría y salud infantil",
        desc="Pediatría del recién nacido a la adolescencia, con enfoque de atención primaria: lactancia y alimentación, crecimiento y desarrollo, vacunas, enfermedades frecuentes, urgencias, pruebas, tratamientos y guías, con fuentes científicas actuales. Español e inglés.",
        top="Del primer día a la adolescencia", topr="Medpedia · Pediatría y salud infantil",
        eyebrow="Pediatripedia · Del recién nacido a la adolescencia",
        h1='Pediatría y salud infantil<span class="h1s">Toda la infancia. Una mirada completa.</span>',
        lead="Pediatría desde el recién nacido hasta la adolescencia: desarrollo, prevención, vacunas, enfermedades y cuidados, con la mirada de la atención primaria. Dos puertas de entrada a un mismo compromiso con el conocimiento riguroso.",
        pro_b="Para profesionales", fam_b="Para familias y cuidadores",
        ph="Buscar bronquiolitis, lactancia, vacunas, adolescencia…", go="Buscar",
        j_e="Acompañar cada etapa", j_h="Crecer cambia<br>las preguntas.",
        j_n="Los rangos sirven para navegar; no son límites universales del desarrollo ni de la atención pediátrica.",
        st=[("@N@", "temas disponibles en español y en inglés"), ("@A@", "entradas del catálogo por edades (varias comparten ficha)"), ("20 + 20", "pruebas y tratamientos"), ("5 × 200", "preguntas de examen")],
        al_h="Si crees que un niño está gravemente enfermo, busca atención inmediata: urgencias o 112.",
        al_p='Esta web no realiza triaje ni sustituye la valoración de tu pediatra o tu enfermera de pediatría. Consulta los <a href="@U@">signos de alarma en el niño enfermo</a> y, en caso de intoxicación, llama al Servicio de Información Toxicológica: 91 562 04 20.',
        et_e="Navegar por edades", et_h="Cada etapa tiene<br>su propio contexto.", et_p="Elige una etapa para ver las áreas relacionadas en el catálogo. Algunos temas abarcan varias edades y cada ficha explica las diferencias.",
        ca_e="Enciclopedia pediátrica", ca_h="Una especialidad.<br>Muchas conexiones.", ca_p="Índice de enfermedades, cuidados, pruebas y tratamientos. Cada tema enlaza con su ficha completa, escrita con fuentes actuales y fecha de revisión.",
        f_all="Todo", f_cond="Áreas pediátricas", f_test="Pruebas", f_tx="Tratamientos", f_age="Etapa: ", f_allages="Todas las edades", f_clear="Limpiar filtros", f_more="Ver más áreas", f_ph="Filtrar temas…",
        f_n=["tema","temas","área","áreas"], quick="Accesos rápidos:", f_tr="Para todas las edades", f_none="No hay coincidencias. Cambia la búsqueda o limpia los filtros.",
        k_cond="Área pediátrica", k_test="Pruebas", k_tx="Tratamientos",
        ca_note="Cada tema tiene asignadas sus etapas: al elegir una edad se muestran primero los temas propios de esa etapa y, aparte, los transversales. Es una ayuda para navegar, no una indicación diagnóstica. El enlace de la página conserva los filtros para compartirlos. El filtro funciona en ambos idiomas y sin tildes. Todas las secciones: ",
        fa_e="Para familias y cuidadores", fa_h="Comprender.<br>Preguntar. Acompañar.", fa_p="Una entrada comprensible al portal, con orientación para usar la información y preparar una conversación útil con el equipo de pediatría de tu centro de salud.",
        fa_g="Dudas frecuentes", fa_pc="Preparar la consulta", fa_pcp="Marca los puntos que tienes preparados. No se guardan ni se envían datos personales.",
        checks=["Desde cuándo pasa y cómo ha cambiado", "Fiebre: cifras, horas y cómo responde al antitérmico", "Cuánto come, bebe, moja pañales u orina y cómo duerme", "Medicamentos que toma (con la dosis), alergias y vacunas", "Informes, cartilla de salud y pruebas anteriores", "Tus preguntas y lo que más te preocupa"],
        pc_n="de 6 puntos preparados",
        fa_res=[("AEP · En Familia", "Información pediátrica para familias de la Asociación Española de Pediatría.", "https://enfamilia.aeped.es/"), ("AAP · HealthyChildren", "Recursos para familias de la American Academy of Pediatrics.", "https://www.healthychildren.org/")],
        pr_e="Para profesionales y estudiantes", pr_h="De la pregunta clínica<br>al conocimiento.", pr_p="Contenido con evidencia, contexto por edad y revisión editorial, pensado para la pediatría de atención primaria, la enfermería pediátrica y los residentes. Sin pautas ni dosificaciones automáticas.",
        pr_c=[("Guías y práctica clínica", "AEP, AEPap, PrevInfad, CAV-AEP, AAP, RCPCH, NICE, OMS y ESPGHAN: qué publica cada una y cómo aplicarlo en la consulta.", "guias", "Abrir guías"),
              ("Pruebas y procedimientos", "Exploración, laboratorio, imagen, genética y procedimientos, con sus limitaciones.", "pruebas", "Explorar pruebas"),
              ("Tratamientos y fármacos", "Medicamentos, soporte, rehabilitación y cirugía, y cómo se dosifican en la infancia (sin dosis concretas).", "farmacos", "Ver fármacos")],
        pr_note="Modelo de ficha: definición, epidemiología, presentación por edad, diagnóstico diferencial, qué se hace en el centro de salud y cuándo derivar, papel de enfermería, tratamiento, vacunas, información a la familia, fuentes, autoría y fecha de revisión.",
        vac_e="Vacunas", vac_h="Calendario 2026 y prevención", vac_p="El calendario común del Ministerio de Sanidad, las recomendaciones del Comité Asesor de Vacunas de la AEP, la inmunización frente al VRS y las respuestas a las dudas de las familias.",
        nov_e="Novedades", nov_h="Lo último en pediatría", nov_a="Todas las novedades →",
        blog_e="Blog", blog_h="Cada semana, una entrada nueva", blog_a="Todas las entradas →",
        ne_e="La red de conocimiento", ne_h="Pediatría conectada<br>con Medpedia.", ne_p="Enlaces a otras especialidades de la red. La información pediátrica necesita contenido propio: no basta con trasladar recomendaciones de adultos.",
        ne_note="Áreas transversales: enfermería pediátrica, fisioterapia, logopedia, nutrición, psicología, trabajo social y coordinación entre atención primaria y hospital.",
        so_e="Biblioteca científica y recursos", so_h="Consultar la fuente.<br>Comprobar el contexto.", so_p="Recursos externos seleccionados. Los calendarios de vacunación y las recomendaciones cambian según el país y la fecha; consulta siempre la autoridad sanitaria correspondiente.",
        so=[("AEP", "Asociación Española de Pediatría.", "https://www.aeped.es/"), ("AEPap · PrevInfad", "Pediatría de atención primaria y actividades preventivas.", "https://previnfad.aepap.org/"),
            ("CAV-AEP", "Comité Asesor de Vacunas de la AEP: calendario y fichas.", "https://vacunasaep.org/"), ("Ministerio de Sanidad · Vacunación", "Calendario común de vacunación a lo largo de toda la vida.", "https://www.sanidad.gob.es/areas/promocionPrevencion/vacunaciones/calendario/home.htm"),
            ("AAP", "American Academy of Pediatrics.", "https://www.aap.org/"), ("NICE · Fever in under 5s", "Guía sobre la fiebre en menores de cinco años.", "https://www.nice.org.uk/guidance/ng143"),
            ("OMS / WHO · Growth standards", "Patrones de crecimiento infantil de la OMS.", "https://www.who.int/tools/child-growth-standards"), ("UNICEF", "Datos y salud de la infancia en el mundo.", "https://data.unicef.org/"),
            ("ESPGHAN", "Sociedad Europea de Gastroenterología, Hepatología y Nutrición Pediátrica.", "https://www.espghan.org/")],
        author_e="Quién escribe", author_h="Escrita por un médico de familia",
        author_p="Alejandro Rosàs es médico de familia, con más de 38 años en atención primaria. Cada ficha cita sus fuentes (AEP, AEPap, CAV-AEP, AAP, NICE, OMS, revistas científicas) y lleva su fecha de actualización.",
        author_a="Quién está detrás →", ed_a="Enfoque editorial →"),
    "en": dict(
        title="Pediatripedia · Paediatrics and child health",
        desc="Paediatrics from the newborn to adolescence, with a primary care focus: breastfeeding and nutrition, growth and development, vaccines, common conditions, emergencies, tests, treatments and guidelines, with up-to-date scientific sources. Spanish and English.",
        top="From the first day to adolescence", topr="Medpedia · Paediatrics & Child Health",
        eyebrow="Pediatripedia · From newborn to adolescence",
        h1='Paediatrics and child health<span class="h1s">Every childhood. A complete perspective.</span>',
        lead="Paediatrics from newborn life to adolescence: development, prevention, vaccines, conditions and care, seen through primary care. Two ways into a shared commitment to reliable medical knowledge.",
        pro_b="For professionals", fam_b="For families and caregivers",
        ph="Search bronchiolitis, breastfeeding, vaccines, adolescence…", go="Search",
        j_e="Supporting every stage", j_h="Growing changes<br>the questions.",
        j_n="Age ranges support navigation; they are not universal limits for development or paediatric care.",
        st=[("@N@", "topics available in both Spanish and English"), ("@A@", "age-based directory entries (some share an article)"), ("20 + 20", "tests and treatments"), ("5 × 200", "exam questions")],
        al_h="If you think a child is seriously unwell, seek immediate help: A&E or call 112 in Europe, or your local emergency number.",
        al_p='This site does not provide triage or replace assessment by your paediatrician, GP or nurse. Read the <a href="@U@">red flags in the unwell child</a>.',
        et_e="Browse by age", et_h="Every stage has<br>its own context.", et_p="Choose a stage to see related areas in the directory. Some topics span several ages, and each article explains the differences.",
        ca_e="Paediatric encyclopaedia", ca_h="One specialty.<br>Many connections.", ca_p="A directory of conditions, care, tests and treatments. Each topic links to its full article, written with up-to-date sources and a review date.",
        f_all="All", f_cond="Paediatric areas", f_test="Tests", f_tx="Treatments", f_age="Age group: ", f_allages="All ages", f_clear="Clear filters", f_more="Show more areas", f_ph="Filter topics…",
        f_n=["topic","topics","area","areas"], quick="Quick links:", f_tr="For all ages", f_none="No matches. Change your search or clear the filters.",
        k_cond="Paediatric area", k_test="Tests", k_tx="Treatments",
        ca_note="Each topic has its own age groups: choosing an age shows that stage's topics first and cross-cutting topics separately. It is a navigation aid, not a diagnostic indication. The page link keeps the filters so you can share them. The filter works in both languages and without accents. All sections: ",
        fa_e="For families and caregivers", fa_h="Understand.<br>Ask. Support.", fa_p="An accessible entry to the portal, with guidance on using information and preparing a useful conversation with your child's health team.",
        fa_g="Common questions", fa_pc="Prepare for an appointment", fa_pcp="Tick the items you have prepared. No personal information is stored or sent.",
        checks=["When it started and how it has changed", "Fever: readings, timing and response to fever medicine", "How much they eat, drink, wet nappies or pass urine, and how they sleep", "Medicines they take (with doses), allergies and vaccines", "Reports, the child health record and previous tests", "Your questions and what worries you most"],
        pc_n="of 6 items prepared",
        fa_res=[("NHS · Children's health", "NHS information for parents and carers.", "https://www.nhs.uk/conditions/baby/"), ("AAP · HealthyChildren", "Resources for families from the American Academy of Pediatrics.", "https://www.healthychildren.org/")],
        pr_e="For professionals and students", pr_h="From a clinical question<br>to knowledge.", pr_p="Content grounded in evidence, age-specific context and editorial review, designed for primary care paediatrics, paediatric nursing and trainees. No automated prescriptions or dosing.",
        pr_c=[("Guidance and clinical practice", "AEP, AEPap, PrevInfad, the AEP Vaccine Committee, AAP, RCPCH, NICE, WHO and ESPGHAN: what each publishes and how to use it in practice.", "guidelines", "Open guidelines"),
              ("Tests and procedures", "Examination, laboratory medicine, imaging, genetics and procedures, with their limitations.", "tests", "Explore tests"),
              ("Treatments and medicines", "Medicines, supportive care, rehabilitation and surgery, and how doses are worked out for children (without specific doses).", "drugs", "See medicines")],
        pr_note="Article model: definition, epidemiology, age-specific presentation, differential diagnosis, what is done in primary care and when to refer, the nursing role, treatment, vaccines, family information, sources, authorship and review date.",
        vac_e="Vaccines", vac_h="The 2026 schedule and prevention", vac_p="Spain's common schedule, the AEP Vaccine Advisory Committee recommendations, RSV immunisation and answers to parents' questions.",
        nov_e="Advances", nov_h="The latest in paediatrics", nov_a="All advances →",
        blog_e="Blog", blog_h="A new post every week", blog_a="All posts →",
        ne_e="A knowledge network", ne_h="Paediatrics connected<br>with Medpedia.", ne_p="Links to other specialties in the network. Paediatric care needs dedicated content: adult recommendations cannot simply be transferred to children.",
        ne_note="Cross-cutting areas: paediatric nursing, physiotherapy, speech therapy, nutrition, psychology, social work and coordination between primary and hospital care.",
        so_e="Scientific library and resources", so_h="Check the source.<br>Check the context.", so_p="Selected external resources. Vaccination schedules and recommendations vary by country and date; always check the relevant health authority.",
        so=[("AEP", "Spanish Paediatric Association.", "https://www.aeped.es/"), ("RCPCH", "Royal College of Paediatrics and Child Health.", "https://www.rcpch.ac.uk/"),
            ("UKHSA · Immunisation", "The UK routine immunisation schedule.", "https://www.gov.uk/government/publications/the-complete-routine-immunisation-schedule"), ("CAV-AEP", "The AEP Vaccine Advisory Committee (Spanish).", "https://vacunasaep.org/"),
            ("AAP", "American Academy of Pediatrics.", "https://www.aap.org/"), ("NICE · Fever in under 5s", "Guideline on fever in children under five.", "https://www.nice.org.uk/guidance/ng143"),
            ("WHO · Growth standards", "WHO child growth standards.", "https://www.who.int/tools/child-growth-standards"), ("UNICEF", "Data on children's health worldwide.", "https://data.unicef.org/"),
            ("ESPGHAN", "European Society for Paediatric Gastroenterology, Hepatology and Nutrition.", "https://www.espghan.org/")],
        author_e="Who writes it", author_h="Written by a family physician",
        author_p="Alejandro Rosàs is a family physician with over 38 years in primary care. Every article cites its sources (AEP, AEPap, AAP, NICE, WHO, scientific journals) and shows its review date.",
        author_a="About →", ed_a="Editorial approach →"),
}
AGES = [("newborn", "Recién nacido", "Newborn", "0–28 días", "0–28 days", "Adaptación, cribados y cuidados iniciales.", "Adaptation, screening and early care."),
        ("infant", "Lactante", "Infant", "1–23 meses", "1–23 months", "Alimentación, desarrollo y prevención.", "Feeding, development and prevention."),
        ("preschool", "Preescolar", "Preschool", "2–5 años", "2–5 years", "Lenguaje, juego y crecimiento.", "Language, play and growth."),
        ("school", "Escolar", "School age", "6–11 años", "6–11 years", "Aprendizaje, actividad y bienestar.", "Learning, activity and wellbeing."),
        ("teen", "Adolescencia", "Adolescence", "12–18 años", "12–18 years", "Autonomía, salud emocional y transición.", "Autonomy, emotional health and transition.")]
FACES = ["person-virginia-apgar", "person-edward-jenner", "person-helen-taussig", "person-jonas-salk-y-albert-sabin", "person-janusz-korczak", "person-cicely-williams"]
HP_BIG = ["histor-la-rehidratacion-oral-el-gr", "histor-las-incubadoras-y-el-nacimi", "histor-la-poliomielitis-y-sus-vacu"]
NETWORK_HOME = [("Medpedia", "https://medpedia.net/"), ("Gynecolopedia", "https://gynecolopedia.com/"), ("Enfermeria.si", "https://enfermeria.si/"), ("Cardiolopedia", "https://cardiolopedia.com/"),
                ("Neurolopedia", "https://neurolopedia.com/"), ("Pulmonopedia", "https://pulmonopedia.com/"), ("Gastroenteropedia", "https://gastroenteropedia.com/"), ("Microbiolopedia", "https://microbiolopedia.com/"),
                ("Epidemiopedia", "https://epidemiopedia.com/"), ("Hormonapedia", "https://hormonapedia.com/"), ("Geneticapedia", "https://geneticapedia.com/"), ("Psycholopedia", "https://psycholopedia.com/"),
                ("Farmacos.ai", "https://farmacos.ai/")]


def home(lang, g, allsec):
    esc_ = g["esc"]; h = HOME[lang]; es = lang == "es"
    lp = "en/" if lang == "en" else ""
    path = lp
    r = g["prefix"](path) if path else "./"
    S_EN = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))
    S_TITLE = {s[0]: s[2] for s in g["SECTIONS"][lang]}
    S_MENU = {s[0]: s[1] for s in g["SECTIONS"][lang]}

    def sec_of(ses):
        return ses if es else S_EN[ses]

    def url_of(ref):
        ses, sl = ref.split("/")
        if es:
            return f"{ses}/{sl}/" if any(i["slug"] == sl for i in allsec.get(ses, [])) else None
        return g["PAIR"].get(f"{ses}/{sl}/")

    D = json.load(open(os.path.join(ROOT, "tools", "alex-ped", "data.json"), encoding="utf-8"))
    nall = sum(len(v) for v in allsec.values())
    ntop = sum(len(x["topics"]) for x in D)
    alarm = url_of("urgencias/signos-de-alarma-en-el-nino-enfermo") or sec_of("urgencias") + "/"
    # datos del catálogo para el filtro (solo los temas con ficha publicada llevan enlace)
    data = []
    for grp in D:
        data.append({"t": grp["es"] if es else grp["en"], "d": grp["desc"] if es else grp["descen"], "k": grp["kind"], "a": grp["ages"],
                     "x": [[t[0] if es else t[1], url_of(t[2]) or "", " ".join(t[3] if len(t) > 3 else grp["ages"])] for t in grp["topics"]]})
    stats = "".join(f'<div><b>{esc_(a.replace("@N@", f"{nall:,}".replace(",", ".") if es else f"{nall:,}").replace("@A@", str(ntop)))}</b><span>{esc_(b)}</span></div>' for a, b in h["st"])
    QK = [("Fiebre", "Fever", "enfermedades/fiebre-en-el-nino"), ("Alimentación", "Feeding", "nino-sano/alimentacion-complementaria"),
          ("Vacunas", "Vaccines", "nino-sano/calendario-de-vacunacion-infantil"), ("Desarrollo", "Development", "nino-sano/desarrollo-psicomotor"),
          ("Tos", "Cough", None), ("Dificultad respiratoria", "Breathing difficulty", "urgencias/dificultad-respiratoria")]
    quick = "".join(f'<a href="{(url_of(ref) if ref else None) or ("buscar/?q=tos" if es else "search/?q=cough")}">{esc_(a if es else b)}</a>' for a, b, ref in QK)
    agepath = "".join(f'<a href="#catalogo" data-age="{a[0]}"><b>{esc_(a[1] if es else a[2])}</b><span>{esc_(a[3] if es else a[4])}</span></a>' for a in AGES)
    hero = (f'<div class="gh-top"><div class="wrap"><span>{esc_(h["top"])}</span><span>{esc_(h["topr"])}</span></div></div>'
            f'<div class="wrap"><section class="hero-layout"><div><span class="eyebrow">{esc_(h["eyebrow"])}</span><h1>{h["h1"]}</h1><p class="hero-lead">{esc_(h["lead"])}</p>'
            f'<div class="audiences"><a class="pbtn" href="#profesionales">{esc_(h["pro_b"])}</a><a class="pbtn sec" href="#familias">{esc_(h["fam_b"])}</a></div>'
            f'<form class="search" id="hero-search" role="search"><input id="hero-q" type="search" placeholder="{esc_(h["ph"])}" aria-label="{esc_(h["go"])}" autocomplete="off"><button type="submit">{esc_(h["go"])}</button></form><p class="quick"><span>{esc_(h["quick"])}</span>{quick}</p></div>'
            f'<aside class="journey"><div class="orb" aria-hidden="true"></div><span class="smallcaps">{esc_(h["j_e"])}</span><h3>{h["j_h"]}</h3><div class="agepath">{agepath}</div>'
            f'<p class="mini" style="margin:18px 0 0">{esc_(h["j_n"])}</p></aside></section>'
            f'<div class="stats">{stats}</div>'
            f'<div class="palert"><strong>{esc_(h["al_h"])}</strong><p>{h["al_p"].replace("@U@", alarm)}</p></div></div>')
    stages = "".join(f'<a class="stagecard" href="#catalogo" data-age="{a[0]}"><span class="smallcaps">{esc_(a[3] if es else a[4])}</span><h3>{esc_(a[1] if es else a[2])}</h3><p>{esc_(a[5] if es else a[6])}</p></a>' for a in AGES)
    etapas = (f'<section class="psec" id="etapas"><div class="wrap"><div class="atitle"><div><span class="alabel">{esc_(h["et_e"])}</span><h2>{h["et_h"]}</h2></div><p>{esc_(h["et_p"])}</p></div>'
              f'<div class="stagecards">{stages}</div></div></section>')
    # catálogo: HTML completo (sin JS se ve todo) + filtro en JS
    def gcard(grp):
        kind = {"condition": h["k_cond"], "test": h["k_test"], "treatment": h["k_tx"]}[grp["k"]]
        tl = "".join((f'<a class="ptopic" data-a="{ta}" href="{u}">{esc_(t)}</a>' if u else f'<span class="ptopic" data-a="{ta}">{esc_(t)}</span>') for t, u, ta in grp["x"])
        return (f'<article class="pcard" data-k="{grp["k"]}" data-a="{" ".join(grp["a"])}"><span class="smallcaps">{esc_(kind)}</span><h3>{esc_(grp["t"])}</h3><p>{esc_(grp["d"])}</p>'
                f'<div class="ptopics">{tl}</div><p class="trl mini" hidden>{esc_(h["f_tr"])}</p><div class="ptopics tr"></div></article>')
    opts = f'<option value="all">{esc_(h["f_allages"])}</option>' + "".join(f'<option value="{a[0]}">{esc_(a[1] if es else a[2])} ({esc_(a[3] if es else a[4])})</option>' for a in AGES)
    secl = " · ".join(f'<a href="{s[0]}/">{esc_(s[1])}</a>' for s in g["SECTIONS"][lang])
    cat = (f'<section class="psec" id="catalogo"><div class="wrap"><div class="atitle"><div><span class="alabel">{esc_(h["ca_e"])}</span><h2>{h["ca_h"]}</h2></div><p>{esc_(h["ca_p"])}</p></div>'
           f'<div class="filters" role="group"><button class="filter" data-scope="all" aria-pressed="true">{esc_(h["f_all"])}</button><button class="filter" data-scope="condition" aria-pressed="false">{esc_(h["f_cond"])}</button>'
           f'<button class="filter" data-scope="test" aria-pressed="false">{esc_(h["f_test"])}</button><button class="filter" data-scope="treatment" aria-pressed="false">{esc_(h["f_tx"])}</button></div>'
           f'<div class="filter-row"><label>{esc_(h["f_age"])}<select id="pd-age">{opts}</select></label><input class="cinput" id="pd-q" type="search" placeholder="{esc_(h["f_ph"])}" aria-label="{esc_(h["f_ph"])}">'
           f'<span id="pd-n" class="mini" role="status" aria-live="polite"></span><button class="filter" id="pd-clear">{esc_(h["f_clear"])}</button></div>'
           f'<div class="pgrid" id="pd-cards">{"".join(gcard(x) for x in data)}</div><p class="mini" id="pd-none" hidden>{esc_(h["f_none"])}</p>'
           f'<button class="pbtn more" id="pd-more" hidden>{esc_(h["f_more"])}</button><div class="notice">{esc_(h["ca_note"])}{secl}</div></div></section>')
    cat_js = ("<script>(function(){var C=document.getElementById('pd-cards');if(!C)return;var cards=[].slice.call(C.children),scope='all',exp=false,"
              "age=document.getElementById('pd-age'),q=document.getElementById('pd-q'),n=document.getElementById('pd-n'),more=document.getElementById('pd-more'),none=document.getElementById('pd-none'),"
              "fb=[].slice.call(document.querySelectorAll('.pdh .filter[data-scope]')),W=" + json.dumps(h["f_n"], ensure_ascii=False) + ",L=" + json.dumps("es" if es else "en") + ";"
              "function nm(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();}"
              "cards.forEach(function(c){var b=c.querySelector('.ptopics');c._b=b;c._x=c.querySelector('.ptopics.tr');c._l=c.querySelector('.trl');c._t=[].slice.call(b.children);c._h=nm(c.querySelector('h3').textContent);c._i=cards.indexOf(c);});"
              "function url(){var p=new URLSearchParams();if(age.value!=='all')p.set('age',age.value);if(scope!=='all')p.set('type',scope);if(q.value.trim())p.set('q',q.value.trim());"
              "var u=location.pathname+(p.toString()?'?'+p.toString():'')+(p.toString()?'#catalogo':location.hash);try{history.replaceState(null,'',u);}catch(e){}}"
              "function run(noUrl){var a=age.value,s=nm(q.value.trim()),shown=0,nt=0,ng=0,order=[];cards.forEach(function(c){var ok=(scope==='all'||c.dataset.k===scope);"
              "var vis=0,spec=0;c._t.forEach(function(t){var ta=t.dataset.a.split(' '),tr=ta.indexOf('all')>=0,okA=a==='all'||tr||ta.indexOf(a)>=0;"
              "var m=okA&&(!s||c._h.indexOf(s)>=0||nm(t.textContent).indexOf(s)>=0);t.hidden=!m;if(m){vis++;if(!tr)spec++;}"
              "(a!=='all'&&tr?c._x:c._b).appendChild(t);});c._l.hidden=a==='all'||!c._x.querySelector('.ptopic:not([hidden])');"
              "ok=ok&&vis>0;c._sp=spec;if(ok){ng++;nt+=vis;}c._ok=ok;});"
              "var srt=cards.slice().sort(function(x,y){return a==='all'?x._i-y._i:((y._sp>0)-(x._sp>0))||x._i-y._i;});srt.forEach(function(c){C.appendChild(c);"
              "c.hidden=!c._ok||(!exp&&!s&&a==='all'&&scope==='all'&&shown>=6);if(c._ok&&!c.hidden)shown++;});"
              "more.hidden=exp||!!s||a!=='all'||scope!=='all'||ng<=6;none.hidden=ng>0;n.textContent=nt+' '+(nt===1?W[0]:W[1])+(L==='es'?' en ':' in ')+ng+' '+(ng===1?W[2]:W[3]);if(!noUrl)url();}"
              "fb.forEach(function(b){b.addEventListener('click',function(){scope=b.dataset.scope;fb.forEach(function(x){x.setAttribute('aria-pressed',x===b);});run();});});"
              "age.addEventListener('change',function(){run();});q.addEventListener('input',function(){run();});more.addEventListener('click',function(){exp=true;run();});"
              "document.getElementById('pd-clear').addEventListener('click',function(){scope='all';age.value='all';q.value='';exp=false;fb.forEach(function(x){x.setAttribute('aria-pressed',x.dataset.scope==='all');});run();});"
              "[].slice.call(document.querySelectorAll('.pdh [data-age]')).forEach(function(l){if(l.tagName==='A')l.addEventListener('click',function(){age.value=l.dataset.age;exp=true;run();});});"
              "var P=new URLSearchParams(location.search);if(P.get('age')&&age.querySelector('option[value=\"'+P.get('age')+'\"]'))age.value=P.get('age');"
              "if(P.get('type')&&['condition','test','treatment'].indexOf(P.get('type'))>=0){scope=P.get('type');fb.forEach(function(x){x.setAttribute('aria-pressed',x.dataset.scope===scope);});}"
              "if(P.get('q'))q.value=P.get('q');run(true);})();</script>")

    ex_href = "examenes/" if es else "exams/"
    MP = {"es": ("Aprende haciendo exámenes · Medpedia", "Estudia pediatría con 1.000 preguntas tipo test",
                 "Prueba gratis 5 preguntas aquí. En Medpedia tienes los 5 exámenes completos de pediatría, de 200 preguntas cada uno, con preguntas de medicina y de enfermería pediátrica, la explicación de cada respuesta, las fichas para repasar y el resultado en PDF. La suscripción anual de 45 € incluye todas las especialidades de la red de enciclopedias médicas.",
                 "Ver los exámenes completos en Medpedia ↗", "Probar 5 preguntas gratis", "Sin promesas de acreditación oficial. Las preguntas no sustituyen el temario de MIR, EIR ni de otros exámenes."),
          "en": ("Learn by doing exams · Medpedia", "Study paediatrics with 1,000 multiple-choice questions",
                 "Try 5 free questions here. Medpedia has the 5 full paediatrics exams, 200 questions each, covering medicine and paediatric nursing, with an explanation for every answer, the articles to revise and a PDF result. The €45 annual subscription covers every specialty in the medical encyclopedia network.",
                 "See the full exams on Medpedia ↗", "Try 5 free questions", "No claim of official accreditation. Questions do not replace the syllabus of MIR, EIR or other examinations.")}[lang]
    free = f'<a class="btn mpfree" href="{ex_href}">{esc_(MP[4])}</a>'
    mp = (f'<section class="wrap section"><div class="mpband"><div><span class="eyebrow">{esc_(MP[0])}</span><h2>{esc_(MP[1])}</h2><p>{esc_(MP[2])}</p>'
          f'<p class="mpbtns">{free} <a class="btn mpgo" href="https://medpedia.net/cuenta/?banco=pediatria" target="_blank" rel="noopener">{esc_(MP[3])}</a></p>'
          f'<p class="mini">{esc_(MP[5])}</p></div></div></section>')

    faq = sec_of("preguntas-frecuentes")
    fg = "".join(f'<a class="resource" href="{faq}/{it["slug"]}/"><strong>{esc_(it["title"])}</strong><span>{esc_(it["desc"][:150].rsplit(" ", 1)[0])}…</span></a>' for it in allsec.get(faq, [])[:7])
    fres = "".join(f'<a class="resource" href="{u}" target="_blank" rel="noopener"><strong>{esc_(a)} ↗</strong><span>{esc_(b)}</span></a>' for a, b, u in h["fa_res"])
    checks = "".join(f'<label class="check"><input type="checkbox"> {esc_(c)}</label>' for c in h["checks"])
    pc_js = ("<script>(function(){var b=document.getElementById('gh-pc');if(!b)return;var o=document.getElementById('gh-pcn');"
             "b.addEventListener('change',function(){o.textContent=b.querySelectorAll('input:checked').length;});})();</script>")
    fam = (f'<section class="psec" id="familias"><div class="wrap"><div class="atitle"><div><span class="alabel">{esc_(h["fa_e"])}</span><h2>{h["fa_h"]}</h2></div><p>{esc_(h["fa_p"])}</p></div>'
           f'<div class="pgrid"><div class="pcard"><h3>{esc_(h["fa_g"])}</h3>{fg}<p style="margin:14px 0 0"><a href="{faq}/">{esc_(S_TITLE[faq])} →</a></p></div>'
           f'<div class="pcard"><h3>{esc_(h["fa_pc"])}</h3><p>{esc_(h["fa_pcp"])}</p><div id="gh-pc">{checks}</div><p class="mini" role="status" aria-live="polite"><span id="gh-pcn">0</span> {esc_(h["pc_n"])}</p>{fres}</div></div></div>{pc_js}</section>')
    prc = "".join(f'<div class="pcard"><h3>{esc_(a)}</h3><p>{esc_(b)}</p><a class="pbtn" href="{c}/">{esc_(d)}</a></div>' for a, b, c, d in h["pr_c"])
    pro = (f'<section class="psec pro" id="profesionales"><div class="wrap"><div class="atitle"><div><span class="alabel">{esc_(h["pr_e"])}</span><h2>{h["pr_h"]}</h2></div><p>{esc_(h["pr_p"])}</p></div>'
           f'<div class="rgrid">{prc}</div><div class="notice">{esc_(h["pr_note"])}</div></div></section>')

    def mini(ses, nums=None, slugs=None):
        out = []
        sec = sec_of(ses)
        for it in allsec.get(sec, []):
            if (nums and int(it["num"]) in nums) or (slugs and it["num"] in slugs):
                sub = it.get("vida") or it.get("grupo", "")
                ci = g["card_img"](it.get("img"), r) if ses == "personajes" else ""
                out.append(f'<a class="card{" person" if ses == "personajes" else ""}" href="{sec}/{it["slug"]}/">{ci}<span class="tag">{esc_(sub)}</span><h3>{esc_(it["title"])}</h3><p>{esc_(it["desc"])}</p></a>')
        return "".join(out)
    vac_nums = [int(x[2]) for x in catalogo() if x[0] == "nino-sano" and x[7] == "Vacunas"]
    vac = mini("nino-sano", nums=vac_nums[:6])
    vac = f'<section class="wrap section" id="vacunas"><div class="shead"><span class="eyebrow">{esc_(h["vac_e"])}</span><h2>{esc_(h["vac_h"])}</h2><p>{esc_(h["vac_p"])}</p></div><div class="grid">{vac}</div></section>' if vac else ""
    nov = mini("novedades", nums=[1, 2, 3, 4, 5, 6])
    nov = f'<section class="wrap section"><div class="shead"><span class="eyebrow">{esc_(h["nov_e"])}</span><h2>{esc_(h["nov_h"])}</h2></div><div class="grid">{nov}</div><p><a href="{sec_of("novedades")}/">{esc_(h["nov_a"])}</a></p></section>' if nov else ""
    HP = {"es": ("Historia y personajes", "La historia de la pediatría",
                 "De las inclusas y la viruela a la rehidratación oral, las incubadoras, las vacunas y la caída de la mortalidad infantil, en 15 temas.",
                 "Ver la historia →", "Las personas detrás de la pediatría",
                 "Quienes cambiaron la salud de los niños: Jenner, Budin, Behring, Apgar, Taussig, Salk y Sabin, Farber, Mahalanabis…",
                 "Conocer a los personajes →"),
          "en": ("History and people", "The history of paediatrics",
                 "From foundling hospitals and smallpox to oral rehydration, incubators, vaccines and the fall in child mortality, in 15 topics.",
                 "Read the history →", "The people behind paediatrics",
                 "Those who changed children's health: Jenner, Budin, Behring, Apgar, Taussig, Salk and Sabin, Farber, Mahalanabis…",
                 "Meet the people →")}[lang]
    faces = "".join(f'<img src="{g["isrc"](k, r)}" alt="" loading="lazy">' for k in FACES if g["has_img"](k))
    big = next((k for k in HP_BIG if g["has_img"](k)), None)
    bigimg = f'<img class="hpbig" src="{g["isrc"](big, r)}" alt="" loading="lazy">' if big else ""
    ppl = (f'<section class="wrap section"><div class="shead"><span class="eyebrow">{esc_(HP[0])}</span></div><div class="hpgrid">'
           f'<a class="hpcard" href="{sec_of("historia")}/">{bigimg}<h3>{esc_(HP[1])}</h3><p>{esc_(HP[2])}</p><span class="more">{esc_(HP[3])}</span></a>'
           f'<a class="hpcard" href="{sec_of("personajes")}/"><span class="faces">{faces}</span><h3>{esc_(HP[4])}</h3><p>{esc_(HP[5])}</p><span class="more">{esc_(HP[6])}</span></a>'
           f'</div></section>')
    posts = blog_posts(lang, g)[:3]
    bl = "".join(f'<a class="card post" href="blog/{p["slug"]}/"><span class="tag">{g["fdate"](p["date"], lang)}</span><h3>{esc_(p["title"])}</h3><p>{esc_(p["desc"])}</p></a>' for p in posts)
    bl = f'<section class="wrap section"><div class="shead"><span class="eyebrow">{esc_(h["blog_e"])}</span><h2>{esc_(h["blog_h"])}</h2></div><div class="grid">{bl}</div><p><a href="blog/">{esc_(h["blog_a"])}</a></p></section>' if bl else ""
    netl = "".join(f'<a href="{u}" target="_blank" rel="noopener">{esc_(a)}</a>' for a, u in NETWORK_HOME)
    who = (f'<div><span class="alabel">{esc_(h["author_e"])}</span><h2>{esc_(h["author_h"])}</h2><p>{esc_(h["author_p"])}</p>'
           f'<p><a href="{g["PROJECT"][lang][0][0]}/">{esc_(h["author_a"])}</a> · <a href="{g["PROJECT"][lang][1][0]}/">{esc_(h["ed_a"])}</a></p></div>')
    net = (f'<section class="psec"><div class="wrap pgrid"><div><span class="alabel">{esc_(h["ne_e"])}</span><h2>{h["ne_h"]}</h2><p>{esc_(h["ne_p"])}</p><div class="network">{netl}</div>'
           f'<div class="notice">{esc_(h["ne_note"])}</div></div>{who}</div></section>')
    srcs = "".join(f'<a class="resource" href="{u}" target="_blank" rel="noopener"><strong>{esc_(a)} ↗</strong><span>{esc_(b)}</span></a>' for a, b, u in h["so"])
    fuentes = (f'<section class="psec" id="fuentes"><div class="wrap"><div class="atitle"><div><span class="alabel">{esc_(h["so_e"])}</span><h2>{h["so_h"]}</h2></div><p>{esc_(h["so_p"])}</p></div>'
               f'<div class="slist">{srcs}</div></div></section>')
    body = '<div class="pdh">' + hero + etapas + cat + cat_js + mp + fam + pro + vac + nov + bl + ppl + net + fuentes + '</div>'
    html_ = g["page"](lang, path, h["title"], h["desc"], body, full_title=True)
    g["write"](path, html_)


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
    title = "Congresos de pediatría" if es else "Paediatrics congresses"
    desc = ("Calendario de congresos y reuniones de pediatría, neonatología, pediatría de atención primaria, enfermería pediátrica, urgencias, infectología, alergia y gastroenterología pediátricas: AEP, AEPap, SEPEAP, SENeo, SEUP, ESPID, ESPGHAN, EAP, AAP y otros. Se actualiza cada semana."
            if es else "Calendar of paediatrics, neonatology, primary care paediatrics, paediatric nursing, emergency medicine, infectious diseases, allergy and gastroenterology congresses: AEP, AEPap, SEPEAP, SENeo, SEUP, ESPID, ESPGHAN, EAP, AAP and others. Updated every week.")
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
    orden = ["internacional", "europeo", "americano", "asia-pacifico", "nacional", "especializado"]
    tipos.sort(key=lambda t: orden.index(t) if t in orden else 99)
    chips = '<button class="chip ev-f on" data-t="">' + ("Todos" if es else "All") + "</button>" + "".join(
        f'<button class="chip ev-f" data-t="{t}">{esc(TIPO[lang].get(t, t))}</button>' for t in tipos)
    upd = g["TODAY"]
    nota = (f"Fechas tomadas de las webs oficiales de cada congreso; las marcadas «pendiente de confirmar» proceden de otras fuentes. La lista se revisa cada semana (última revisión: {_fechas('es', upd, upd)}). Confirma siempre fechas, sede e inscripción en la web del congreso. Gynecolopedia no organiza ni patrocina estos eventos."
            if es else f"Dates taken from each congress's official website; those marked «to be confirmed» come from other sources. The list is reviewed every week (last review: {_fechas('en', upd, upd)}). Always confirm dates, venue and registration on the congress website. Gynecolopedia does not organise or sponsor these events.")
    body = f'''<header class="phead wrap"><span class="eyebrow">{"Agenda" if es else "Calendar"}</span><h1>{esc(title)}</h1><p class="lead">{esc(desc)}</p></header>
<style>.ev-filtros{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}}.ev-f{{font:inherit;font-size:14px;font-weight:600;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:var(--card,#fff);color:var(--ink);cursor:pointer}}.ev-f.on{{background:var(--accent);color:#fff;border-color:var(--accent)}}.ev-mes{{font-size:22px;margin:28px 0 12px}}.ev{{margin:0 0 12px;padding:18px 20px}}.ev h3{{margin:4px 0 6px;font-size:20px}}.ev-fecha{{margin:0;font-weight:700;color:var(--gold);font-size:14px;letter-spacing:.3px}}.ev-meta,.ev-tema{{margin:0;color:var(--muted,#55706b);font-size:15px}}.ev-tema{{margin-top:6px}}.ev-tag{{font-weight:600;color:#8a5a14;background:#f6ecd9;border-radius:8px;padding:1px 8px;font-size:12px;margin-left:6px}}</style>
<section class="wrap narrow section" style="padding-top:0">
<div class="ev-filtros" role="group" aria-label="{"Filtrar por ámbito" if es else "Filter by scope"}">{chips}</div>
<div id="ev-lista">{"".join(cards)}</div>
<p class="mini" id="ev-vacio" hidden>{"No hay congresos próximos en este filtro." if es else "No upcoming congresses for this filter."}</p>
<p class="mini" style="margin-top:24px">{esc(nota)}</p>
</section>
<script>(function(){{var hoy=new Date().toISOString().slice(0,10),t='';function f(){{var vis={{}},n=0;document.querySelectorAll('.ev').forEach(function(a){{var ok=(!a.dataset.fin||a.dataset.fin>=hoy)&&(!t||a.dataset.tipo===t);a.hidden=!ok;if(ok){{vis[a.dataset.ym]=1;n++;}}}});document.querySelectorAll('.ev-mes').forEach(function(h){{h.hidden=!vis[h.dataset.ym];}});document.getElementById('ev-vacio').hidden=n>0;}}document.querySelectorAll('.ev-f').forEach(function(b){{b.addEventListener('click',function(){{t=b.dataset.t;document.querySelectorAll('.ev-f').forEach(function(x){{x.classList.toggle('on',x===b);}});f();}});}});f();}})();</script>'''
    extra = {"mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": x} for i, x in enumerate(ld)]}}
    html_ = g["page"](lang, path, title, desc, body, ldtype="CollectionPage", extra_ld=extra)
    g["write"](path, html_)
    search.append({"t": title, "d": desc, "u": path[len(lp):], "k": "congresos eventos pediatría neonatología" if es else "congresses events paediatrics neonatology", "n": " ".join(e["nombre"] for e in ev)[:400]})


# ---------- Blog: src/<lang>/blog/AAAA-MM-DD-slug.md (nunca se borran entradas; la más reciente primero) ----------
def blog_posts(lang, g):
    d = os.path.join(g["SRC"], lang, "blog")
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
    title = "Blog de Pediatripedia" if es else "Pediatripedia blog"
    desc = ("Una entrada nueva cada semana: estudios recientes explicados, vacunas, crianza y salud infantil, mitos frecuentes e historia de la pediatría. Las entradas anteriores se conservan siempre."
            if es else "A new post every week: recent studies explained, vaccines, parenting and child health, common myths and the history of paediatrics. Older posts always stay.")
    body = (f'<header class="phead wrap"><span class="eyebrow">Blog</span><h1>{title}</h1><p class="lead">{desc}</p><p><a href="./feed.xml">RSS</a></p></header>'
            f'<section class="wrap section" style="padding-top:0"><div class="grid">{"".join(cards)}</div></section>')
    g["write"](path + "index.html", g["page"](lang, path, title, desc, body, alt=("en/blog/" if es else "blog/")))
    site = g["SITE"]
    items = "".join(f'<item><title>{esc(p["title"])}</title><link>{site}{lp}blog/{p["slug"]}/</link><guid>{site}{lp}blog/{p["slug"]}/</guid><pubDate>{p["date"]}</pubDate><description>{esc(p["desc"])}</description></item>' for p in posts[:30])
    rss = f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{title}</title><link>{site}{lp}blog/</link><description>{esc(desc)}</description><language>{lang}</language>{items}</channel></rss>'
    os.makedirs(os.path.join(g["OUT"], path), exist_ok=True)
    open(os.path.join(g["OUT"], path, "feed.xml"), "w", encoding="utf-8").write(rss)


