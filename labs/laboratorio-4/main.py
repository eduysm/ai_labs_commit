"""
Autor: Eduardo santi Fecha: 07/12/2026
"""
import logging
import truststore
import argparse
truststore.inject_into_ssl()
import sys, os
from dotenv import load_dotenv

from utils.config_loader import ConfigLoader
from src.router import Router
from src.ClientLLM import LLMClient
from src.fcatory import ProviderFactory

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

def parse_args():

    parser = argparse.ArgumentParser(description="Mini app que recibe un texto y lo resume en tres puntos clave")

    input_grupo = parser.add_mutually_exclusive_group(required=True)

    input_grupo.add_argument("text", nargs='?', help="Texto a resumir")
    input_grupo.add_argument("--file", "-f", metavar="ARCHIVO", help="Archivo a resumir")

    parser.add_argument(
        "--model",
        "-m",
        choices=["potente", "rapido"],
        default=os.getenv("MODELO", "rapido"),
        help="Opciones de ejecución (por defecto: rapido) | opciones: potente, rapido",
    )

    return parser.parse_args()

def get_input(args):

    if args.file:
        if not os.path.isfile(args.file):
            raise FileNotFoundError(
                f"El archivo '{args.file}' no existe o no es válido."
            )

        with open(args.file, "r", encoding="utf-8") as file:
            text = file.read()

    else:
        text = args.text

    if not text or not text.strip():
        raise ValueError("El texto proporcionado está vacío.")

    return text


def run():
    args = parse_args()

    text = get_input(args)

    logger.info("Texto recibido correctamente")
    logger.info("Modelo lógico seleccionado: %s", args.model)


    config = ConfigLoader(
        "config/config.json"
    ).load()

    router = Router(config)

    factory = ProviderFactory()

    client = LLMClient(
        router=router,
        provider_factory=factory,
    )

    messages = [
        {
            "role": "system",
            "content": "Eres un asistente que resume textos en tres puntos clave.",
        },
        {
            "role": "user",
            "content": text,
        }
    ]

    try:

        response = client.generate(
            logical_model=args.model,
            messages=messages,
            temperature=0.0,
            max_tokens=1000,
        )

        print("Respuesta:", response.text)
        print("Proveedor:", response.destination)
        print("Modelo:", response.model)
        print("Motivo de parada:", response.stop_reason)
        print("Tokens entrada:", response.input_tokens)
        print("Tokens salida:", response.output_tokens)

    except Exception as exc:

        print(f"Error ejecutando petición: {exc}")

def main():

    load_dotenv()

    try:
        run()

    except (FileNotFoundError, ValueError) as exc:
        logger.error("%s", exc)
        sys.exit(1)

    except Exception:
        logger.exception("Error inesperado durante la ejecución")
        sys.exit(1)


if __name__ == "__main__":
    main()
