<div lang="es">

# Un contacto llena dos formularios. ¿Qué recibe cada equipo?

Una persona pide una cotización por diez unidades. Un minuto después, usa el formulario de soporte para pedir el cambio de una pieza. Más tarde, la integración vuelve a entregar la cotización original. Antes de conectar los formularios al CRM, pide a ventas y a soporte que acuerden cuántas solicitudes debe ver cada equipo.

## Tres entregas de prueba

En este ejemplo ficticio, los dos formularios numeran sus solicitudes por separado. Los tres mensajes llevan la misma dirección de prueba, `prueba@example.invalid`.

| Entrega | Formulario de origen | Número en ese formulario | Asunto |
| --- | --- | --- | --- |
| 1 | Cotización | 017 | Cotizar diez unidades |
| 2 | Soporte | 017 | Cambiar una pieza |
| 3 | Cotización | 017 | Cotizar diez unidades |

La tercera fila reproduce la primera. Para probar una integración real, usa su función de reenvío en un entorno de pruebas. Volver a llenar el formulario desde cero podría generar otra solicitud con un número nuevo.

## Qué pedir en la demostración

1. Después de la primera entrega, abre la bandeja de ventas. Debe mostrar una cotización.
2. Después de la segunda, abre la bandeja de soporte. Debe aparecer el cambio de pieza. Vuelve a ventas y comprueba que la cotización sigue allí, con su asunto original.
3. Reenvía la primera entrega. Ventas debe seguir teniendo una sola cotización y soporte un solo cambio de pieza. Pide ver las dos solicitudes asociadas al mismo contacto y el historial donde consten las tres entregas.

Si solo queda una solicitud, puede que la integración esté usando el correo o el número 017 como clave. Ambos se repiten. Si aparecen tres tareas, puede que cada entrega esté creando una nueva. Pregunta qué clave utiliza el sistema y pide ver los dos asuntos con sus equipos asignados. Un total, por sí solo, puede ocultar que ambas solicitudes acabaron en ventas.

## Comprueba el resultado sin un CRM

[Abre el archivo de prueba](comprobar.sql) y guarda la [versión sin formato](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/solicitudes-crm-es/comprobar.sql) como `comprobar.sql`. Con SQLite instalado, puedes ejecutar esta orden desde la carpeta donde guardaste el archivo.

```sh
sqlite3 -header -column :memory: < comprobar.sql
```

El resultado esperado es un contacto, un número distinto (017), dos solicitudes y tres entregas. La cotización llega dos veces y corresponde a ventas. La solicitud de cambio llega una vez y corresponde a soporte. El ejemplo agrupa por el formulario de origen **y** el número que ese formulario asignó. Para tu proyecto, comprueba qué identificador conserva el origen cuando reintenta una entrega.

La prueba usa datos inventados y una base en memoria. Modela el resultado que la agencia y su cliente pueden acordar. Las tareas y las notificaciones del CRM real se comprueban en la demostración.

## Fuentes

HubSpot documenta cómo un envío puede actualizar un contacto existente cuando coincide la dirección de correo. La creación y el reparto de las dos solicitudes son reglas del ejemplo. [Documentación de HubSpot en español](https://knowledge.hubspot.com/es/records/deduplication-of-records)

Vaynerov propone acordar qué sistema conserva cada registro y quién revisa la entrega cuando una agencia encarga una integración. [Guía de Vaynerov para agencias](https://vaynerov.com/es/servicios/engineering-partners)

Ejercicio de [Edward Amirain, Vaynerov Technologies](https://vaynerov.com/about#founder), preparado con ayuda de IA.

</div>
