"""
Autor: Eduardo Santi
"""
import os
import argparse
import time
import truststore
truststore.inject_into_ssl()

from dotenv import load_dotenv
from openai import OpenAI
import openai 

load_dotenv()

parser = argparse.ArgumentParser(description="Mini app para clasificar un texto o archivo en tarea, duda, proyecto o venta")

input_grupo = parser.add_mutually_exclusive_group(required=True)

input_grupo.add_argument("text", nargs='?', help="Texto a clasificar")
input_grupo.add_argument("--file", "-f", metavar="ARCHIVO", help="Archivo a clasificar")

parser.add_argument(
    "--model",
    "-m",
    choices=["fast", "smart"],
    default=os.getenv("MODELO", "fast"),
    help="Modelo a utilizar (por defecto: fast) | opciones: fast o smart",
)

arg = parser.parse_args()

# casuisticas de error de entrada
if arg.file:
    if not os.path.isfile(arg.file):
        print(f"ERROR: El archivo '{arg.file}' no existe o no es un archivo válido.")
        exit(1)
    with open(arg.file, 'r', encoding='utf-8') as f:
        arg.text = f.read()
else:
    if not arg.text:
        print("""ERROR: No se proporcionó texto ni archivo para clasificar." \
        Es necesario para que la app funcione pasar un texto or archivo a clasificar.\
        
        Si quiere pasar un archivo puede usar la opción --file o -f seguida del nombre del archivo, por ejemplo:
        python app.py --file mi_archivo.txt \
        Si quiere pasar un texto puede pasarlo directamente como argumento sin opción, por ejemplo:
        python app.py "Este es el texto a clasificar"
        """)
        exit(1)

print('--'*20)
print(f"Texto a clasificar: {arg.text}")
print('--'*20)

client = OpenAI() #por dotenv lee automáticamente

inicio = time.perf_counter()
try:
    response = client.chat.completions.create(
        model=arg.model,
        max_tokens=3, #se coloca maximo de token para las pruebas 
        messages=[
            {"role": "system", "content": "Eres un asistente que clasifica texto del usuario entre las categorías: tarea, duda, proyecto o venta. Devuelve solo la categoría en minúsculas y sin comillas."},
            {"role": "user", "content": arg.text},
        ],
        temperature=0.0,  # para que sea lo más determinista posible a priori
    )
except openai.APIConnectionError as e:
    print("ERROR OPENAI:", repr(e))
    print("ERROR ORIGINAL:", repr(e.__cause__))

duration = time.perf_counter() - inicio

eleccion = response.choices[0]
print(f"Respuesta: {eleccion.message.content}" or "(Respuesta vacía)")

# Razones de fin de mensaje
print(f"\n[fin] {eleccion.finish_reason}")

print(
    f"[tokens] entrada={response.usage.prompt_tokens}"
    f"\n[tokens] salida={response.usage.completion_tokens}"
    f"\n[tokens] total={response.usage.total_tokens}"
    f"\nduración de consulta = {duration:.2f} segundos"
)