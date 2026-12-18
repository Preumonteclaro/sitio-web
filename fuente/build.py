#!/usr/bin/env python3
"""Genera la página de ventas estática del Preuniversitario Monte Claro.

Salida:
  build/index.html          -> página final (imágenes en img/)
  build/preview.html        -> misma página con imágenes apuntando al sitio actual
  build/descargar-imagenes.sh -> descarga las imágenes a img/
"""
import html, json, pathlib

OUT = pathlib.Path(__file__).parent / "build"
OUT.mkdir(exist_ok=True)

SITE = "https://aula.preumonteclaro.cl"
MEDIA = SITE + "/pluginfile.php/1/local_edwiserpagebuilder/media/"
CAL = "https://calendly.com/agustin-niu/entrevista-preuniversitario-mote-claro"
WA = "https://wa.me/56994456355"
WA_TXT = "+56 9 9445 6355"
BASES = SITE + "/local/edwiserpagebuilder/page.php?id=2"
SIMULADOR = SITE + "/simulador-puntaje-paes"
AULA = SITE + "/login/index.php"
VIDEO = "https://monteclaro-videos.s3.sa-east-1.amazonaws.com/Preu+Monte+Claro+2026+final.mp4"

# nombre local -> URL de origen
IMGS = {}
def img(local, src):
    IMGS[local] = src
    return "img/" + local

LOGO = img("logo-monte-claro.png", SITE + "/pluginfile.php/1/theme_remui/logo/1741872615/logo-pmc-white%201.png")
FAVICON = img("favicon.png", SITE + "/pluginfile.php/1/theme_remui/faviconurl/1741872615/Favicon2_MonteClaro.png")
HERO_XL = img("portada-2400.webp", MEDIA + "921263305/lp-portada-2400-1the.webp")
HERO_L = img("portada-1600.webp", MEDIA + "741622107/lp-portada-1600-1the.webp")
HERO_S = img("portada-900.webp", MEDIA + "232241393/lp-portada-900-1the.webp")
IMG_PERS = img("personalizacion.webp", MEDIA + "722074133/Personalizacion-opt-8bpeg.webp")
IMG_EXC = img("excelencia.webp", MEDIA + "490475077/Excelencia-academica-opt-2id2g.webp")
IMG_DISC = img("disciplina.webp", MEDIA + "732114456/Disciplina-opt-dui8a.webp")
IMG_INT1 = img("intensivo-1.webp", MEDIA + "484738431/lp-hero-a-1400-pfrs.webp")
IMG_INT2 = img("intensivo-2.webp", MEDIA + "634032570/lp-grupo2-1200-ezzf.webp")
IMG_PLAN = img("plan-presencial.webp", MEDIA + "556046628/Foto-Presencial-LP-opt-psrwt.webp")

LOGO_IDS = {1: 147977906, 2: 441199200, 3: 137062791, 4: 466262686, 5: 676029238, 6: 303671233,
            7: 744065977, 8: 147550465, 9: 705634698, 10: 326403905, 11: 670512995, 12: 271665043,
            13: 194989654, 14: 905646829, 15: 684060698, 16: 302836223, 17: 497344460, 18: 774128903,
            19: 456428816}
LOGOS = [img(f"colegio-{n:02d}.webp", f"{MEDIA}{i}/lp-logo-{n:02d}-pfrs.webp") for n, i in LOGO_IDS.items()]

PROFES = [
    ("Francisco", "Historia", "Colegio Cordillera", "856285866/Captura-de-pantalla-2026-03-29-a-la-s-5-10-21-p-m-opt-qmsx0.webp"),
    ("Cristóbal", "Química", "Colegio Tabancura", "927576292/bersezio-opt-05i4o.webp"),
    ("Patricia", "M1 y M2", "Colegio San Benito", "298157168/Captura-de-pantalla-2026-03-29-a-la-s-5-32-46-p-m-opt-cckza.webp"),
    ("Álvaro", "Historia", "Colegio Cambridge", "949849926/Captura-de-pantalla-2025-03-12-a-la-s-5-14-11-p-m-opt-xh9nh.webp"),
    ("José Luis", "Matemáticas", "Colegio Tabancura", "137450455/Captura-de-pantalla-2025-03-12-a-la-s-4-38-36-p-m-opt-v4ra1.webp"),
    ("Victoria", "Competencia Lectora", "Colegio Cumbres", "153428346/Captura-de-pantalla-2026-03-29-a-la-s-5-42-26-p-m-opt-nri5n.webp"),
    ("Camilo", "Biología", "Colegio San Benito", "830717495/Captura-de-pantalla-2026-03-29-a-la-s-5-36-50-p-m-opt-z3z0s.webp"),
    ("Diego", "Física", "Instituto Hebreo", "308806741/Captura-de-pantalla-2025-03-12-a-la-s-5-00-44-p-m-opt-7iv42.webp"),
    ("Freddy", "Física", "Colegio Tabancura", "914275103/Captura-de-pantalla-2026-03-29-a-la-s-5-15-55-p-m-opt-99314.webp"),
    ("Francisco", "Química", "Instituto Hebreo", "963003228/Captura-de-pantalla-2026-03-29-a-la-s-5-38-37-p-m-opt-8amus.webp"),
    ("Valentina", "Competencia Lectora", "Instituto Hebreo", None),
    ("Rodrigo", "M1", "Colegio Tabancura", "129921118/Rodrigo-de-la-Fuente-opt-uposh.webp"),
    ("Marisol", "Competencia Lectora", "Colegio San Benito", "131113214/Captura-de-pantalla-2026-03-29-a-la-s-5-43-24-p-m-opt-2fqjl.webp"),
]

