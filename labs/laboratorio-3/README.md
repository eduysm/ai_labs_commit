# README

## Mini app que genera resumen de textos

Toma el texto entregado por el ususario (o archivo de texto) y lo resume en tres puntos principales sin mayúsculas ni comillas. 

## Modo de uso

1. Activar entorno
```
.\.venv\Scripts\activate 
```
2. Comando de ejecución 
```
python app.py -m <modelo> --<TEXTO o ARCHIVO>
```
Opciones de modelo = [fast, smart, chaos]

#### Apuntes adicionales

El modelo chaos esta hecho para evaluar la gestión de peticiones que devuelven error 429 principalmente pero tambien soporta los errores de tipo 408, 500, 502, 503, 504.

