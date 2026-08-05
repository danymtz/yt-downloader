import os

import yt_dlp
from PIL import Image
from mutagen.easyid3 import EasyID3
from mutagen.id3 import APIC, ID3
from yt_dlp.utils import DownloadError

from version import __version__

print(f"yt-toolkit v{__version__} | KRV Labs")

URL = "https://www.youtube.com/watch?v=jgUQhO4l1TE"

BITRATE = "128"

TAGS = {
    "title": 'Las Mañanitas',
    "artist": "Vicente Fernández",
    "album": "Lo Mejor de la Baraja Con el Rey",
    "tracknumber": "14",
    "date": "1988",
    "genre": "Ranchera"
}

ORIGINAL_COVER = "assets/cover/z1.jpg"
PROCESSED_COVER = "assets/cover/z2.png"

ydl_opts = {
    # Intenta audio solamente; si no existe, usa el mejor formato disponible.
    "format": "bestaudio/best",

    "extractor_args": {
        "youtube": {
            "player_client": ["android", "web"]
        }
    },

    "outtmpl": "%(title).200s.%(ext)s",
    "restrictfilenames": True,

    "ffmpeg_location": (
        r"assets/ffmpeg-2026-04-30-git-cc3ca17127-essentials_build/bin"
    ),

    #"cookiefile": "assets/cookies/cookies.txt",

    "http_headers": {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0 Safari/537.36"
        )
    },

    "postprocessors": [
        {
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": BITRATE,
        }
    ],
}


def process_cover(
    input_path: str,
    output_path: str,
    size: int = 400
) -> str | None:
    """
    Redimensiona una carátula a 400x400 px utilizando
    el mismo algoritmo LANCZOS empleado por Pillow.

    Args:
        input_path: Ruta de la imagen original.
        output_path: Ruta de salida.
        size: Tamaño cuadrado deseado.

    Returns:
        Ruta de la imagen generada o None si no existe
        la imagen de entrada.
    """

    if not os.path.exists(input_path):
        print(f"[WARNING] Cover not found: {input_path}")
        return None

    img = Image.open(input_path).convert("RGB")
    img = img.resize((size, size), Image.Resampling.LANCZOS)
    img.save(output_path, format="PNG", optimize=True)

    print(f"[INFO] Cover processed: {output_path}")

    return output_path


try:
    print("[INFO] Downloading media...")

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(URL, download=True)

        filename = ydl.prepare_filename(info)
        filename = os.path.splitext(filename)[0] + ".mp3"

    print(f"[INFO] Download completed: {filename}")

except DownloadError as error:
    print(f"[ERROR] Download failed: {error}")
    raise SystemExit(1)

audio = EasyID3(filename)

for key, value in TAGS.items():
    if value.strip():
        audio[key] = value

audio.save(v2_version=3)

print("[INFO] Tags applied")

cover = process_cover(
    ORIGINAL_COVER,
    PROCESSED_COVER
)

if cover:
    audio = ID3(filename)

    audio.delall("APIC")

    with open(cover, "rb") as img:
        audio.add(
            APIC(
                encoding=3,
                mime="image/png",
                type=3,
                desc="Cover",
                data=img.read()
            )
        )

    audio.save(v2_version=3)

    print("[INFO] Cover embedded")

print(f"[SUCCESS] File generated: {filename}")