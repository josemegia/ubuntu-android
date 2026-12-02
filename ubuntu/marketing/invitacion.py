#!/usr/bin/env python3
"""Vídeo de invitación para Conexpix: lo verán quienes abran tu enlace de invitación.
Lo sube a Conexpix y queda en tu panel (Afiliados → Tu vídeo de invitación) para que lo veas y lo publiques tú.
No se publica solo.

  video-invitacion --comprobar                              qué hay listo (Conexpix, tu avatar de HeyGen)
  video-invitacion --modo avatar --guion guion.txt          tu avatar de HeyGen diciendo el guion (con tu voz)
  video-invitacion --modo web --guion guion.txt             fotos de tu web + voz (tu voz clonada o una gratis)
  video-invitacion --modo web --guion guion.txt --audio mi-grabacion.m4a    con tu propia grabación como voz
  video-invitacion --subir video.mp4 --modo avatar          subir un vídeo que ya tienes hecho
  video-invitacion --subir video-en.mp4 --modo web --idioma en      el mismo vídeo en otro idioma
  video-invitacion --subir limpio.mp4 --modo base --idioma es       versión sin rótulos ni subtítulos, solo para doblar

El guion lo escribe tu asistente con tus palabras y tú lo apruebas antes. Entre 3 segundos y 2 minutos.
Si la cara o la voz son generadas (avatar, voz clonada o voz gratis), en tu invitación sale «Vídeo hecho con IA».
--idioma es el idioma en que habla el vídeo (es, en, fr…; por defecto, el de tu cuenta). Puedes tener uno publicado
por idioma: tu invitación enseña el del idioma en que se abre la página y, si no lo hay, el inglés.
--modo base sube una versión limpia (sin texto en pantalla): no sale en la invitación; Conexpix la usa para doblar
tu vídeo a otros idiomas, así no se oye un idioma y se lee otro.
"""
import argparse
import io
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile

APP = os.environ.get("CONEXPIX_APP", "https://app.conexpix.com").rstrip("/")
TOKEN = pathlib.Path.home() / ".conexpix" / "token"
MAX_BYTES = 23 * 1024 * 1024   # Conexpix acepta hasta 24 MB


def fallo(msg):
    sys.exit("✗ " + msg)


def token():
    if not TOKEN.is_file() or not TOKEN.read_text().strip():
        fallo("Este móvil no está conectado a Conexpix (falta ~/.conexpix/token). Instálalo desde tu panel: app.conexpix.com → Dispositivos.")
    return TOKEN.read_text().strip()