TESTIMONIOS = [
    ("Emma Purcell", "Colegio Craighouse", "623515633/4-opt-pml4e.webp",
     "Yo fui alumna de Ciencias en Monte Claro. Saqué 888 y entré a mi primera prioridad de carrera. Recomiendo el preu muchísimo porque es súper personalizado, las clases son chicas y se puede dar mucho el conversar con el profesor y resolver todas las dudas."),
    ("Vicente Letelier", "Colegio Monte Tabor", "646063867/1-opt-e1z2o.webp",
     "Dejo muy recomendado el preu, saqué 1000 puntos en M1 y entré a Ingeniería en la Católica. Lo dejo recomendadísimo por su amabilidad, simpatía y el trabajo que se hace durante todo el año. Además, las salas son muy cómodas y te acogen muy bien."),
    ("Santiago Larrain", "Colegio Alemán", "249723864/5-opt-od75d.webp",
     "Lo dejo muy recomendado, en particular Ciencias y Competencia Lectora me gustó muchísimo. Pude sacar sobre 870 en ambos."),
    ("Ismael Pezoa", "Colegio Mayflower", "761722660/2-opt-d9dcj.webp",
     "Yo tuve un grupo espectacular acá. Siempre la pasé bien en esa clase, siempre la esperaba. Los profesores te apoyaban harto. En general, se generaba un muy buen ambiente."),
    ("Daniel Ortegon", "Instituto Hebreo", "753664498/daniel_ortegon.jpg",
     "Quiero destacar al Preuniversitario Monte Claro por la excelente preparación que nos entrega para la PAES 2026, especialmente por sus guías de estudio, los ensayos que realizamos constantemente y la calidad y disposición de sus profesores. Todo esto nos ayuda a practicar, reforzar nuestros conocimientos y llegar mucho más preparados a la prueba."),
    ("Elisa Martinic", "Colegio Craighouse", "456752827/3-opt-1ekma.webp",
     "Tienen un material actualizado, muy completo. Los profesores están ahí para apoyarte. Responden cualquier duda que tengas."),
    ("Santiago Kattan", "Colegio Monte Tabor y Nazaret", "76659898/santiago_kattan.jpg",
     "Hay muchos ensayos durante el año, las salas son muy calladas y con buena temperatura además de los dulces, los profesores explican todo súper bien y van a un buen ritmo, y por último el ambiente entre los alumnos es súper sano donde varios se explican las cosas entre sí."),
    ("Benjamín Rivera", "Colegio Dunalastair", "871789225/benjamin_rivera.jpg",
     "Los profesores son muy simpáticos, te enseñan bien, te explican múltiples veces si lo necesitas y generan un muy buen ambiente. Además entre los compañeros, profesores y el ambiente del Preu se genera un clima de buena onda y disposición por aprender que alegra mucho y anima aun cuando sean clases tarde como a las 7 de la noche. También me gustan los horarios."),
    ("Nicolás Morales", "Colegio Monte Tabor", None,
     "Sin duda lo recomiendo por el ambiente que se da y definitivamente por los profesores, que son muy buenos. Siempre tienen la disposición para ayudar."),
    ("Sofía Aljaro", "Colegio Saint Andrew", "173451496/sofia_aljaro.jpg",
     "El ambiente es lo que más me gusta porque siempre nos ayudamos entre nosotros y nunca se queda una duda pendiente, los profes explican todo muy bien y te resuelven todas las dudas."),
    ("Ana Larrive", "Colegio Everest", "69313022/ana_larrive.jpg",
     "Las guías son increíbles. Si es que uno no puede ir a la clase tienes las guías que explican muy bien toda la materia."),
    ("Josefina Huidobro", "Colegio San Miguel Arcángel", "503046047/josefina_huidobro.jpg",
     "Los profesores son muy buenos y las guías sirven mucho, en especial porque tienen la materia, ejercicios y luego la práctica individual."),
    ("Mateo Leiva", "Colegio Mayflower", "694212493/mateo_leiva.jpg",
     "Hay un buen ambiente entre compañeros. Los profesores disponibles en cualquier momento. Y por último las guías muy buenas y cubren cualquier aspecto de la materia."),
    ("Catalina Araneda", "Colegio Craighouse", "254869195/catalina_araneda.jpg",
     "Los profesores hacen las clases más entretenidas y me ayudan a entender contenidos más complicados."),
    ("Mara Contador", "Colegio Dunalastair", "436253557/mara_contador.jpg",
     "Muy buen plan de estudio, siempre hay guías y ensayos para hacer."),
    ("Victoria Ramirez", "Colegio Alemán", "489237451/victoria_ramirez.jpg",
     "Los profesores son muy buenos y se nota que les gusta lo que enseñan."),
    ("José Miguel Baeza", "Colegio Everest", "961520059/jose_miguel_baeza.jpg",
     "Los profesores, administradores y compañeros hacen una gran diferencia."),
]

FAQ = [
    ("¿Cómo puedo cotizar cursos?",
     f"En la misma entrevista realizamos tu cotización para poder evaluar los descuentos aplicables a tu caso. Puedes escribirnos por WhatsApp al {WA_TXT} o <a href=\"{CAL}\">agendar directamente tu entrevista aquí</a>."),
    ("¿Qué packs de cursos ofrecen?",
     "<ul><li><b>Pack Simple:</b> 1 curso</li><li><b>Pack Doble:</b> 2 cursos</li><li><b>Pack Triple:</b> 3 cursos</li><li><b>Pack Full</b> (Científico o Humanista): 4 cursos</li></ul>Al inscribir más de un curso, el precio por curso es menor.<br>Cursos: Matemáticas 1 y 2, Competencia Lectora, Ciencias e Historia."),
    ("¿Cuáles son los horarios?",
     "Contamos con clases de todas las asignaturas de lunes a jueves desde las 17:00 hrs."),
    ("¿Cuánto duran las clases?",
     "<ul><li>Competencia Lectora: 80 minutos</li><li>Matemáticas (M1 y M2): 80 minutos</li><li>Historia: 80 minutos</li><li>Ciencias: 110 minutos</li></ul>"),
    ("¿Cuál es la metodología de las clases?",
     "Clases presenciales que se realizan de manera semanal por profesores de excelencia, con un máximo de 10 alumnos por sala. La metodología dinámica de nuestras clases apunta a una clase participativa como herramienta para promover una mayor participación y un aprendizaje activo.<br><br>Se realiza mensualmente un reporte de seguimiento, que contiene asistencia acumulada, progreso en puntaje de ensayos, y estadísticas sobre ejes temáticos y habilidades."),
    ("¿Cuándo inician las clases?",
     "Las clases comienzan el lunes 29 de marzo del 2027."),
    ("¿Qué material utilizan?",
     "En Ediciones Monte Claro nos dedicamos exclusivamente al desarrollo y actualización de material según el último temario DEMRE. Contamos con un equipo de alto rendimiento en cada departamento según ramo, y únicamente con profesores con experiencia previa en DEMRE para realizar esta labor."),
    ("¿Aceptan alumnos de II° y III° medio?",
     "Sí. Históricamente, el 100% de los estudiantes que se inscriben en estos niveles ingresa a su primera opción universitaria, lo que demuestra la efectividad de nuestra preparación académica en esta etapa clave."),
    ("¿Ofrecen cursos intensivos?",
     "Sí, ofrecemos intensivos de Matemáticas M1 y de Competencia Lectora, tanto para el 1er semestre como para el 2do semestre."),
    ("¿Ofrecen cursos online?",
     "Actualmente estamos actualizando nuestro preuniversitario para incorporar esta modalidad. Te invitamos a estar atento a nuestras novedades para conocer más detalles próximamente."),
]

e = html.escape

UNIS = ["Universidad Católica de Chile", "Universidad del Desarrollo", "Universidad de Chile",
        "Universidad Adolfo Ibáñez", "Universidad de los Andes", "Universidad Andrés Bello", "Universidad Mayor"]
SIM_ROWS = [l.split("|") for l in (pathlib.Path(__file__).parent / "simulador-datos.txt").read_text(encoding="utf-8").strip().split("\n")]
SIM_DATA = [[] for _ in UNIS]
for r in SIM_ROWS:
    SIM_DATA[int(r[0])].append([r[1], r[2]] + r[3:11])
