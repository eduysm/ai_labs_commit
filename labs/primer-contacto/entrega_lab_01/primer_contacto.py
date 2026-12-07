"""
Autor: Eduardo Santi
"""

import os
import truststore ## he tenido que hacer un ajuste por tema de certificados SSL en Windows.
truststore.inject_into_ssl()

from dotenv import load_dotenv
from openai import OpenAI
import openai

load_dotenv()

client = OpenAI() #por dotenv lee automáticamente
Modelo = os.getenv("MODELO", "fast")

try:
    response = client.chat.completions.create(
        model=Modelo,
        max_tokens=256,
        messages=[
            {"role": "user", "content": "Explica qué es un LLM en varios parráfos y de forma extensa, pero que sea comprensible."},
        ],
    )
except openai.APIConnectionError as e:
    print("ERROR OPENAI:", repr(e))
    print("ERROR ORIGINAL:", repr(e.__cause__))

eleccion = response.choices[0]
print(f"Respuesta: {eleccion.message.content}" or "(Respuesta vacía)")

# Razones de fin de mensaje
print(f"\n[fin] {eleccion.finish_reason}")

print(
    f"[tokens] entrada={response.usage.prompt_tokens}  "
    f"salida={response.usage.completion_tokens}"
)

#############################################################################################
### distintas versiones de prompt que he usado para probar el modelo de chat:
#############################################################################################

# ### Promp inicial de capturas
## {"role": "user", "content": "Explica qué es un LLM en una sola frase."}

#################################################################################
# ### 3.
# try:
#     response = client.chat.completions.create(
#         model=Modelo,
#         max_tokens=10,
#         messages=[
#             {"role": "user", "content": "Propon un nombre para mi nueva cafetería que sea original"},
#         ],
#     )
# except openai.APIConnectionError as e:
#     print("ERROR OPENAI:", repr(e))
#     print("ERROR ORIGINAL:", repr(e.__cause__))

# ############################################

# ### 4.
# try:
#     response = client.chat.completions.create(
#         model=Modelo,
#         max_tokens=10,
#         messages=[
#             {"role": "user", "content": "He pensado que un modelo de regresión podría ser útil para explicar en mi empresa porque se debe invertir en un nuevo proyecto de software. "
#             "¿Podrías ayudarme a redactar un mensaje persuasivo para convencer a la dirección de la empresa? Es importante que el mensaje sea breve, claro y de una primera toma de contacto."
#             "El canal es teams así que no es necesario ser super formal, pero sí convincente. Gracias."},
#         ],
#     )
# except openai.APIConnectionError as e:
#     print("ERROR OPENAI:", repr(e))
#     print("ERROR ORIGINAL:", repr(e.__cause__))

# #####################################################

# ### 5.
# try:
#     response = client.chat.completions.create(
#         model=Modelo,
#         max_tokens=10,
#         messages=[
#             {"role": "user", "content": "Explica qeu es un LLM de forma extensa"},
#         ],
#     )
# except openai.APIConnectionError as e:
#     print("ERROR OPENAI:", repr(e))
#     print("ERROR ORIGINAL:", repr(e.__cause__))
