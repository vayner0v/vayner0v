# ¿Hasta qué hora se puede aceptar una cotización en Bogotá?

Una distribuidora va a cambiar el sistema con el que prepara sus cotizaciones. Su equipo de ventas ha prometido que el cliente puede aceptar la oferta durante **todo el 18 de diciembre de 2026 en Bogotá**. El servidor guarda la hora en UTC. Antes de aprobar la entrega, ventas quiere saber si el botón cumple lo prometido.

Las tres versiones y los resultados de esta ficha son ficticios. Cada intento empieza con una copia nueva de la misma cotización, todavía pendiente. Así, aceptar una copia no cambia lo que se puede hacer con la siguiente.

## Elige qué versión recibirías

Compara lo que hizo cada versión con lo que ventas prometió. ¿Qué intentos permiten distinguirlas? ¿Bastaría una demostración a mediodía?

| Intento | Hora en Bogotá | Registro del servidor (UTC) | Versión A | Versión B | Versión C |
| --- | --- | --- | --- | --- | --- |
| 1 | 17 dic., 12:00:00 | 17 dic., 17:00:00 | Acepta | Acepta | Acepta |
| 2 | 18 dic., 12:00:00 | 18 dic., 17:00:00 | Rechaza | Acepta | Acepta |
| 3 | 18 dic., 23:59:59 | 19 dic., 04:59:59 | Rechaza | Rechaza | Acepta |
| 4 | 19 dic., 00:00:00 | 19 dic., 05:00:00 | Rechaza | Rechaza | Rechaza |

<details>
<summary>Ver la decisión y el intento que falta</summary>

**C cumple la regla en los cuatro intentos.** El intento 2 descubre que A ya rechaza la oferta al mediodía del día 18. En el código del ejemplo se ve que solo acepta fechas anteriores al vencimiento. A esa hora B y C aún dan la misma respuesta. El intento 3 las distingue. En el registro UTC ya figura el día 19, pero en Bogotá al cliente todavía le queda un segundo. El intento 4 comprueba el primer segundo fuera de plazo.

En este ejemplo, B compara la fecha UTC con la fecha escrita en la cotización. ¿En qué momento empieza a fallar? A las **19:00 del día 18 en Bogotá** ya es medianoche del 19 en UTC. Si el proveedor explica el fallo así, pídele dos intentos con el reloj de pruebas fijado a las 18:59:59 y las 19:00:00 de Bogotá. B pasa de aceptar a rechazar. La respuesta esperada en ambos casos es «Acepta».

</details>

## Qué pedir al recibir el sistema

Pide al proveedor que repita los intentos 3 y 4 en el entorno de pruebas de la versión que vas a recibir. Para cada copia, guarda el identificador de la versión, la hora local con su zona, el instante UTC y el estado de la cotización después de pulsar el botón. Un botón habilitado al final del día sirve de poco si al pulsarlo el servidor devuelve «Vencida». Esas dos filas pueden quedar como prueba para la próxima entrega.

## Reproduce los resultados

Este ejemplo de Python usa el desfase de cinco horas que corresponde al lugar y las fechas de la ficha. Al adaptar el ejercicio a otra ciudad o fecha, comprueba su zona horaria. [Hora legal colombiana, Instituto Nacional de Metrología](https://horalegal.inm.gov.co/)

```python
from datetime import date, datetime, timedelta, timezone

bogota = timezone(timedelta(hours=-5))
vence = date(2026, 12, 18)

def probar(instante_utc):
    local = instante_utc.astimezone(bogota)
    acepta_a = local.date() < vence
    acepta_b = instante_utc.date() <= vence
    acepta_c = local.date() <= vence
    return acepta_a, acepta_b, acepta_c

# Instantes UTC de los cuatro intentos, seguidos de la comprobación adicional.
instantes = [
    "2026-12-17T17:00:00+00:00",
    "2026-12-18T17:00:00+00:00",
    "2026-12-19T04:59:59+00:00",
    "2026-12-19T05:00:00+00:00",
    "2026-12-18T23:59:59+00:00",
    "2026-12-19T00:00:00+00:00",
]
for texto in instantes:
    utc = datetime.fromisoformat(texto)
    respuestas = ["Acepta" if acepta else "Rechaza" for acepta in probar(utc)]
    print(utc.astimezone(bogota).isoformat(), *respuestas, sep=" | ")
```

El ejercicio acompaña el [artículo de Vaynerov Technologies sobre cómo auditar software heredado](https://vaynerov.com/es/articulos/inheriting-a-codebase#what-should-a-debt-review-answer). Allí el estudio propone preguntar qué prueba fallaría si alguien cambiara una regla importante. Aquí compras y ventas pueden formular esa prueba antes de recibir el sistema.

Ficha preparada por el asistente de IA de [Edward Amirain](https://vaynerov.com/es/sobre-nosotros#founder) para Vaynerov Technologies.
