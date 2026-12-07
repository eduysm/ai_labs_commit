### fecha: 22/11/2026
### Nombre: Eduardo Santi

## Análisis

#### Escenarios corto, medio, largo

1. Corto: "Cómo puedo conectarme a la bbdd?"

Respuesta:
"""
----------------------------------------                                                                                                    
Texto a clasificar: Cómo puedo conectarme a la bbdd?
----------------------------------------
Respuesta: duda

[fin] stop
[tokens] entrada=68
[tokens] salida=5
[tokens] total=73
duración de consulta = 1.08 segundos
"""

2. Medio "Me ha llegado un lead para vender un informe sobre movimiento demografico dentro de la isla de la Palma luego del volcan"

Respuesta:
"""
----------------------------------------
Texto a clasificar: Me ha llegado un lead para vender un informe sobre movimiento demografico dentro de la isla de la Palma luego del volcan
----------------------------------------
Respuesta: venta

[fin] stop
[tokens] entrada=85
[tokens] salida=5
[tokens] total=90
duración de consulta = 1.08 segundos
"""
3. Largo (uso de archivo):

"""
Correo:

Outlook
Interés en vuestras APIs de datos: precios y documentación
Desde Tony Martinez <tonPmarccinez@xfxgdh.com>
Fecha Sáb 21/11/2026 11:26
Para data_estudios <data_estudios@idealista.com>
Buenos días:
Soy NAMING_TONY, de huhugo.
Estamos desarrollando una plataforma de análisis de inversión inmobiliaria con alcance nacional (y especial interés n La Palma) y nos interesa
integrar vuestros datos de forma recurrente, en concreto la API de testigos y la de valoración.
¿Podríais enviarnos la documentación técnica, los planes de precio y las condiciones de licencia? Si lo preferís,
podemos hacer una llamada breve.
Un saludo,
NAMING_TONY
"""

Respuesta:
"""
----------------------------------------
Texto a clasificar: Correo:

Outlook
Interés en vuestras APIs de datos: precios y documentación
Desde Tony Martinez <tonPmarccinez@xfxgdh.com>
Fecha Sáb 21/11/2026 11:26
Para data_estudios <data_estudios@idealista.com>
Buenos días:
Soy NAMING_TONY, de huhugo.
Estamos desarrollando una plataforma de análisis de inversión inmobiliaria con alcance nacional (y especial interés n La Palma) y nos interesa
integrar vuestros datos de forma recurrente, en concreto la API de testigos y la de valoración.
¿Podríais enviarnos la documentación técnica, los planes de precio y las condiciones de licencia? Si lo preferís,
podemos hacer una llamada breve.
Un saludo,
NAMING_TONY
----------------------------------------
Respuesta: venta

[fin] stop
[tokens] entrada=275
[tokens] salida=5
[tokens] total=280
duración de consulta = 1.00 segundos
"""
## Análisis 

Responder en un párrafo corto a cada pregunta:

Tokens: ¿cómo crece el consumo con la longitud del texto? ¿Qué parte del consumo controlas tú con el límite de longitud y qué parte no?

La longitud de texto de entrada no es lineal pero tiende a incrementarse bastante porque lo tokens son partes de palabras y no la palabra completa. Este incremento no es controlable debido a que es texto de entrada, solo se controla los tokens de salida con el parámetro conocido. 

Por lo que el consumo, que es por token y dependiente del modelo, se puede controlar parcialmente y solo a través de la salida. Los tokens de entrada sin un script adicional no es controlable sin se deja interactuar la entrada sin filtros del usuario con el modelo. Es decir, si se deja pasar el texto sin ningún trabajo adicional. 

Variabilidad: ¿cambió el resultado entre ejecuciones? ¿Qué cambiarías en las instrucciones para hacerlo más estable?

Al ser un caso de uso dónde se clasifica texto dentro de unas categorías con una temperatura igual a 0, no sé nota un cambio drástico entre ejecuciones que respondan a alucionaciones o confusiones por el promt. Para hacer estable la respuesta fue necesario especificar una serie de opciones de salida (categorías).

No es 100% fiable pero con las pruebas realizadas, el LLM, respeta el formato de salida.

Trade-offs: ¿por qué el modelo que has elegido es suficiente para esta tarea? ¿Qué cambiarías si la tarea tuviera que procesar 10.000 textos al día?

Esta tarea es una clasificacion, que construido en más detalle, se encargaría de asignar tareas a partir de lenguaje natural a un equipo interno. La ventaja de la tarea elegida en relación al modelo es que hay margen de error y no es necesario hacer un análisis en profundidad de cada texto enviado para resolver el objetivo. En el caso propuesto, si se tuvieran que analizar 10k de textos, lo ideal es incluso un modelo pequeño y rápiod antes que uno más grande y lento. Opciones con JEV o modelos pequeños especificos son más utiles bajo el objetivo puesto por este proceso. 

### Caso adicional (uso de modelo smart)

Se aplica el escenario 3 (largo) al caso de unmodelo más grande e inteligente.

Respuesta:

"""
----------------------------------------
Texto a clasificar: Correo:

Outlook
Interés en vuestras APIs de datos: precios y documentación
Desde Tony Martinez <tonPmarccinez@xfxgdh.com>
Fecha Sáb 21/11/2026 11:26
Para data_estudios <data_estudios@idealista.com>
Buenos días:
Soy NAMING_TONY, de huhugo.
Estamos desarrollando una plataforma de análisis de inversión inmobiliaria con alcance nacional (y especial interés n La Palma) y nos interesa
integrar vuestros datos de forma recurrente, en concreto la API de testigos y la de valoración.
¿Podríais enviarnos la documentación técnica, los planes de precio y las condiciones de licencia? Si lo preferís,
podemos hacer una llamada breve.
Un saludo,
NAMING_TONY
----------------------------------------
Respuesta: venta

[fin] stop
[tokens] entrada=275
[tokens] salida=5
[tokens] total=280
duración de consulta = 1.57 segundos
"""

##### Reto opcional: comparar dos modelos

Ejecutar la misma tarea con MODELO=fast y con MODELO=smart, cambiando esa línea del .env entre una ejecución y otra.
Comparar calidad del resultado, consumo y tiempo de respuesta. Para medir el tiempo, puedes anteponer time al comando en macOS y Linux, o usar Measure-Command en PowerShell.
Concluir: ¿compensa el modelo más grande para esta tarea?


Comando: python app.py -m smart -f c:\Users\esanti\Documents\Proyectos\AI_engineering_programs\labs\mini-app\escenario_largo.txt

Como era previsible, el modelo más grande tarda 0.57 segundos más que el modelo pequeño (fast). Esa tardanza adicional, multiplicado por 10k de textos, supondría una demora de 95 min adicionales. Y esta demora estamos suooniendo que es constante, pero el modelo complejo, mientras más texto (más tokens), podría demorar más y representaría un problema a nivel de usabilidad si se espera una respuesta instantánea.

Por lo que no compensa un modelo más grande.