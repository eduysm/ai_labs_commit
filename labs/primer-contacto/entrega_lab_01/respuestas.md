## Fecha 11/11/2026 
## Nombre: Eduardo Santi

## Respuestas a los experimentos propuestos

### 3. Experimento: ¿la misma pregunta da la misma respuesta?

*promtp: {"role": "user", "content": "Propon un nombre para mi nueva cafetería que sea original"},*

#### Respuesta 1
\text{Respuesta: # Sugerencias de nombres originales para tu cafetería:

## Opciones creativas:
- **Grano & Pausa** - juega con el producto y la experiencia
- **Brújula Café** - evoca dirección, encuentro y punto de referencia
- **Tostadora Lunar** - poético y memorable
- **Umbral Café** - sugiere bienvenida y transición
- **Ritmo & Crema** - dinámico y apetitoso
- **Molino de Sueños** - nostálgico y acogedor
- **Café Calibre** - elegante y preciso
- **Estación Tostada** - moderno con carácter retro

## Mi favorita para ti:
**"Brújula Café"** - porque:
✓ Es fácil de recordar
✓ Sugiere que es un lugar donde la gente se reúne
✓ Tiene profundidad y significado
✓ Funciona bien en redes sociales

---

[fin] length
[tokens] entrada=21  salida=256}

#### Respuesta 2
\text{
    Respuesta: # Sugerencias originales para tu cafetería:

## Nombres evocadores
- **Grano & Tinta** - para un café literario
- **La Tercera Ola** - moderno, referencia al movimiento del café
- **Refugio de Vapor** - cálido y acogedor

## Nombres lúdicos
- **Café Inesperado** - intrigante
- **La Pausa Perfecta** - conceptual
- **Tueste & Encuentro** - enfocado en experiencia

## Nombres con juego de palabras
- **Espresso-ción** - si buscas algo con humor
- **Cafetacía** - creativo y singular
- **Molido a Propósito** - con personalidad

## Mi favorita:
**"BRÚJULA"** - Sugiere que tu café es un punto de encuentro donde la gente se orienta, se reúne, encuentra dirección. Es corta, memorable y tiene significado.

---

¿Qué estilo predomin

[fin] length
[tokens] entrada=21  salida=256
}

#### Respuesta 3
\text{
    Respuesta: # Algunas propuestas originales:

**Conceptuales:**
- **Brechas & Café** - sugiere encuentros y conexiones
- **Trama Tostada** - evoca historias e hilos que se cruzan
- **Umbral** - ese espacio entre afuera y adentro

**Poéticos:**
- **Grano de Luz**
- **Pausa Aromática**
- **Tercera Ola** (si es de especialidad)

**Personales/Únicos:**
- **Refugio [tu nombre/apellido]**
- **Micro [algo que te represente]**
- **Sabor de Barrio [nombre del lugar]**

---

**Mi favorita:** **Brechas & Café** 

Es fácil de recordar, suena moderna, y transmite la idea de que tu cafetería es un espacio donde las personas se encuentran y conectan.

¿Qué tipo de cafetería tienes en mente? (especializada, acogedora

[fin] length
[tokens] entrada=21  salida=256
}

Conclusion: Se observa como con una pregunta abierta el modelo tiende a comerse todos los tokens disponibles, es decir, necesita más contexto o capacidad para dar una respuesta. Y cómo en cada iteración va cambiando, varía el formato de la respuesta y las opciones que ofrece.

### 4. Experimento: tokens frente a palabras

*promtp:  {"role": "user", "content": "He pensado que un modelo de regresión podría ser útil para explicar en mi empresa porque se debe invertir en un nuevo proyecto de software."*
    *"¿Podrías ayudarme a redactar un mensaje persuasivo para convencer a la dirección de la empresa? Es importante que el mensaje sea breve, claro y de una primera toma de contacto."*
    *"El canal es teams así que no es necesario ser super formal, pero sí convincente. Gracias."},*

#### Respuesta

La respuesta se terminó por length y los tokens fueron estos: 
    [fin] length
    [tokens] entrada=116  salida=256

Ahora bien las palabras del texto son 76 aproximadamente (si no me falló la cuenta). Mientras que los tokens han sido 116. Lo que nos dice como hay palabras que se construyen con dos o más de un tokens.

### Experimento: forzar un corte

*prompt: {"role": "user", "content": "Explica qué es un LLM en varios parráfos y de forma extensa, pero que sea comprensible."}*

El experimento 5 busca dar rienda suelta a la IA para explicar en detalle un concepto. Es evidente que con el max_completion_tokens a 10 la respuesta terminará por razones de length.

Sin embargo, subirlo a 256 nuevamente no te elimina la problemática de respuestas demasiado extensas. La prueba realizada algunas veces siempre acababa comiendose el limite, por ejemplo, 

[fin] length
[tokens] entrada=36  salida=256

Por lo que es necesario controlar bien los formatos de salida para tener una respuesta adecuada. 