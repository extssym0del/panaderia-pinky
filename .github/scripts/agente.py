"""Agente de IA: lee una solicitud del cliente (issue) y modifica los archivos del sitio."""
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request

EXTENSIONES_PERMITIDAS = {".html", ".css", ".js", ".md", ".txt"}
MODELO = (os.environ.get("GEMINI_MODEL") or "gemini-flash-latest").strip()
BASE_URL = os.environ.get("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta")
API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()

NUMERO = os.environ.get("ISSUE_NUMBER", "")
TITULO = os.environ.get("ISSUE_TITLE", "")
CUERPO = os.environ.get("ISSUE_BODY") or ""


def salida(nombre, valor):
    ruta = os.environ.get("GITHUB_OUTPUT")
    if ruta:
        with open(ruta, "a", encoding="utf-8") as f:
            f.write(f"{nombre}={valor}\n")


def nombre_valido(nombre):
    if not isinstance(nombre, str) or "/" in nombre or "\\" in nombre or nombre.startswith("."):
        return False
    return pathlib.Path(nombre).suffix.lower() in EXTENSIONES_PERMITIDAS


def archivos_editables():
    encontrados = {}
    for p in sorted(pathlib.Path(".").iterdir()):
        if p.is_file() and nombre_valido(p.name):
            encontrados[p.name] = p.read_text(encoding="utf-8")
    return encontrados


def llamar_modelo(instruccion, mensaje):
    modelo = MODELO[len("models/"):] if MODELO.startswith("models/") else MODELO
    url = f"{BASE_URL}/models/{modelo}:generateContent"
    cuerpo = {
        "systemInstruction": {"parts": [{"text": instruccion}]},
        "contents": [{"role": "user", "parts": [{"text": mensaje}]}],
        "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"},
    }
    datos = json.dumps(cuerpo).encode("utf-8")
    esperas = [5, 15, 30]
    for intento in range(len(esperas) + 1):
        req = urllib.request.Request(
            url, data=datos, method="POST",
            headers={"Content-Type": "application/json", "x-goog-api-key": API_KEY},
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                respuesta = json.loads(r.read().decode("utf-8"))
            partes = respuesta["candidates"][0]["content"]["parts"]
            return "".join(p.get("text", "") for p in partes)
        except urllib.error.HTTPError as e:
            detalle = e.read().decode("utf-8", errors="replace")[:500]
            print(f"Error HTTP {e.code} del modelo {modelo}: {detalle}")
            if e.code in (500, 503) and intento < len(esperas):
                time.sleep(esperas[intento])
                continue
            sys.exit(1)


def limpiar_json(texto):
    texto = texto.strip()
    if texto.startswith("```"):
        texto = texto.strip("`")
        if texto.lower().startswith("json"):
            texto = texto[4:]
    return json.loads(texto.strip())


def main():
    if not API_KEY:
        print("Falta el secreto GEMINI_API_KEY.")
        sys.exit(1)

    archivos = archivos_editables()
    instruccion = (
        "Eres un desarrollador web que trabaja para un cliente. Recibes una solicitud de cambio "
        "y los archivos actuales del sitio. Haz solo el cambio pedido, sin tocar nada más. "
        "Responde únicamente con un JSON con esta forma: "
        '{"resumen": "explicación breve en español de lo que cambiaste", '
        '"archivos": [{"ruta": "nombre.ext", "contenido": "contenido COMPLETO del archivo"}]}. '
        "Incluye solo los archivos que modificaste o creaste, siempre con su contenido completo. "
        "Las rutas son nombres de archivo sin carpetas. Si la solicitud no se puede hacer, "
        'responde con "archivos": [] y explica por qué en "resumen".'
    )
    mensaje = f"Solicitud del cliente (issue #{NUMERO})\nTítulo: {TITULO}\nDescripción:\n{CUERPO}\n\n"
    for nombre, contenido in archivos.items():
        mensaje += f"=== ARCHIVO: {nombre} ===\n{contenido}\n=== FIN DE {nombre} ===\n\n"

    texto = llamar_modelo(instruccion, mensaje)
    try:
        resultado = limpiar_json(texto)
    except ValueError:
        print("La respuesta del modelo no fue un JSON válido:")
        print(texto[:500])
        sys.exit(1)

    resumen = str(resultado.get("resumen", "")).strip() or "Sin resumen."
    cambiados = []
    for item in resultado.get("archivos", []):
        ruta = item.get("ruta")
        contenido = item.get("contenido")
        if not nombre_valido(ruta) or not isinstance(contenido, str):
            print(f"Se ignoró una ruta no permitida: {ruta}")
            continue
        if archivos.get(ruta) == contenido:
            continue
        pathlib.Path(ruta).write_text(contenido, encoding="utf-8")
        cambiados.append(ruta)

    cuerpo_pr = (
        f"Cambio generado por el agente de IA para la solicitud #{NUMERO}.\n\n"
        f"**Resumen:** {resumen}\n\n"
        f"**Archivos modificados:** {', '.join(cambiados) if cambiados else 'ninguno'}\n\n"
        "Una persona del equipo debe revisar este Pull Request antes de aprobarlo.\n\n"
        f"Closes #{NUMERO}\n"
    )
    pathlib.Path("/tmp/resumen.md").write_text(cuerpo_pr, encoding="utf-8")
    pathlib.Path("/tmp/resumen_corto.txt").write_text(resumen, encoding="utf-8")
    salida("cambios", "true" if cambiados else "false")
    print(f"Archivos modificados: {cambiados}")


main()
