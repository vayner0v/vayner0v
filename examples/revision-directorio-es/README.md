# ¿Cuándo se comprobó este servicio por última vez?

Una persona viene a la biblioteca porque quiere preparar su currículum. Conoces un taller del barrio y consultas el directorio antes de darle la dirección. La ficha dice «editada ayer». Ayer alguien corrigió una tilde en el nombre del taller. ¿Qué fecha te ayudaría a decidir si conviene llamar primero?

**Un ejercicio de cinco minutos para quienes mantienen directorios comunitarios.** Usarás cinco servicios ficticios. La fecha de referencia es el 4 de diciembre de 2026.

## Decide antes de ejecutar la consulta

Para este ejercicio, el equipo acuerda pedir confirmación cuando la última comprobación tiene **más de 90 días**. El día 90 aún entra en el plazo. Cada directorio puede elegir una frecuencia adecuada a sus servicios.

| Servicio | Estado registrado | Última comprobación | Última edición |
| --- | --- | --- | --- |
| Taller de currículum | Activo | 18 de agosto | 3 de diciembre |
| Sala de ordenadores | Activo | 5 de septiembre | 5 de septiembre |
| Club de conversación | Activo | Sin fecha | 3 de diciembre |
| Aula de idiomas | Cierre temporal | 1 de diciembre | 2 de diciembre |
| Punto de impresión | Activo | 5 de diciembre | 3 de diciembre |

¿Qué ficha necesita una llamada por antigüedad? ¿Cuál tiene una fecha imposible en el día de referencia? ¿Qué le dirías a alguien que quiere ir hoy al aula de idiomas?

## Comprueba tu respuesta

Abre la [consulta de SQLite](revision.sql). Puedes leerla aquí o descargarla y ejecutarla en una base en memoria. Los cinco registros están incluidos.

```sh
sqlite3 -header -column :memory: < revision.sql
```

- **Taller de currículum.** Pide confirmación. La corrección de ayer deja intacta la comprobación de agosto.
- **Sala de ordenadores.** El 5 de septiembre cae justo en el límite. Cambia la fecha de referencia al 5 de diciembre y vuelve a ejecutar la consulta. La sala pasará a la lista de fichas que toca comprobar.
- **Club de conversación.** Falta la fecha. Pregunta a quien mantiene la ficha cuándo se comprobaron los datos. Conserva el valor vacío hasta tener una respuesta.
- **Aula de idiomas.** La comprobación es reciente y el estado sigue siendo «cierre temporal». Antes de recomendar una visita, confirma si el aula ha reabierto.
- **Punto de impresión.** La comprobación figura para mañana. Revisa el origen de esa fecha antes de contarla como válida.

## Cómo llevarlo a un directorio real

La consulta usa un extracto didáctico con fechas válidas en formato ISO y columnas en español. En la especificación de Open Referral, `assured_date` recoge el día en que alguien comprobó la información del servicio. `last_modified` recoge un cambio en la ficha o en datos relacionados. El estado del servicio se guarda aparte en `status`. La regla de los 90 días es una decisión del ejercicio. [Esquema de servicio de Open Referral, versión 3.3.1](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service.json)

Si te preguntan «¿queda una plaza para hoy?», busca cuántas plazas constaban, en qué unidad se expresan y cuándo se actualizó el dato. Si solo tienes las cinco fichas de este ejercicio, la respuesta es «el directorio no indica cuántas plazas quedan». [Esquema de capacidad de Open Referral, versión 3.3.1](https://raw.githubusercontent.com/openreferral/specification/v3.3.1/schema/service_capacity.json)

Ejercicio de Vaynerov Technologies, preparado con asistencia de IA. Edward Amirain, fundador del estudio, cuenta cómo el asistente de su web consulta las fuentes del estudio para responder preguntas. Aquí aplicamos una pregunta parecida a un directorio. ¿Qué dato respalda lo que vas a decir? [Artículo original de Edward Amirain](https://vaynerov.com/articles/a-concierge-that-read-everything)
