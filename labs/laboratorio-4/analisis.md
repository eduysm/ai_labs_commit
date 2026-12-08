### fecha: 08/12/2026
### Nombre: Eduardo Santi

## Análisis

##### Qué tuviste que cambiar en el resto del cliente al añadir el adaptador de Anthropic. Si cambió algo más que el adaptador y la configuración, ¿qué mejorarías del contrato?

Al añadir el adaptador de Anthropic fue necesario modificar la arquitectura para que fuera común el contrato de petición de usuarios a ambos modelos. Es decir, abstraerse de el codigo exacto y tener esa capa de traducción. Eso a distintos niveles, es decir, no solo para solicitar un resumen a los LLM sino que también para el manejor de errores.

La mejora que implemente fue tener este contrato que es una abstracción. Así, nuevos SDK serán mas diseño de adaptador que otra cosa.


##### Por qué un 400 no debe activar el fallback.

Un error 400 es un falló de petición en su estructura no en su contenido. Entonces, aunque mandes distintos modelos, si la estructura de la petición es errónea la respuesta obtenida no cambiará. Siempre será un fallo y por tanto no hay modelo que solucione eso. En caso de 400 se debe avisar del fallo de estructura y corregir la petición. 
