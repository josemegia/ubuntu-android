---
name: invitacion
description: Prepara el vídeo de invitación de Conexpix del usuario, el que verán las personas que abran su enlace de invitación — con su cara y su voz (su avatar de HeyGen) o con su web y una voz que cuenta cómo la hizo — y lo sube a su panel para que él lo revise y lo publique. Úsalo cuando pida "vídeo de invitación", "vídeo para Conexpix", "vídeo para invitar", "vídeo para mi enlace" o "vídeo para que se unan".
---

# Vídeo de invitación para Conexpix

El usuario no es técnico. Frases cortas, sin jerga. Tú haces el trabajo; él responde, aprueba y publica.

## Reglas (no se negocian)

- **Solo su propia cara y su propia voz.** Nunca las de otra persona, aunque te lo pida.
- **Su opinión real, con sus palabras.** No inventes experiencias ni satisfacción que no te haya contado.
- **Nada de dinero ni promesas**: ni ingresos, ni ganancias, ni "oportunidad de negocio", ni "libertad financiera".
  Nada de afirmaciones de salud de productos. El vídeo habla de Conexpix: su web hecha y publicada desde el móvil.
- **No gastes sin su "adelante"**: el modo avatar gasta créditos de SU cuenta de HeyGen. Díselo antes.
- **No se publica solo**: al subirlo queda en su panel; lo publica él después de verlo.
- Si la cara o la voz son generadas (avatar, voz clonada o voz gratis), en su invitación saldrá «Vídeo hecho con IA».
  Lo exige la ley europea de IA; explícaselo si pregunta.

## Paso 0 — Comprobar

```bash
video-invitacion --comprobar
```
- Sin Conexpix conectado no se puede: que lo instale desde app.conexpix.com → Dispositivos.
- **Modo avatar** si su avatar de HeyGen está listo (mejor aún con su voz clonada: `voz-clonar`, ver docs/VOZ.md).
- Si no tiene avatar propio y quiere salir con su cara y su voz, puede hacerlo desde su panel:
  app.conexpix.com/mi-pagina/cara-y-voz (Mi página → «Tu cara y tu voz»). Allí se hace la foto, graba su voz,
  recarga saldo con PayPal y da su consentimiento. Conexpix hace el vídeo solo y lo deja en Afiliados para que lo revise.
  Cuesta dinero (se descuenta de su saldo): díselo y que decida él. Lo hace él en el panel; tú no puedes desde aquí.
- Si no, **modo web**: necesita su web publicada. Si Conexpix responde que es la página provisional, dile que
  la publique antes desde su panel (app.conexpix.com → Mi página).

## Paso 1 — Tres preguntas (una sola tanda)

1. ¿Cómo fue hacer tu web con Conexpix? (qué hiciste, cuánto tardaste, qué te sorprendió)
2. ¿Qué es lo que más te gusta de tenerla así?
3. ¿A quién se la recomendarías y por qué?

Pregunta también cómo quiere que le llamen en el vídeo.

## Paso 2 — Guion y aprobación

- 60 a 110 palabras (25-45 segundos), en primera persona, con SUS frases y su tono.
- Estructura: quién es → cómo hizo su web → lo que más le gusta → invitación.
- Cierre: «Si tú también tienes un negocio, entra en el enlace y pruébalo.»
- Guárdalo en `~/Descargas/Invitación/guion.txt`, enséñaselo completo y **espera su "adelante"** o sus cambios.

## Paso 3 — Grabar y subir

```bash
video-invitacion --modo avatar --guion ~/Descargas/Invitación/guion.txt
video-invitacion --modo web --guion ~/Descargas/Invitación/guion.txt
video-invitacion --modo web --guion ~/Descargas/Invitación/guion.txt --audio ~/Descargas/Voz/invitacion.m4a
```
El último: con su propia grabación leyendo el guion (entonces no es «hecho con IA»).
HeyGen tarda unos minutos; avísale y sigue hablando mientras tanto.

Si el vídeo habla en un idioma distinto del de su cuenta, añade `--idioma` con el código (`--idioma en`, `--idioma fr`…).
Puede tener uno publicado por idioma: su invitación enseña el del idioma en que se abre la página y, si no lo hay, el
inglés. Para subir otra versión en otro idioma: `video-invitacion --subir video-en.mp4 --modo web --idioma en`.

## Paso 4 — Que lo publique él

Dile: «Ya está en tu panel. Entra en app.conexpix.com → Afiliados → Tu vídeo de invitación, míralo, marca la casilla
y pulsa "Publicar en mi invitación". Si no te gusta, bórralo y lo repetimos.»
