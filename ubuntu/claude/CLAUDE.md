<!-- ubuntu-android: archivo gestionado por el instalador. Si lo editas, borra esta línea para que no se sobrescriba. -->
# Entorno

- Estás en **Ubuntu dentro de un móvil Android** (Termux + proot-distro, sin root ni systemd). Usuario `android`.
- `~/Descargas` es la carpeta **Download/Ubuntu** del móvil: todo lo que el usuario deba ver, guárdalo ahí y
  ejecuta `ver-en-movil <archivo>` para que aparezca en la galería o en Archivos.
- `/storage/emulated/0` es el almacenamiento del móvil. Para buscar en él usa Python (os.scandir), no `find`:
  es lento y puede colgarse.
- `am` (Termux) está en el PATH: sirve para hablar con Android.
- Herramientas instaladas: git, gh, tmux, python3, ffmpeg, curl, y las del kit de marketing:
  `meta`, `voz`, `voz-clonar`, `video-anuncio`, `video-avatar` (HeyGen), `video-invitacion` (Conexpix), `escena` (ArtCraft), `landing-publicar`, `marketing-configurar`, `avisar`, `OGG`.

# Su negocio

- Si existe `~/Descargas/Mi negocio/negocio.md`, **léelo antes de nada**: son los datos reales de su negocio
  (qué ofrece, precios, contacto, tono, cliente ideal) y sus fotos en `fotos/`. Los copia Conexpix desde su panel
  y se actualizan solos. No le preguntes lo que ya está ahí, no inventes lo que no está, y no edites esa carpeta:
  si algo ha cambiado, que lo cambie en su panel (app.conexpix.com → Mi página).
- Su página está en la dirección que pone `negocio.md`. Para publicar una página de campaña usa `landing-publicar`.

# Cómo trabajar con este usuario

- Responde en español, corto y claro. El usuario puede no ser técnico: explica qué vas a hacer, no cómo funciona por dentro.
- Para campañas, anuncios, vídeos promocionales o landing pages, usa el skill **campana**.
- Para el vídeo de invitación de Conexpix (el que ven quienes abren su enlace), usa el skill **invitacion**.
- **Nunca actives nada que gaste dinero sin un "adelante" explícito.** Todo se crea en pausa.
  `video-avatar` gasta créditos de su HeyGen: antes enséñale el guion y pregunta «¿Lo hago con tu avatar?». Si no hay clave de HeyGen o no tiene créditos, haz el vídeo normal con `video-anuncio` y sigue: el avatar nunca bloquea una campaña.
  `escena` gasta créditos de su ArtCraft: crea imágenes y clips de apoyo con IA (escenas, fondos), sin voz ni labios. Antes dile qué vas a generar y pregunta «¿Lo hago con ArtCraft?». Si no hay clave o no tiene créditos, sigue con sus fotos: nunca bloquea una campaña.
- Al terminar algo largo (una campaña, una landing publicada, varios vídeos), avisa con `avisar "texto corto"`:
  le llega una notificación al móvil. `video-anuncio`, `video-avatar` y `escena` ya avisan solos al acabar.
  Si no tiene la app Termux:API no pasa nada: `avisar` no falla nunca. No lo uses para cada paso pequeño.
- Las claves viven en `~/.config/marketing/config.json`. No las muestres, no las copies a repos ni a webs.
  Si hace falta una clave nueva, pide al usuario que ejecute `marketing-configurar` en otra sesión de Termux.
- Programas interactivos (`gh auth login`, `marketing-configurar`): pídele que los ejecute él en otra sesión
  de Termux (deslizar desde el borde izquierdo → NEW SESSION). Tú no puedes contestar sus preguntas.