SIM_JSON = json.dumps({"u": UNIS, "d": SIM_DATA}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

def initials(name):
    p = name.split()
    return (p[0][0] + (p[1][0] if len(p) > 1 else "")).upper()

def profe_html():
    out = []
    for i, (n, ramo, col, src) in enumerate(PROFES):
        if src:
            local = img(f"profe-{i+1:02d}.webp", MEDIA + src)
            pic = f'<img src="{local}" alt="Profesor(a) {e(n)}" width="180" height="180" loading="lazy" decoding="async">'
        else:
            pic = f'<span class="ini" aria-hidden="true">{initials(n)}</span>'
        out.append(f'<li class="profe">{pic}<b>{e(n)}</b><span>{e(ramo)}</span><small>{e(col)}</small></li>')
    return "\n".join(out)

def testi_html():
    out = []
    for i, (n, col, src, q) in enumerate(TESTIMONIOS):
        if src:
            ext = src.rsplit(".", 1)[1]
            local = img(f"alumno-{i+1:02d}.{ext}", MEDIA + src)
            pic = f'<img src="{local}" alt="" width="56" height="56" loading="lazy" decoding="async">'
        else:
            pic = f'<span class="ini sm" aria-hidden="true">{initials(n)}</span>'
        out.append(f'<li class="testi"><blockquote>“{e(q)}”</blockquote><footer>{pic}<span><b>{e(n)}</b><small>{e(col)}</small></span></footer></li>')
    return "\n".join(out)

def faq_html():
    return "\n".join(f'<details><summary>{e(q)}</summary><div>{a}</div></details>' for q, a in FAQ)

def logos_html():
    return "\n".join(f'<li><img src="{l}" alt="Colegio con convenio" width="96" height="96" loading="lazy" decoding="async"></li>' for l in LOGOS)

ICON = {
 "wa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.4-.2Z"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M7 3v3M17 3v3M4 9h16M5 5h14a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm4 9 2 2 4-4"/></svg>',
 "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
}

def ul(items):
    return '<ul class="ticks">' + "".join(f'<li>{ICON["check"]}<span>{i}</span></li>' for i in items) + "</ul>"

PAGE = f"""<!DOCTYPE html>
<html lang="es-CL">
<head>
<!-- Etiqueta de Google Ads (medición de entrevistas y WhatsApp) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-17772452558"></script>
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('js',new Date());gtag('config','AW-17772452558');
document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a[href*="wa.me"]');if(a){{gtag('event','conversion',{{'send_to':'AW-17772452558/H08_CMbg6M4dEM61yJpC','value':1.0,'currency':'CLP','transport_type':'beacon'}});}}}},true);
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Preuniversitario Monte Claro | Preu presencial PAES en La Dehesa</title>
<meta name="description" content="Preuniversitario presencial en La Dehesa para la PAES. Grupos de 6 a 10 alumnos, profesores de los mejores colegios y material elaborado por profesores con experiencia DEMRE. Agenda tu entrevista.">
<meta property="og:title" content="Preuniversitario Monte Claro">
<meta property="og:description" content="Grupos de 6 a 10 alumnos. El 84% de nuestros alumnos entra a su 1ra prioridad de carrera y universidad.">
<meta property="og:image" content="https://www.preumonteclaro.cl/{HERO_L}">
<meta name="theme-color" content="#293d85">
<link rel="canonical" href="https://www.preumonteclaro.cl/">
<meta property="og:url" content="https://www.preumonteclaro.cl/">
<meta property="og:type" content="website">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"EducationalOrganization","name":"Preuniversitario Monte Claro","alternateName":"Preu Monte Claro","url":"https://www.preumonteclaro.cl/","logo":"https://www.preumonteclaro.cl/img/logo-monte-claro.png","telephone":"+56994456355","address":{{"@type":"PostalAddress","streetAddress":"Av. La Dehesa 1822, Local 203","addressLocality":"Lo Barnechea","addressRegion":"Región Metropolitana","addressCountry":"CL"}},"sameAs":["https://www.instagram.com/preumonteclaro"]}}</script>
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="marca.css">
<link rel="preload" as="image" href="{HERO_L}" imagesrcset="{HERO_S} 900w, {HERO_L} 1600w, {HERO_XL} 2400w" imagesizes="100vw" fetchpriority="high">
<style>
:root{{--navy:var(--pmc-navy,#293d85);--navy-d:var(--pmc-navy-d,#1d2c63);--green:var(--pmc-green,#9bc354);--green-d:var(--pmc-green-d,#7fa63d);--ink:var(--pmc-ink,#1f2937);--mute:var(--pmc-mute,#4c5a73);--line:var(--pmc-line,#e3e7ef);--soft:var(--pmc-soft,#f4f6fb);--r:var(--pmc-radius,16px)}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-behavior:smooth;scroll-padding-top:84px}}
body{{margin:0;font:16px/1.6 var(--pmc-font,Inter,system-ui,sans-serif);color:var(--ink);background:#fff;overflow-x:clip}}
img{{max-width:100%;height:auto;display:block}}
a{{color:var(--navy)}}
h1,h2,h3{{line-height:1.12;margin:0 0 .5em;text-wrap:balance;color:var(--navy)}}
h2{{font-size:clamp(28px,4.2vw,42px);letter-spacing:-.01em}}
h3{{font-size:22px}}
p{{margin:0 0 1em}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 max(5vw,18px)}}
.band{{padding:clamp(48px,7vw,96px) 0}}
.soft{{background:var(--soft)}}
.lead{{font-size:18px;color:var(--mute);max-width:62ch}}
.center{{text-align:center}}.center .lead{{margin-inline:auto}}
.btn{{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 26px;border-radius:999px;font-weight:700;font-size:16px;text-decoration:none;transition:transform .15s,background .15s;border:2px solid transparent;white-space:nowrap}}
.btn svg{{width:22px;height:22px;flex:none}}
.btn:hover{{transform:translateY(-1px)}}
.btn:focus-visible,summary:focus-visible,a:focus-visible{{outline:3px solid var(--green);outline-offset:3px}}
.btn-green{{background:var(--green);color:#fff}}.btn-green:hover{{background:var(--green-d)}}
.btn-navy{{background:var(--navy);color:#fff}}.btn-navy:hover{{background:var(--navy-d)}}
.btn-ghost{{border-color:currentColor;color:#fff}}
.btn-line{{border-color:var(--navy);color:var(--navy)}}
.ctas{{display:flex;flex-wrap:wrap;gap:12px}}
/* sorteo */
.promo{{background:var(--green);color:#14210a;font-size:15px;text-align:center;padding:9px 16px;line-height:1.4}}
.promo a{{color:inherit;font-weight:700}}
/* nav */
header.nav{{position:sticky;top:0;z-index:20;background:var(--navy);box-shadow:0 1px 0 rgba(255,255,255,.08)}}
.nav .wrap{{display:flex;align-items:center;gap:20px;height:104px;transition:height .2s;max-width:1400px}}
.nav nav,.nav nav a,.nav .brand,.nav .aula,.nav .btn{{flex:none}}
.nav .brand img{{height:76px;width:auto;transition:height .2s}}
header.nav.small .wrap{{height:68px}}
header.nav.small .brand img{{height:44px}}
@media(max-width:1100px){{.nav .wrap{{height:84px}}.nav .brand img{{height:56px}}}}
.plan h2{{font-size:clamp(26px,3vw,36px)}}
@media(max-width:520px){{.nav .wrap{{height:72px}}.nav .brand img{{height:42px}}header.nav.small .wrap{{height:60px}}header.nav.small .brand img{{height:36px}}}}
.nav nav{{display:flex;align-items:center;gap:clamp(14px,1.5vw,24px);margin-left:auto}}
.nav nav a{{color:#dfe5f7;text-decoration:none;font-size:15px;font-weight:500;white-space:nowrap;line-height:1}}
.nav nav a:hover{{color:#fff}}
.nav .btn{{min-height:44px;padding:0 18px;font-size:15px}}
.nav .aula{{color:#dfe5f7;font-size:14px;text-decoration:none;white-space:nowrap}}
@media(min-width:1181px) and (max-width:1360px){{.nav .brand img{{height:60px}}.nav nav{{gap:14px}}.nav nav a{{font-size:14px}}}}
.menu-btn{{display:none;align-items:center;gap:8px;background:transparent;border:1px solid rgba(255,255,255,.35);color:#fff;border-radius:8px;min-height:44px;padding:0 14px;font:600 15px Inter,system-ui,sans-serif;cursor:pointer;flex:none}}
.menu-btn span{{display:block;width:18px;height:2px;background:#fff;box-shadow:0 6px 0 #fff,0 -6px 0 #fff}}
.nav nav .solo-menu{{display:none}}
@media(max-width:1180px){{.nav nav{{display:none}}.nav .aula{{margin-left:auto}}.menu-btn{{display:inline-flex}}.nav nav.open{{display:flex;position:absolute;top:100%;left:0;right:0;flex-direction:column;align-items:stretch;gap:0;margin:0;background:var(--navy);padding:6px 0 14px;box-shadow:0 12px 24px rgba(0,0,0,.25);max-height:calc(100vh - 150px);overflow-y:auto}}.nav nav.open a{{padding:15px 24px;font-size:17px;border-top:1px solid rgba(255,255,255,.08)}}.nav nav.open .solo-menu{{display:block;color:var(--green)}}}}
@media(max-width:520px){{.nav .aula{{display:none}}.menu-btn{{margin-left:auto}}}}
/* hero: foto nítida, sin velo, como la portada original */
.hero{{position:relative;background:#dfe6ee}}
.hero picture img{{width:100%;height:auto;aspect-ratio:16/9;max-height:calc(100vh - 110px);object-fit:cover;object-position:center 40%}}
.hero .over{{position:absolute;left:0;right:0;top:0;padding-top:clamp(16px,3vw,40px)}}
.hero .btn-navy{{min-height:46px;padding:0 24px;border-radius:6px;font-size:15px;letter-spacing:.02em;box-shadow:0 4px 14px rgba(0,0,0,.25)}}
.hero h1{{color:#fff;font-size:clamp(24px,3.6vw,46px);margin:.45em 0 0;max-width:none;text-shadow:0 2px 6px rgba(0,0,0,.55),0 0 22px rgba(0,0,0,.35)}}
@media(max-width:520px){{.hero .btn-navy{{min-height:40px;padding:0 16px;font-size:14px}}}}
@media(max-width:700px){{.hero .over{{position:static;background:var(--navy);padding:20px 0 22px}}.hero .over .wrap{{display:flex;flex-direction:column;align-items:flex-start;gap:12px}}.hero h1{{margin:0;font-size:28px;text-shadow:none;order:-1}}.hero .btn-navy{{background:var(--green);box-shadow:none}}.hero .btn-navy:hover{{background:var(--green-d)}}}}
@media(max-width:520px){{header.nav .btn{{display:none}}}}

/* stats */
.stats{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:-40px;position:relative;z-index:2}}
.stat{{background:#fff;border-radius:var(--r);padding:24px 22px;box-shadow:0 10px 30px rgba(21,33,77,.12)}}
.stat b{{display:block;font-size:clamp(30px,3.4vw,40px);line-height:1;color:var(--navy);margin-bottom:10px}}
.stat span{{font-size:15px;color:var(--mute);line-height:1.45;display:block}}
.stat strong{{font-weight:700;color:var(--ink)}}
@media(max-width:900px){{.stats{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:480px){{.stats{{grid-template-columns:minmax(0,1fr);margin-top:20px}}}}
/* botones de secciones */
.chips{{display:flex;flex-wrap:wrap;justify-content:center;gap:10px 12px;margin:34px auto 0;max-width:1000px}}
.chip{{display:inline-flex;align-items:center;min-height:44px;padding:0 20px;border-radius:999px;font-weight:700;font-size:15px;text-decoration:none;color:#fff;white-space:nowrap;transition:transform .15s,background .15s;box-shadow:0 4px 12px rgba(21,33,77,.12)}}
.chip:hover{{transform:translateY(-2px)}}
.chip.n{{background:var(--navy)}}.chip.n:hover{{background:var(--navy-d)}}
.chip.g{{background:var(--green)}}.chip.g:hover{{background:var(--green-d)}}
@media(max-width:600px){{.chips{{gap:8px}}.chip{{font-size:14px;padding:0 14px;min-height:40px;white-space:normal;text-align:center;line-height:1.2}}}}
/* feature rows */
.row{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,72px);align-items:center}}
.row+.row{{margin-top:clamp(48px,7vw,88px)}}
.row.flip .media{{order:2}}
.media img{{border-radius:var(--r);width:100%;aspect-ratio:4/3;object-fit:cover;box-shadow:0 18px 40px rgba(21,33,77,.14)}}
.kicker{{color:var(--green-d);font-weight:700;font-size:15px;margin-bottom:6px}}
@media(max-width:800px){{.row{{grid-template-columns:minmax(0,1fr)}}.row.flip .media{{order:0}}}}
.ticks{{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:14px}}
.ticks li{{display:flex;gap:12px;align-items:flex-start}}
.ticks svg{{width:24px;height:24px;flex:none;color:#fff;background:var(--green);border-radius:50%;padding:4px;margin-top:1px}}
.ticks small{{display:block;color:var(--mute);font-size:14px}}
/* video */
.video{{max-width:900px;margin:28px auto 0;border-radius:var(--r);overflow:hidden;background:#000;box-shadow:0 18px 40px rgba(21,33,77,.18)}}
.video video{{width:100%;display:block;aspect-ratio:16/9;background:#000}}
/* simulador */
.sim{{max-width:820px;margin:28px auto 0;background:var(--navy);color:#fff;border-radius:22px;padding:clamp(22px,4vw,40px);box-shadow:0 24px 50px rgba(21,33,77,.22);text-align:left}}
.sim label{{display:block;font-size:14px;font-weight:600;color:#dfe5f7;margin-bottom:6px}}
.sim select,.sim input{{width:100%;min-height:48px;border-radius:10px;border:2px solid transparent;background:#e6f1d6;color:var(--navy-d);font:600 16px/1.2 inherit;padding:0 14px}}
.sim select:focus,.sim input:focus{{outline:none;border-color:var(--green)}}
.sim .g2{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px}}
.sim .g3{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:18px}}
.sim .hide{{display:none}}
.sim .go{{width:100%;margin-top:22px;border:0;cursor:pointer;font-family:inherit;border-radius:12px}}
.sim .msg{{margin-top:14px;color:#ffd5d5;font-size:15px;min-height:1em}}
.sim .det{{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));gap:10px;margin-top:22px}}
.sim .det div{{border:1.5px solid rgba(255,255,255,.75);border-radius:10px;padding:10px;text-align:center;font-size:13px;line-height:1.45}}
.sim .det b{{display:block;font-size:14px}}
.sim .tot{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;margin-top:18px}}
.sim .tot div{{background:var(--green);border-radius:12px;padding:16px;text-align:center}}
.sim .tot span{{display:block;font-weight:700;font-size:15px}}
.sim .tot b{{display:block;font-size:clamp(26px,4vw,34px);line-height:1.15;margin-top:4px}}
.sim .verdict{{margin-top:14px;text-align:center;font-weight:600;font-size:16px}}
.sim .note{{margin-top:10px;font-size:13px;color:#c9d2ee;text-align:center}}
@media(max-width:600px){{.sim .g2,.sim .g3{{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}.sim .g2{{grid-template-columns:minmax(0,1fr)}}}}
/* plan */
.plan{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:0;border-radius:22px;overflow:hidden;background:var(--navy);color:#fff;box-shadow:0 24px 50px rgba(21,33,77,.22)}}
.plan .txt{{padding:clamp(28px,4vw,52px)}}
.plan+.facts,.facts+.plan,.plan+.plan{{margin-top:clamp(28px,4vw,44px)}}
.plan.flip .pic{{order:-1}}
.packs.two{{grid-template-columns:repeat(2,minmax(0,1fr))}}
.subj{{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:4px 0 18px}}
.subj em{{font-style:normal;font-weight:700;color:#fff;margin-right:2px}}
.subj span{{background:var(--green);color:#14210a;font-weight:700;font-size:13px;padding:6px 12px;border-radius:999px;white-space:nowrap}}
.plan h2,.plan h3{{color:#fff}}
.plan .txt>p{{color:#dfe5f7}}
.plan img{{width:100%;height:100%;object-fit:cover;min-height:280px}}
.plan .ticks svg{{color:var(--navy)}}
.packs{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:22px 0}}
.pack{{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:12px;padding:12px;text-align:center}}
.pack b{{display:block;font-size:15px}}.pack span{{font-size:13px;color:#c9d2ee}}
.fine{{font-size:13px;color:#c9d2ee;margin-top:8px}}
@media(max-width:860px){{.plan{{grid-template-columns:minmax(0,1fr)}}.plan .pic{{order:-1}}.plan img{{min-height:0;aspect-ratio:16/9}}}}
@media(max-width:520px){{.packs{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
.facts{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:22px}}
.fact{{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:20px}}
.fact b{{color:var(--navy);display:block;margin-bottom:4px}}
.fact span{{color:var(--mute);font-size:15px}}
@media(max-width:760px){{.facts{{grid-template-columns:minmax(0,1fr)}}}}
/* profes */
.profes{{list-style:none;padding:0;margin:32px 0 0;display:flex;flex-wrap:wrap;justify-content:center;gap:26px 22px}}
.profe{{width:160px}}
.profe{{text-align:center;display:flex;flex-direction:column;align-items:center}}
.profe img,.profe .ini{{width:132px;height:132px;border-radius:50%;object-fit:cover;margin-bottom:12px;border:4px solid #fff;box-shadow:0 6px 18px rgba(21,33,77,.14)}}
.profe b{{color:var(--navy);font-size:17px}}
.profe span{{font-size:15px;font-weight:600}}
.profe small{{font-size:14px;color:var(--mute)}}
.ini{{display:grid;place-items:center;background:var(--navy);color:#fff;font-weight:700;font-size:34px}}
.ini.sm{{font-size:18px}}
@media(max-width:600px){{.profes{{gap:22px 10px}}.profe{{width:calc(33.33% - 7px)}}.profe img,.profe .ini{{width:84px;height:84px;font-size:24px}}.profe b{{font-size:15px}}.profe span,.profe small{{font-size:13px;line-height:1.35}}}}
/* testimonios */
.slider{{position:relative;margin-top:28px}}
.track{{list-style:none;margin:0;padding:4px 2px 18px;display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:thin}}
.testi{{flex:0 0 min(360px,86%);scroll-snap-align:start;background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:24px;display:flex;flex-direction:column;justify-content:space-between;gap:18px}}
.testi blockquote{{margin:0;font-size:16px;color:var(--ink)}}
.testi footer{{display:flex;align-items:center;gap:12px}}
.testi img,.testi .ini{{width:56px;height:56px;border-radius:50%;object-fit:cover;flex:none}}
.testi b{{display:block;color:var(--navy);line-height:1.25}}.testi small{{color:var(--mute);font-size:14px}}
.arrows{{display:flex;gap:10px;justify-content:flex-end}}
.arrows button{{width:46px;height:46px;border-radius:50%;border:2px solid var(--navy);background:#fff;color:var(--navy);font-size:20px;cursor:pointer}}
.arrows button:hover{{background:var(--navy);color:#fff}}
/* logos */
.logos{{list-style:none;padding:0;margin:28px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:22px 18px;align-items:center;justify-items:center}}
.logos img{{width:84px;height:84px;object-fit:contain}}
/* recursos */
.tools{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:28px}}
.tool{{display:flex;flex-direction:column;gap:6px;padding:22px;border-radius:var(--r);background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--ink);transition:border-color .15s,transform .15s}}
.tool:hover{{border-color:var(--navy);transform:translateY(-2px)}}
.tool b{{color:var(--navy);font-size:17px}}.tool span{{color:var(--mute);font-size:15px}}
.tool em{{font-style:normal;color:var(--green-d);font-weight:700;font-size:15px;margin-top:auto}}
@media(max-width:900px){{.tools{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:520px){{.tools{{grid-template-columns:minmax(0,1fr)}}}}
/* faq */
.faq{{max-width:820px;margin:28px auto 0}}
details{{border-bottom:1px solid var(--line)}}
summary{{cursor:pointer;list-style:none;padding:18px 40px 18px 0;font-weight:600;font-size:17px;color:var(--navy);position:relative}}
summary::-webkit-details-marker{{display:none}}
summary::after{{content:"+";position:absolute;right:6px;top:12px;font-size:28px;font-weight:400;color:var(--green-d)}}
details[open] summary::after{{content:"–"}}
details div{{padding:0 0 18px;color:var(--mute)}}
details ul{{margin:.3em 0 .6em;padding-left:1.2em}}
/* final */
.final{{background:var(--navy);color:#fff;text-align:center}}
.final h2{{color:#fff}}.final p{{color:#dfe5f7;max-width:56ch;margin-inline:auto}}
.final .ctas{{justify-content:center;margin-top:20px}}
footer.site{{background:var(--navy-d);color:#c9d2ee;font-size:15px;padding:36px 0 96px}}
footer.site .wrap{{display:flex;flex-wrap:wrap;gap:18px 40px;justify-content:space-between;align-items:center}}
footer.site a{{color:#fff}}
footer.site img{{height:34px;width:auto}}
/* mobile sticky bar + wa float */
.mbar{{position:fixed;left:0;right:0;bottom:0;z-index:30;display:none;gap:10px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:rgba(255,255,255,.96);box-shadow:0 -6px 20px rgba(21,33,77,.14)}}
.mbar .btn{{flex:1;min-height:48px;padding:0 12px}}
.mbar .btn-wa{{flex:0 0 52px;background:#25d366;color:#fff;padding:0}}
.waf{{position:fixed;right:20px;bottom:22px;z-index:30;width:58px;height:58px;border-radius:50%;background:#25d366;color:#fff;display:grid;place-items:center;box-shadow:0 8px 22px rgba(0,0,0,.22)}}
.waf svg{{width:32px;height:32px}}
@media(max-width:700px){{.mbar{{display:flex}}.waf{{display:none}}}}
@media(prefers-reduced-motion:reduce){{*{{scroll-behavior:auto!important;transition:none!important}}}}
</style>
</head>
<body>

<div class="promo"><b>Sorteo beca 100%:</b> agenda tu entrevista antes del 10 de enero de 2027 y participa por un curso presencial 2027 gratis. <a href="{BASES}">Ver bases</a></div>

<header class="nav">
  <div class="wrap">
    <a class="brand" href="#inicio" aria-label="Preuniversitario Monte Claro, inicio"><img src="{LOGO}" alt="Preuniversitario Monte Claro" width="320" height="76"></a>
    <nav id="menu-secciones" aria-label="Secciones">
      <a href="#metodo">Metodología</a><a href="#simulador">Simulador</a><a href="#plan">Precios</a><a href="#profesores">Profesores</a><a href="#testimonios">Testimonios</a><a href="#faq">Preguntas</a><a class="solo-menu" href="{AULA}">Ingresar al aula</a>
    </nav>
    <a class="aula" href="{AULA}">Ingresar al aula</a>
    <a class="btn btn-green" href="{CAL}">Agenda tu entrevista</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu-secciones"><span aria-hidden="true"></span>Menú</button>
  </div>
</header>

<main id="inicio">
<section class="hero">
  <picture>
    <img src="{HERO_L}" srcset="{HERO_S} 900w, {HERO_L} 1600w, {HERO_XL} 2400w" sizes="100vw" alt="Alumnos del Preuniversitario Monte Claro en la sede de La Dehesa" width="1600" height="901" fetchpriority="high" decoding="async">
  </picture>
  <div class="over"><div class="wrap">
    <a class="btn btn-navy" href="{CAL}">COTIZA AQUÍ</a>
    <h1>¡Descubre tu máximo potencial!</h1>
  </div></div>
</section>

<div class="wrap">
  <div class="stats">
    <div class="stat"><b>84%</b><span>de nuestros alumnos <strong>entra a su 1ra prioridad de carrera y universidad</strong>, y el <strong>95% a su 1ra o 2da prioridad.</strong></span></div>
    <div class="stat"><b>100%</b><span>de quienes comenzaron a prepararse <strong>desde III° medio entró a su 1ra prioridad</strong>.</span></div>
    <div class="stat"><b>6 a 10</b><span>alumnos por grupo de estudio personalizado <strong>(III° y IV° medio).</strong></span></div>
    <div class="stat"><b>Top 20</b><span><strong>Nuestros profesores</strong> provienen de los <strong>20 mejores colegios</strong> según el último ranking PAES.</span></div>
  </div>
  <nav class="chips" aria-label="Ir a una sección">
    <a class="chip n" href="#personalizacion">Personalización</a>
    <a class="chip n" href="#excelencia">Excelencia Académica</a>
    <a class="chip n" href="#disciplina">Compromiso y Disciplina</a>
    <a class="chip g" href="#plan-anual">Plan Presencial Anual</a>
    <a class="chip g" href="#intensivo-1">Plan Presencial - Intensivo 1er Semestre</a>
    <a class="chip g" href="#intensivo-2">Plan Presencial - Intensivo 2do Semestre</a>
  </nav>
</div>

<section class="band" id="metodo">
  <div class="wrap">
    <div class="row" id="personalizacion">
      <div class="media"><img src="{IMG_PERS}" alt="Clase en grupo reducido con profesor en la pizarra" width="1000" height="951" loading="lazy" decoding="async"></div>
      <div>
        <div class="kicker">Preuniversitario Monte Claro</div>
        <h2>Personalización</h2>
        {ul(["6 a 10 alumnos por sala<small>Máximo de personas para aplicar la metodología</small>",
             "Chat de grupo de estudio con el profesor 24/7",
             "Seguimiento, feedback personalizado y asistencia en plataforma LMS<small>Learning Management System</small>",
             "Guías de materia y ejercitación impresas en cada clase",
             "Ensayos presenciales de manera mensual para cada asignatura"])}
      </div>
    </div>
    <div class="row flip" id="excelencia">
      <div class="media"><img src="{IMG_EXC}" alt="Alumnos estudiando en la sala" width="1000" height="856" loading="lazy" decoding="async"></div>
      <div>
        <div class="kicker">Preuniversitario Monte Claro</div>
        <h2>Excelencia académica</h2>
        {ul(["Profesores provenientes de los mejores 20 colegios del ranking PAES Admisión 2026",
             "Material de estudio de muy alta calidad elaborado exclusivamente por profesores con experiencia DEMRE",
             "84% de nuestros alumnos entraron a su primera prioridad de carrera y universidad<small>En las últimas tres generaciones</small>"])}
      </div>
    </div>
    <div class="row" id="disciplina">
      <div class="media"><img src="{IMG_DISC}" alt="Alumnos en clase" width="1000" height="884" loading="lazy" decoding="async"></div>
      <div>
        <div class="kicker">Preuniversitario Monte Claro</div>
        <h2>Compromiso y disciplina</h2>
        {ul(["Reglamento de disciplina que se entregará en la 1ra clase",
             "Puntualidad<small>Las clases comienzan en el horario establecido</small>",
             "Asistencia mínima<small>Debe ser igual o superior al 80% del total</small>",
             "Reporte a apoderados<small>O al responsable del alumno</small>",
             "Evaluaciones obligatorias<small>Herramientas de medición sobre el avance</small>"])}
      </div>
    </div>
  </div>
</section>

<section class="band soft">
  <div class="wrap center">
    <h2>Conoce Monte Claro</h2>
    <p class="lead">Mira cómo son nuestras clases y nuestra sede en La Dehesa.</p>
    <div class="video"><video controls preload="none" playsinline poster="{HERO_S}"><source src="{VIDEO}" type="video/mp4">Tu navegador no puede reproducir este video.</video></div>
  </div>
</section>

<section class="band" id="simulador">
  <div class="wrap center">
    <h2>Simulador de puntaje PAES</h2>
    <p class="lead">Elige universidad y carrera, ingresa tus puntajes y compara tu puntaje ponderado con el puntaje de corte.</p>
    <div class="sim" id="sim">
      <div class="g2">
        <div><label for="s-uni">Universidad</label><select id="s-uni"><option value="">Selecciona la universidad</option></select></div>
        <div><label for="s-car">Carrera</label><select id="s-car" disabled><option value="">Selecciona la carrera</option></select></div>
      </div>
      <div class="g3" id="s-fields"></div>
      <button type="button" class="btn btn-green go" id="s-go">Calcular</button>
      <div class="msg" id="s-msg" role="status"></div>
      <div id="s-out" hidden>
        <div class="det" id="s-det"></div>
        <div class="tot"><div><span>Puntaje ponderado</span><b id="s-pond">–</b></div><div><span>Puntaje de corte</span><b id="s-corte">–</b></div></div>
        <div class="verdict" id="s-ver"></div>
        <div class="note" id="s-note"></div>
      </div>
    </div>
    <p class="note" style="color:var(--mute);font-size:14px;margin-top:14px">Puntajes de corte y ponderaciones referenciales. Revisa siempre la información oficial de cada universidad.</p>
  </div>
</section>

<section class="band" id="plan">
  <div class="wrap">
    <div class="plan" id="plan-anual">
      <div class="txt">
        <div class="kicker" style="color:var(--green)">Planes</div>
        <h2>Plan Presencial Anual</h2>
        <p>Clases semanales teórico-prácticas de 80 minutos (110 en Ciencias) y acceso a material online en plataforma LMS.</p>
        <div class="subj"><em>Preparamos:</em><span>Matemáticas M1</span><span>Matemáticas M2</span><span>Ciencias Full</span><span>Competencia Lectora</span><span>Historia</span></div>
        <div class="packs"><div class="pack"><b>Simple</b><span>1 curso</span></div><div class="pack"><b>Doble</b><span>2 cursos</span></div><div class="pack"><b>Triple</b><span>3 cursos</span></div><div class="pack"><b>Full</b><span>4 cursos</span></div></div>
        {ul(['15% de descuento por convenio colegio', "20% de descuento por NEM igual o mayor a 6.8<small style='color:#c9d2ee'>Con certificado de notas</small>"])}
        <p class="fine">Descuentos no acumulables entre sí. Al inscribir más de un curso, el precio por curso es menor. La cotización se hace en la entrevista.</p>
        <div class="ctas" style="margin-top:22px"><a class="btn btn-green" href="{CAL}">{ICON["cal"]}Postula y cotiza aquí</a></div>
      </div>
      <div class="pic"><img src="{IMG_PLAN}" alt="Sala de clases del Plan Presencial Anual" width="1200" height="676" loading="lazy" decoding="async"></div>
    </div>
    <div class="plan" id="intensivo-1">
      <div class="txt">
        <div class="kicker" style="color:var(--green)">Planes</div>
        <h2>Plan Presencial - Intensivo 1er Semestre</h2>
        <p>Mismo programa y mismos profesores que el Plan Presencial Anual, concentrado en el primer semestre. Clases semanales teórico-prácticas de 80 minutos y acceso a material online en plataforma LMS.</p>
        <div class="subj"><em>Preparamos:</em><span>Matemáticas M1</span><span>Competencia Lectora</span></div>
        <div class="packs two"><div class="pack"><b>Simple</b><span>1 curso</span></div><div class="pack"><b>Doble</b><span>2 cursos</span></div></div>
        {ul(['Mismo programa, material y profesores del Plan Anual', 'Clases semanales de 80 minutos en cada curso'])}
        <p class="fine">La cotización se hace en la entrevista.</p>
        <div class="ctas" style="margin-top:22px"><a class="btn btn-green" href="{CAL}">{ICON["cal"]}Postula y cotiza aquí</a></div>
      </div>
      <div class="pic"><img src="{IMG_INT1}" alt="Alumnos del Preuniversitario Monte Claro" width="1200" height="676" loading="lazy" decoding="async"></div>
    </div>
    <div class="plan" id="intensivo-2">
      <div class="txt">
        <div class="kicker" style="color:var(--green)">Planes</div>
        <h2>Plan Presencial - Intensivo 2do Semestre</h2>
        <p>Mismo programa y mismos profesores que el Plan Presencial Anual, concentrado en el segundo semestre. Clases semanales teórico-prácticas de 80 minutos y acceso a material online en plataforma LMS.</p>
        <div class="subj"><em>Preparamos:</em><span>Matemáticas M1</span><span>Competencia Lectora</span></div>
        <div class="packs two"><div class="pack"><b>Simple</b><span>1 curso</span></div><div class="pack"><b>Doble</b><span>2 cursos</span></div></div>
        {ul(['Mismo programa, material y profesores del Plan Anual', 'Clases semanales de 80 minutos en cada curso'])}
        <p class="fine">La cotización se hace en la entrevista.</p>
        <div class="ctas" style="margin-top:22px"><a class="btn btn-green" href="{CAL}">{ICON["cal"]}Postula y cotiza aquí</a></div>
      </div>
      <div class="pic"><img src="{IMG_INT2}" alt="Alumnos del Preuniversitario Monte Claro" width="1200" height="676" loading="lazy" decoding="async"></div>
    </div>
    <div class="facts">
      <div class="fact"><b>Cursos</b><span>Matemáticas 1 y 2, Competencia Lectora, Ciencias e Historia. Pack Full Científico o Humanista.</span></div>
      <div class="fact"><b>Horarios</b><span>Clases de todas las asignaturas de lunes a jueves desde las 17:00 hrs.</span></div>
      <div class="fact"><b>Inicio de clases</b><span>Lunes 29 de marzo de 2027, en Av. La Dehesa 1822, Local 203.</span></div>
    </div>
  </div>
</section>

<section class="band soft" id="profesores">
  <div class="wrap center">
    <h2>Nuestros profesores</h2>
    <p class="lead">Profesores que hacen clases en los mejores colegios del ranking PAES.</p>
    <ul class="profes">
{profe_html()}
    </ul>
  </div>
</section>

<section class="band" id="testimonios">
  <div class="wrap">
    <div style="display:flex;flex-wrap:wrap;gap:16px;align-items:flex-end;justify-content:space-between">
      <div><h2 style="margin:0">Lo que dicen nuestros alumnos</h2></div>
      <div class="arrows"><button type="button" data-dir="-1" aria-label="Testimonio anterior">←</button><button type="button" data-dir="1" aria-label="Testimonio siguiente">→</button></div>
    </div>
    <div class="slider">
      <ul class="track" id="track" tabindex="0" aria-label="Testimonios de alumnos">
{testi_html()}
      </ul>
    </div>
  </div>
</section>

<section class="band soft" id="convenios">
  <div class="wrap center">
    <h2>Colegios con convenio</h2>
    <p class="lead">Los alumnos de colegios con convenio tienen un 15% de descuento.</p>
    <ul class="logos">
{logos_html()}
    </ul>
  </div>
</section>

<section class="band" id="recursos">
  <div class="wrap">
    <h2>Herramientas para tu postulación</h2>
    <div class="tools">
      <a class="tool" href="#simulador"><b>Simulador de puntaje PAES</b><span>Calcula tu puntaje ponderado por universidad y carrera.</span><em>Simular →</em></a>
      <a class="tool" href="https://demre.cl/la-prueba/pruebas-y-temarios/presentacion-pruebas-temarios-paes-regular-p2025"><b>Temarios DEMRE</b><span>Busca los temarios de cada prueba.</span><em>Revisar temarios →</em></a>
      <a class="tool" href="https://drive.google.com/file/d/1OWIZCKslp_ypxWh6E554T9p8x0Yf5K5y/view"><b>Requisitos y ponderaciones</b><span>Revisa los requisitos y ponderaciones de tu carrera.</span><em>Revisar carreras →</em></a>
      <a class="tool" href="{CAL}"><b>¿Tienes dudas?</b><span>En la entrevista te orientamos y cotizamos según tu caso.</span><em>Agendar entrevista →</em></a>
    </div>
  </div>
</section>

<section class="band soft" id="faq">
  <div class="wrap">
    <h2 class="center">Preguntas frecuentes</h2>
    <div class="faq">
{faq_html()}
    </div>
  </div>
</section>

<section class="band final">
  <div class="wrap">
    <h2>Agenda tu entrevista</h2>
    <p>En la entrevista conocemos al alumno, resolvemos dudas y hacemos la cotización con los descuentos que apliquen. Además, participas en el sorteo de una beca 100% para un curso presencial 2027.</p>
    <div class="ctas">
      <a class="btn btn-green" href="{CAL}">{ICON["cal"]}Agenda tu entrevista</a>
      <a class="btn btn-ghost" href="{WA}">{ICON["wa"]}WhatsApp {WA_TXT}</a>
    </div>
  </div>
</section>
</main>

<footer class="site">
  <div class="wrap">
    <img src="{LOGO}" alt="Preuniversitario Monte Claro" width="143" height="34" loading="lazy">
    <div>Av. La Dehesa 1822, Local 203, Lo Barnechea<br>WhatsApp: <a href="{WA}">{WA_TXT}</a></div>
    <div><a href="{AULA}">Ingresar al aula virtual</a><br><a href="{BASES}">Bases del sorteo 2027</a></div>
    <div>© 2026 Preuniversitario Monte Claro</div>
  </div>
</footer>

<a class="waf" href="{WA}" aria-label="Escríbenos por WhatsApp">{ICON["wa"]}</a>
<div class="mbar">
  <a class="btn btn-green" href="{CAL}">{ICON["cal"]}Agenda tu entrevista</a>
  <a class="btn btn-wa" href="{WA}" aria-label="WhatsApp">{ICON["wa"]}</a>
</div>

<script id="sim-data" type="application/json">{SIM_JSON}</script>
<script>
{{
  const S = JSON.parse(document.getElementById('sim-data').textContent);
  const F = [['nem','NEM'],['ranking','Ranking'],['lenguaje','Competencia Lectora'],['m1','Matemáticas M1'],['m2','Matemáticas M2'],['ciencias','Ciencias'],['historia','Historia'],['hoc','Historia o Ciencias']];
  const $ = id => document.getElementById(id);
  const uni = $('s-uni'), car = $('s-car'), box = $('s-fields'), msg = $('s-msg'), out = $('s-out');
  const esc = v => String(v).replace(/[&<>"']/g, c => ({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}})[c]);
  const fmt = n => n.toLocaleString('es-CL', {{minimumFractionDigits:2, maximumFractionDigits:2}});
  uni.innerHTML += S.u.map((u, i) => '<option value="' + i + '">' + esc(u) + '</option>').join('');
  box.innerHTML = F.map(([k, l]) => '<div class="hide" data-k="' + k + '"><label for="s-' + k + '">' + l + '</label><input id="s-' + k + '" type="number" inputmode="decimal" min="100" max="1000" step="any" placeholder="100 a 1000"></div>').join('');
  const row = () => uni.value === '' || car.value === '' ? null : S.d[+uni.value][+car.value];
  uni.addEventListener('change', () => {{
    car.innerHTML = '<option value="">Selecciona la carrera</option>' + (uni.value === '' ? '' : S.d[+uni.value].map((c, i) => '<option value="' + i + '">' + esc(c[0]) + '</option>').join(''));
    car.disabled = uni.value === '';
    car.dispatchEvent(new Event('change'));
  }});
  car.addEventListener('change', () => {{
    const r = row();
    box.querySelectorAll('[data-k]').forEach((d, i) => d.classList.toggle('hide', !r || !(parseFloat(r[i + 2]) > 0)));
    out.hidden = true; msg.textContent = '';
  }});
  $('s-go').addEventListener('click', () => {{
    const r = row();
    if (!r) {{ msg.textContent = 'Selecciona una universidad y una carrera.'; out.hidden = true; return; }}
    let total = 0, wsum = 0, det = '', bad = false;
    F.forEach(([k, l], i) => {{
      const w = parseFloat(r[i + 2]);
      if (!(w > 0)) return;
      const v = parseFloat($('s-' + k).value.replace(',', '.'));
      if (!(v >= 100 && v <= 1000)) bad = true;
      total += (v || 0) * w / 100; wsum += w;
      det += '<div><b>' + l + '</b>Ponderación: ' + w + '%<br>Puntaje: ' + (isNaN(v) ? '–' : esc(v)) + '</div>';
    }});
    if (bad) {{ msg.textContent = 'Ingresa todos los puntajes entre 100 y 1000.'; out.hidden = true; return; }}
    msg.textContent = '';
    $('s-det').innerHTML = det;
    $('s-pond').textContent = fmt(total);
    const corte = parseFloat(r[1]);
    $('s-corte').textContent = isNaN(corte) ? 'Sin información' : fmt(corte);
    $('s-ver').textContent = isNaN(corte) ? '' : (total >= corte ? '¡Superas el puntaje de corte por ' + fmt(total - corte) + ' puntos!' : 'Te faltan ' + fmt(corte - total) + ' puntos para alcanzar el puntaje de corte.');
    $('s-note').textContent = wsum < 99.5 ? 'Esta carrera considera además pruebas especiales u otros requisitos (' + Math.round(100 - wsum) + '%) que no se incluyen en este cálculo.' : '';
    out.hidden = false;
  }});
}}
{{
  const hd = document.querySelector('header.nav');
  const mb = document.querySelector('.menu-btn'), mn = document.getElementById('menu-secciones');
  mb.addEventListener('click', () => {{ const a = mn.classList.toggle('open'); mb.setAttribute('aria-expanded', a); }});
  mn.addEventListener('click', e => {{ if (e.target.closest('a')) {{ mn.classList.remove('open'); mb.setAttribute('aria-expanded', false); }} }});
  const onS = () => hd.classList.toggle('small', window.scrollY > 40);
  addEventListener('scroll', onS, {{passive: true}}); onS();
}}
{{
  const t = document.getElementById('track');
  document.querySelectorAll('.arrows button').forEach(b => b.addEventListener('click', () => {{
    const card = t.querySelector('.testi');
    const step = card ? card.getBoundingClientRect().width + 18 : 320;
    t.scrollBy({{left: step * Number(b.dataset.dir), behavior: 'smooth'}});
  }}));
  t.addEventListener('keydown', ev => {{
    if (ev.key === 'ArrowRight' || ev.key === 'ArrowLeft') {{
      ev.preventDefault();
      document.querySelector('.arrows button[data-dir="' + (ev.key === 'ArrowRight' ? 1 : -1) + '"]').click();
    }}
  }});
}}
</script>
</body>
</html>
"""

(OUT / "index.html").write_text(PAGE, encoding="utf-8")
(OUT / "marca.css").write_text((pathlib.Path(__file__).parent / "marca.css").read_text(encoding="utf-8"), encoding="utf-8")

preview = PAGE
for local, src in sorted(IMGS.items(), key=lambda kv: -len(kv[0])):
    preview = preview.replace('"img/' + local + '"', '"' + src + '"').replace("img/" + local + " ", src + " ")
(OUT / "preview.html").write_text(preview, encoding="utf-8")
# Por ahora las imágenes se sirven desde el sitio actual (Moodle). Para usar una carpeta img/ propia,
# ejecutar descargar-imagenes.sh y cambiar IMAGENES_LOCALES a True.
IMAGENES_LOCALES = True
if not IMAGENES_LOCALES:
    (OUT / "index.html").write_text(preview, encoding="utf-8")

sh = ["#!/usr/bin/env bash", "# Cloudflare Pages ejecuta este script en cada publicación (comando de compilación):", "# descarga las imágenes desde Moodle a la carpeta img/ y Cloudflare las sirve desde ahí.", "# Si Moodle cambia de dirección, basta con cambiar ORIGEN.", "set -euo pipefail", 'cd "$(dirname "$0")"', 'ORIGEN="${ORIGEN:-https://aula.preumonteclaro.cl}"', "mkdir -p img"]
for local, src in IMGS.items():
    rel = src.replace(SITE, "")
    sh.append(f'curl -fsSL --retry 3 -o "img/{local}" "$ORIGEN{rel}" || echo "AVISO: no se pudo descargar {local}"')
sh.append('N=$(ls img | wc -l); echo "Listo: $N imágenes descargadas en img/"')
sh.append(f'if [ "$N" -lt {len(IMGS)-5} ]; then echo "ERROR: faltan demasiadas imágenes; no se publica"; exit 1; fi')
(OUT / "descargar-imagenes.sh").write_text("\n".join(sh) + "\n", encoding="utf-8")
(OUT / "imagenes.json").write_text(json.dumps(IMGS, ensure_ascii=False, indent=1), encoding="utf-8")
print("imagenes:", len(IMGS), "html KB:", round(len(PAGE.encode()) / 1024, 1))
