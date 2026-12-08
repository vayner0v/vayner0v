# ¿Qué proyectos cambiarán de responsable?

[Edward Amirain · Vaynerov Technologies](https://vaynerov.com/es/about#founder)

Marcas dos proyectos para asignárselos a Lucía. Antes de confirmar, cambias de distrito para consultar otro expediente. Al volver, ¿siguen marcados aquellos dos proyectos? Esa pequeña decisión de diseño importa cuando una sola pulsación puede cambiar varias fichas.

**Prueba de cinco minutos para quienes diseñan o revisan herramientas internas.** [Descarga el ejercicio](https://github.com/vayner0v/vayner0v/raw/refs/heads/main/examples/reasignacion-por-distrito/asignacion.html), guarda el archivo como `asignacion.html` y ábrelo en tu navegador. Los cuatro proyectos y los tres nombres son ficticios. Puedes repetir las pruebas con **Reiniciar ejercicio**.

## 1. Interrumpe un cambio

En **Distrito Norte**, marca **N-14 Biblioteca** y **N-27 Taller**. Elige **Lucía Vega** y pulsa **Revisar cambios**. Busca los dos identificadores, el nombre de quien lleva cada proyecto y el de quien lo recibiría.

Sin confirmar, cambia a **Distrito Sur**. La vista previa se cierra y las dos fichas del sur aparecen sin marcar. Vuelve al norte. Biblioteca sigue a cargo de Ana Sol y Taller sigue a cargo de Luis Gil. Hasta aquí solo has preparado un cambio.

## 2. Marca dos proyectos y cambia solo uno

En **Distrito Sur**, marca **S-08 Archivo** y **S-19 Mercado**. Elige **Ana Sol**. Antes de revisar, anota cuántas fichas esperas que cambien y el identificador de cada una.

| Proyecto | Responsable inicial | Resultado esperado al confirmar |
| --- | --- | --- |
| S-08 Archivo | Luis Gil | Pasa a Ana Sol |
| S-19 Mercado | Ana Sol | Sigue con Ana Sol |

Pulsa **Revisar cambios** y luego **Confirmar reasignación**. El aviso debe indicar **un proyecto reasignado** y nombrar **S-08**. Si informara de dos, estaría contando casillas marcadas. Vuelve al norte y comprueba que sus dos responsables siguen siendo los mismos.

## Una pregunta para la revisión de diseño

¿Qué necesitaría ver otra persona para comprobar el resultado mañana? En el ejercicio, el aviso identifica el distrito, el nuevo responsable y la ficha que cambió. En un sistema compartido, el equipo tendría que decidir cómo conservar ese historial y cómo gestionar cambios simultáneos. Aquí todo sucede en la memoria del navegador. Recargar la página devuelve los cuatro proyectos a su estado inicial.

La idea parte de dos necesidades publicadas por el [Departamento de Transporte de Florida](https://vendor.myfloridamarketplace.com/search/bids/detail/17358). En la hoja *Administration* de su cuestionario PSEE, ADM-003 trata la reasignación de varios proyectos y ADM-008 delimita el ámbito de los administradores de distrito. La selección, la vista previa y las fichas son ejemplos creados por Vaynerov. El selector de distrito permite explorar ambos casos con fines didácticos. En producción, los permisos se verifican en el servidor.

En [Nuestro sitio contaba tres historias de proceso. Ahora, una.](https://vaynerov.com/es/articles/three-process-stories-now-one), el estudio explica por qué contar pasos no basta para comprobar un proceso. En esta prueba, la pregunta es parecida. ¿Puedes identificar las fichas que cambiaron?

Preparado con asistencia de IA.
