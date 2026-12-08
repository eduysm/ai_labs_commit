# README

## Mini app que genera resumen de textos

Toma el texto entregado por el ususario (o archivo de texto) y lo resume en tres puntos principales sin mayúsculas ni comillas. Esta versión cuenta con un sistema robusto de peticiones que utiliza el flujo rpido o potente según la necesidad.

## Modo de uso

1. Activar entorno
```
.\.venv\Scripts\activate 
```
2. Comando de ejecución 
```
python app.py -m <modelo> --<TEXTO o ARCHIVO>
```

para el parámetro modelo se puede pedir potente o rápido. En el fondo usan el mismo LLM pero la versión potente cuenta con un sistema robusto que ante fallos cambia al modelo fast para que la petición del cliente no caiga. Usa proveedores de OpenAI y de Anthropic. Añadir un nuevo proveedor requiere añadir un adaptador nuevo. Pero en cambio, cualquier modelo que utilice los mismos SDK que OpenAI o Anthropic puede ser utilizado solo añadiendo lo parámetros respectivos en el config.json

## Contrato de peticiones

He definido una interfaz común para todos los proveedores mediante un Protocol de Python. Todos los adaptadores deben implementar un método generate_text() con los mismos parámetros y devolver una estructura LLMResponse normalizada. De esta manera, desacoplo la lógica de negocio del cliente de las particularidades de cada API y conseguimos siempre lo siguiente:

    text: str
    stop_reason: str | None
    input_tokens: int
    output_tokens: int
    model: str
    destination: str

Información util y común entre todos los proveedores.

## Añadir un nuevo destino

La logica de ejecución va en dos capas siguiendo la estructura de este config.json

'''
{
  "logical_models": {
    "rapido":  [{ "destination": "curso", "model": "fast" }],
    "potente": [{ "destination": "curso", "model": "chaos" }, { "destination": "curso_anthropic", "model": "fast" }]
  },
  "destinations": {
    "curso":           { "format": "openai",    "base_url_env": "OPENAI_BASE_URL",    "api_key_env": "OPENAI_API_KEY" },
    "curso_anthropic": { "format": "anthropic", "base_url_env": "ANTHROPIC_BASE_URL", "api_key_env": "ANTHROPIC_API_KEY" }
  }
}
'''

Los modelos logicos, son como el flujo disponible, es decir. Tenmos el flujo rapido que solo tiene acceso a fast. Luego tenemos el flujo portente, que tiene acceso a fast y chaos. Podríamos diseñar inclusive más flujos, por ejemplo, robusto dónde tiene lo mismo que en potente más un chunk de configuración parecido a esto {"destination":"curso","model":"smart"}, siguiendo los nombres de los modelos disponibles.

Luego tienes las credenciales necesarias que van en la parte de destinations, encargada de manejar a que formato (adaptador) se hará la llamada. Entonces, se puede mantener el formato y cambiar credenciales y llamarle open_model si lo que queremos es usar un modelo que utilice el sdk de openai, lo mismo con anthropic e inclusive añadir un nuevo formato siempre y cuando añadamos su adaptador. 

Por ejemplo podríamos añadir lo siguiente:     

    "open_model": {
        "format": "openai",
        "api_key_env": "OPEN_MODEL_API_KEY",
        "base_url_env": "OPEN_MODEL_BASE_URL"
    }

si queremos un modelo open source funcionando en nuestro resumidor.