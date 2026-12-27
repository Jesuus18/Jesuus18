"""Genera las insignias del README en assets/insignias. Uso: python assets/insignias.py

Los logotipos vienen de Simple Icons (CC0). Para añadir una tecnología basta con sumar una línea a INSIGNIAS.
"""
import re
from pathlib import Path
from urllib.request import Request, urlopen

from PIL import ImageFont  # el ancho del texto se mide con Segoe UI, así que se ejecuta en Windows

ICONOS = "https://cdn.jsdelivr.net/npm/simple-icons@16.42.0/icons/{}.svg"
SALIDA = Path(__file__).parent / "insignias"
FUENTE = '-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif'

# grupo: (relleno, borde, alto, tamaño del texto, margen lateral)
ESTILOS = {
    "enlace": ("#1E3A8A", "#1E3A8A", 32, 14, 13),
    "proyecto": ("#1E3A8A", "#1E3A8A", 28, 13, 10),
    "ia": ("#0E7490", "#0E7490", 28, 13, 10),
    "formacion": ("#0F172A", "#4A669E", 28, 13, 10),
}

# (archivo, texto, grupo, logotipo de Simple Icons o None si la marca no lo publica ahí)
INSIGNIAS = [
    ("portfolio", "Portfolio", "enlace", None),
    ("linkedin", "LinkedIn", "enlace", None),
    ("cv", "CV", "enlace", None),
    ("correo", "Correo", "enlace", None),
    ("typescript", "TypeScript", "proyecto", "typescript"),
    ("javascript", "JavaScript", "proyecto", "javascript"),
    ("react", "React", "proyecto", "react"),
    ("nextjs", "Next.js", "proyecto", "nextdotjs"),
    ("nodejs", "Node.js", "proyecto", "nodedotjs"),
    ("postgresql", "PostgreSQL", "proyecto", "postgresql"),
    ("supabase", "Supabase", "proyecto", "supabase"),
    ("vercel", "Vercel", "proyecto", "vercel"),
    ("linux", "Linux", "proyecto", "linux"),
    ("ia-generativa", "IA generativa", "ia", None),
    ("llm", "LLM", "ia", None),
    ("agentes-de-ia", "Agentes de IA", "ia", None),
    ("hermes-agent", "Hermes Agent", "ia", None),
    ("claude", "Claude", "ia", "claude"),
    ("gemini", "Gemini", "ia", "googlegemini"),
    ("openai", "OpenAI", "ia", None),
    ("python", "Python", "formacion", "python"),
    ("sql", "SQL", "formacion", None),
    ("azure", "Microsoft Azure", "formacion", None),
    ("databricks", "Databricks", "formacion", "databricks"),
    ("scala", "Scala", "formacion", "scala"),
    ("tensorflow", "TensorFlow", "formacion", "tensorflow"),
]


def trazo(logotipo: str) -> str:
    with urlopen(Request(ICONOS.format(logotipo), headers={"User-Agent": "insignias"}), timeout=20) as r:
        return re.search(r' d="([^"]+)"', r.read().decode("utf-8")).group(1)


def insignia(texto: str, grupo: str, logotipo: str | None) -> str:
    relleno, borde, alto, cuerpo, margen = ESTILOS[grupo]
    ancho_texto = round(ImageFont.truetype("seguisb.ttf", 100).getlength(texto) * cuerpo / 100, 1)
    x = margen + (21 if logotipo else 0)
    ancho = round(x + ancho_texto + margen)
    icono = f'<path fill="#fff" transform="translate({margen} {(alto - 14) / 2}) scale(.5833)" d="{trazo(logotipo)}"/>' if logotipo else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{ancho}" height="{alto}" viewBox="0 0 {ancho} {alto}">'
        f'<rect x=".5" y=".5" width="{ancho - 1}" height="{alto - 1}" rx="4" fill="{relleno}" stroke="{borde}"/>{icono}'
        f"<text x=\"{x}\" y=\"{alto / 2 + cuerpo * .35:.1f}\" textLength=\"{ancho_texto}\" lengthAdjust=\"spacingAndGlyphs\" "
        f"fill=\"#fff\" font-size=\"{cuerpo}\" font-weight=\"600\" font-family='{FUENTE}'>{texto}</text></svg>\n"
    )


if __name__ == "__main__":
    SALIDA.mkdir(exist_ok=True)
    for archivo, texto, grupo, logotipo in INSIGNIAS:
        (SALIDA / f"{archivo}.svg").write_text(insignia(texto, grupo, logotipo), encoding="utf-8", newline="\n")
    print(len(INSIGNIAS), "insignias en", SALIDA)
