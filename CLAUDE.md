# SagaLab

Sitio estático de Saga Labs en aisagalab.com (GitHub Pages, dominio en CNAME): home, landings de cada app, blog de comparativas en varios idiomas, políticas y soporte.

## Mapa
```
*.html (raíz)       Home, FAQ, privacy, terms, support y páginas largas por app (pinku.html, keeper.html...)
apps/<app>.html     Landings mínimas por app (las genera build_app_landings.py)
blog/<lang>/        Artículos HTML por idioma; raíz de blog/ = inglés
i18n/<lang>/        JSON con el <main> traducido de cada artículo (lo pinta build_i18n.py)
<app>/              Carpeta por app (dora, pinku, drop, brainy, crypton...) con sus páginas y recursos
posts*.py guides*.py models_*.py oct19_*.py  Contenido fuente de los artículos del blog
privacy_*.py        Fuente de las políticas de privacidad por idioma
apps.json           Lista de apps de Saga ("More by Saga"), la lee el código de las apps
config/rating.json  Configuración de valoraciones
data/               Datos de apoyo (modelos, versículos)
images/ logos/ fonts/  Recursos estáticos
tools/              check_blog_rules.py
.well-known/        apple-app-site-association y assetlinks.json (enlaces universales)
```

## Comandos
- Blog: `python3 build_blog.py` (genera páginas desde posts.py; navbar y footer salen de faq.html).
- Traducciones: `python3 build_i18n.py`.
- Landings de app: `python3 build_app_landings.py`.
- Control de reglas del blog: `python3 tools/check_blog_rules.py` (sale con código 1 si hay incumplimientos).
- Imágenes WebP (requiere Pillow): `python3 convert_images.py`; `optimize_all.py`.
- Sin package.json, Makefile, CI ni tests automáticos. Sin lint.

## Convenciones
- HTML estático escrito a mano; no se edita a mano lo que generan los build_*.py (se cambia la fuente .py y se regenera).
- Reglas del blog (las comprueba check_blog_rules.py): sin rayas largas, sin valoraciones numéricas de App Store, Dora nunca como gratis ni con créditos, nuestras apps no van en la posición 1 de listas.
- Enlaces a la App Store con `ct=` distinto por página (`ct.py`, máximo 40 caracteres).
- Artículos nuevos: fuente en un `posts_<fecha>.py` o `guides_<fecha>.py`, salida en `blog/`; traducciones en `i18n/<lang>/<slug>.json`.
- Jekyll ignora carpetas con punto; `_config.yml` incluye `.well-known`.
- Antes de editar, `git fetch` y comparar HEAD con origin/main: otras sesiones y personas publican directamente en main y un clon viejo rechaza el push (24 nov 2026, el clon iba ~150 commits por detrás; Mac 2).
- Verificaciones de buscadores (`BingSiteAuth.xml`, `google*.html`, `*.txt` de hash) en la raíz.

## No tocar
- `CNAME`, `.well-known/`, `BingSiteAuth.xml`, `google*.html`, `786acf...txt`, `06a08a...txt`: verificación de dominio y enlaces universales.
- `sitemap.xml`, `robots.txt`, `llms.txt`: ajustar solo junto con el contenido que cambian.
- `blog/**` y `apps/*.html` generados: no editar sin regenerar.
- `.claude/skills/`: skills de terceros.
