### fecha: 01/12/2026
### Nombre: Eduardo Santi

## Análisis

#### Cuántas de las 10 ejecuciones con chaos necesitaron reintentos y si alguna se rindió.

He realizado más de 20 ejecuciones con el modelo chaos buscando una petición que se rindiera pero, con un máximo de 5, no lo he conseguido. Sin embargo, si se observa el funcionamiento del jitter a medida que recorre los reintentos. Y también, en cada ejecución, como cambian los tiempos de reintento. 

De todas las ejecuciones calculo que cerca del 30% necesitaron reintentos. Unas 6 o 7 contado por encima. 


#### Por qué las esperas entre reintentos tienen que ser aleatorias.

Las esperas entre reintentos tienen que ser aleatorias porque sino, en un servicio real con multiples llamadas en simultáneo, podríamos tuimbar el servicio nuevamente al acumular todos los reintentos en un mismo instante de tiempo. Es decir, toda la carga de trabajo que llegaría de forma natural en un espacio de tiempo más largo la acumularíamos en un mismo instante. Este comportamiento es más probable que cause una nueva caída antes que solucionar el proceso después de un reinicio. Te cargas la capacidad del servicio. 


#### Por qué has desactivado los reintentos de la librería.

La práctica de gestión de reintentos no es algo nuevo en el mundo del desarrollo web. Por lo tanto, muchas librerías (como la de openai) tienen desarrollado su propio flujo de reintentos y así el servicio que ofrecen sea más robusto frente a picos de volumen y peticiones. 

Ya que eso existe, para no tener una duplicidad en la gestión de peticiones y poder tener un mayor control sobre ello se desactivan. 