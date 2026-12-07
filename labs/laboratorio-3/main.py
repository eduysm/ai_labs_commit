"""
Autor: Eduardo Santi
"""
import os
import argparse
import time
import truststore
import sys
truststore.inject_into_ssl()

import logging
import random
from functools import wraps
from dotenv import load_dotenv
from openai import OpenAI
import openai 

load_dotenv()
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)

parser = argparse.ArgumentParser(description="Mini app que recibe un texto y lo resume en tres puntos clave")

input_grupo = parser.add_mutually_exclusive_group(required=True)

input_grupo.add_argument("text", nargs='?', help="Texto a resumir")
input_grupo.add_argument("--file", "-f", metavar="ARCHIVO", help="Archivo a resumir")

parser.add_argument(
    "--model",
    "-m",
    choices=["fast", "smart", "chaos"],
    default=os.getenv("MODELO", "fast"),
    help="Modelo a utilizar (por defecto: fast) | opciones: fast, smart o chaos",
)

arg = parser.parse_args()

# casuisticas de error de entrada
if arg.file:
    if not os.path.isfile(arg.file):
        print(f"ERROR: El archivo '{arg.file}' no existe o no es un archivo válido.")
        sys.exit(1)
    with open(arg.file, 'r', encoding='utf-8') as f:
        arg.text = f.read()
else:
    if not arg.text:
        print("""ERROR: No se proporcionó texto ni archivo para resumir." \
        Es necesario para que la app funcione pasar un texto or archivo a resumir.\
        
        Si quiere pasar un archivo puede usar la opción --file o -f seguida del nombre del archivo, por ejemplo:
        python app.py --file mi_archivo.txt \
        Si quiere pasar un texto puede pasarlo directamente como argumento sin opción, por ejemplo:
        python app.py "Este es el texto a resumir"
        """)
        sys.exit(1)

print('--'*20)
print(f"Texto a resumir: {arg.text}")
print('--'*20)



RETRYABLE_STATUS_CODES = {
    408, 429, 500, 502, 503, 504
}

def retry(
    max_retries=3,
    base_delay=1,
    backoff_factor=2,
    jitter=0.2
):
    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)

                except openai.APIStatusError as e:

                    # No reintentar errores permanentes
                    if e.status_code not in RETRYABLE_STATUS_CODES:
                        raise

                    if attempt == max_retries:
                        logger.error(
                            "Máximo de reintentos alcanzado. HTTP %s",
                            e.status_code
                        )
                        raise

                    delay = (
                        base_delay *
                        (backoff_factor ** attempt)
                    )

                    # Añadir variación aleatoria
                    delay += random.uniform(0, delay * jitter)

                    logger.warning(
                        "HTTP %s. Reintento %s/%s en %.2f segundos",
                        e.status_code,
                        attempt + 1,
                        max_retries,
                        delay
                    )

                    time.sleep(delay)

                except openai.APIConnectionError as e:

                    if attempt == max_retries:
                        logger.error(
                            "Máximo de reintentos alcanzado. "
                            "Error: %s | Causa: %r",
                            type(e).__name__,
                            e.__cause__
                        )
                        raise

                    delay = base_delay * (backoff_factor ** attempt)
                    delay += random.uniform(0, delay * jitter)

                    logger.warning(
                        "HTTP %s. Reintento %s/%s en %.2f segundos",
                        e.__cause__,
                        attempt + 1,
                        max_retries,
                        delay,
                    )

                    time.sleep(delay)

        return wrapper
    return decorator


client = OpenAI(max_retries=0, timeout=15)


@retry(max_retries=5, base_delay=1)
def summarize(text, model):
    return client.chat.completions.create(
                model=model,
                max_tokens=10,
                messages=[
                    {"role": "system", "content": "Eres un asistente que resume texto del usuario en tres puntos clave. Devuelve solo los tres puntos en minúsculas y sin comillas."},
                    {"role": "user", "content": text},
                ],
                temperature=0.0,  # para que sea lo más determinista posible a priori
            )

inicio = time.perf_counter() #pa medir tiempos

try:
    response = summarize(arg.text, arg.model)

except openai.BadRequestError as e:
    print(f"Solicitud incorrecta: {e.message}")

except openai.APIConnectionError as e:
    print(
        f"Error de conexión: {type(e).__name__} | "
        f"Causa: {repr(e.__cause__)}"
    )

except openai.APIStatusError as e:
    print(
        f"Error HTTP {e.status_code}: {e.message}"
    )

except Exception as e:
    print(f"Error inesperado: {type(e).__name__}: {e}")

else:
    duration = time.perf_counter() - inicio
    eleccion = response.choices[0]

    if eleccion.finish_reason == "length":
        print(
            "\nAVISO: La respuesta fue truncada debido a la limitación de tokens.\n"
            "Considere aumentar el límite de tokens o reducir la longitud del texto."
        )
    else:
        print(f"Respuesta: {eleccion.message.content or '(Respuesta vacía)'}")

    # Razones de fin de mensaje
    print(f"\n[fin] {eleccion.finish_reason}")

    print(
        f"[tokens] entrada={response.usage.prompt_tokens}"
        f"\n[tokens] salida={response.usage.completion_tokens}"
        f"\n[tokens] total={response.usage.total_tokens}"
        f"\nduración de consulta = {duration:.2f} segundos"
    )