def pedir(ruta):
    req = urllib.request.Request(APP + ruta, headers={"Authorization": "Bearer " + token(), "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        try:
            mensaje = json.loads(e.read().decode()).get("message")
        except Exception:
            mensaje = None
        fallo(mensaje or f"Conexpix respondió {e.code}.")
    except urllib.error.URLError as e:
        fallo(f"No hay conexión con Conexpix ({e.reason}).")


def comprimir(origen, destino):
    """720 píxeles de ancho como mucho y sonido AAC: el vídeo cabe de sobra y se ve bien en el móvil."""
    for crf in ("26", "31"):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(origen), "-vf", "scale='min(720,iw)':-2",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", crf, "-pix_fmt", "yuv420p",
                        "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(destino)], check=True)
        if destino.stat().st_size <= MAX_BYTES:
            return destino
    fallo("El vídeo sigue pasando de 23 MB: hazlo más corto (máximo 2 minutos).")


def subir(video, modo, ia, guion, idioma=None):
    datos = ["-F", f"video=@{video};type=video/mp4", "-F", f"kind={modo}", "-F", f"ai={'1' if ia else '0'}"]
    if guion:
        datos += ["-F", f"script=<{guion}"]
    if idioma:
        datos += ["--form-string", f"locale={idioma}"]   # texto tal cual: nunca se lee como fichero
    r = subprocess.run(["curl", "-sS", "--max-time", "900", "-H", "Authorization: Bearer " + token(), "-H", "Accept: application/json",
                        *datos, APP + "/api/v1/device/video"], capture_output=True, text=True)
    try:
        respuesta = json.loads(r.stdout or "{}")
    except json.JSONDecodeError:
        respuesta = {}
    if r.returncode != 0 or not respuesta.get("ok"):
        fallo(respuesta.get("message") or (r.stderr.strip() or "Conexpix no aceptó el vídeo."))
    print("✓ " + respuesta["message"])
    if shutil.which("avisar"):
        aviso = (["Versión para traducir subida", "Conexpix la usará para doblar tu vídeo a otros idiomas. No sale en tu invitación."]
                 if modo == "base" else ["Vídeo de invitación subido", "Revísalo en Conexpix → Afiliados y publícalo si te gusta."])
        subprocess.run(["avisar", *aviso], check=False)


def comprobar():
    print("Conexpix:", "conectado" if TOKEN.is_file() and TOKEN.read_text().strip() else "NO conectado (app.conexpix.com → Dispositivos)")
    avatar = shutil.which("video-avatar") and subprocess.run(["video-avatar", "--comprobar"], capture_output=True).returncode == 0
    print("Avatar de HeyGen (modo avatar):", "listo" if avatar else "no configurado → modo web (marketing-configurar para añadirlo)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--comprobar", action="store_true")
    ap.add_argument("--modo", choices=["avatar", "web", "base"])
    ap.add_argument("--guion", help="archivo .txt con el guion aprobado")
    ap.add_argument("--audio", help="modo web: tu propia grabación como voz (entonces no es «hecho con IA»)")
    ap.add_argument("--subir", help="subir este vídeo ya hecho")
    ap.add_argument("--sin-ia", action="store_true", help="con --subir: cara y voz reales, sin nada generado")
    ap.add_argument("--idioma", help="idioma en que habla el vídeo: es, en, fr… (por defecto, el de tu cuenta de Conexpix)")
    a = ap.parse_args()
    if a.idioma and not a.idioma.isalpha():
        ap.error("--idioma va con el código del idioma: es, en, fr…")

    if a.comprobar:
        return comprobar()
    if not a.modo:
        ap.error("falta --modo avatar o --modo web")
    if a.modo == "base" and not a.subir:
        ap.error("--modo base sube un vídeo ya hecho: añade --subir video.mp4")
    guion = pathlib.Path(a.guion).expanduser() if a.guion else None
    if guion and not guion.is_file():
        fallo(f"No encuentro el guion: {guion}")
    token()

    with tempfile.TemporaryDirectory(prefix="invitacion-") as tmp:
        tmp = pathlib.Path(tmp)
        if a.subir:
            bruto, ia = pathlib.Path(a.subir).expanduser(), not a.sin_ia
            if not bruto.is_file():
                fallo(f"No encuentro el vídeo: {bruto}")
        elif a.modo == "avatar":
            if not guion:
                fallo("Falta --guion.")
            bruto, ia = tmp / "avatar.mp4", True
            print("Preparando tu avatar en HeyGen (tarda unos minutos)…")
            subprocess.run(["video-avatar", "--guion", str(guion), "--subtitulos", "--salida", str(bruto)], check=True)
        else:
            if not guion:
                fallo("Falta --guion.")
            print("Pidiendo a Conexpix las fotos de tu web…")
            with zipfile.ZipFile(io.BytesIO(pedir("/api/v1/device/video/web"))) as z:
                z.extractall(tmp / "web")
            bruto, ia = tmp / "web.mp4", not a.audio
            orden = ["video-anuncio", "--guion", str(guion), "--fotos", str(tmp / "web"), "--salida", str(bruto),
                     "--final", "Crea la tuya en Conexpix"]
            if a.audio:
                orden += ["--audio", str(pathlib.Path(a.audio).expanduser())]
            subprocess.run(orden, check=True)
        print("Comprimiendo y subiendo a Conexpix…")
        subir(comprimir(bruto, tmp / "invitacion.mp4"), a.modo, ia, guion, a.idioma.lower() if a.idioma else None)


if __name__ == "__main__":
    main()
