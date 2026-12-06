# Sitio web Preuniversitario Monte Claro (www.preumonteclaro.cl)

Página de ventas estática. No usa Moodle, PHP ni base de datos.

| Archivo | Qué es |
|---|---|
| `index.html` | La página (computador y celular: es una sola página adaptable). |
| `marca.css` | Colores y tipografía de la marca. **La misma hoja la usa el aula (Moodle).** |
| `img/` | Imágenes (se descargan con `descargar-imagenes.sh`). |
| `_redirects` | Lleva las rutas antiguas de Moodle (/login, /course, /my…) a aula.preumonteclaro.cl. |
| `_headers` | Caché del navegador para que la página cargue aún más rápido. |
| `fuente/` | Generador de la página (`build.py`) y datos del simulador PAES. |

## Cómo está armado
- **www.preumonteclaro.cl** → esta página (Cloudflare Pages, conectada a este repositorio).
- **preumonteclaro.cl** (sin www) → el aula en Moodle (AWS), sin cambios en el servidor.
  Los visitantes sin sesión que entren a la portada de Moodle son enviados a www.
- Las imágenes se toman del sitio actual (preumonteclaro.cl/pluginfile.php/...).
- El correo (Google Workspace) no se toca.

## Puesta en marcha (una sola vez)
1. Crear cuenta en GitHub y conectarla a Claude. Claude sube este repositorio.
2. Crear cuenta gratuita en Cloudflare → Workers & Pages → Create → Pages → conectar el repositorio
   (Build command: vacío · Output directory: `/`).
3. En el proyecto de Pages → Custom domains → agregar `www.preumonteclaro.cl`. Cloudflare indica un destino
   del tipo `nombre-proyecto.pages.dev`.
4. En AWS → Route 53 → Hosted zones → preumonteclaro.cl → editar el registro `www`:
   cambiarlo a tipo **CNAME** con valor `nombre-proyecto.pages.dev`. (No tocar los registros MX del correo.)
5. En Moodle: enviar a www a los visitantes sin sesión que lleguen a la portada, y cambiar el bloque
   PMC-MARCA del HTML adicional por `<link rel="stylesheet" href="https://www.preumonteclaro.cl/marca.css">`.

## Cómo hacer cambios después
Cada cambio que se guarde en el repositorio (en GitHub) se publica solo en 1–2 minutos.
Para cambiar colores o tipografía de **los dos sitios**: editar las variables al inicio de `marca.css`.
