<div lang="es">

# Edward Amirain · Vaynerov Technologies

Soy Edward Amirain, ingeniero de software. Fundé Vaynerov Technologies en enero de 2024. Desarrollamos aplicaciones web y móviles y herramientas de IA aplicada. Si tu agencia se encarga del diseño y el cliente necesita conectar su web con los sistemas que ya usa, la [guía para agencias](https://vaynerov.com/es/servicios/engineering-partners) explica qué conviene acordar antes de empezar. [Sobre el estudio y su fundador](https://vaynerov.com/es/sobre-nosotros#founder)

[Ejercicios en español](examples/README.md#español)

## Una pregunta antes de pedir presupuesto

Imagina que una tienda envía un pedido en dos paquetes. El primero llega al cliente y el segundo vuelve al almacén. ¿Qué debe aparecer en la cuenta del comprador cuando abre ese pedido? ¿Qué necesita ver la persona que atiende su llamada?

Para comprobar que el sistema muestra bien el pedido, ábrelo en ambas pantallas. El comprador debería distinguir qué artículo llegó y cuál sigue pendiente. Atención al cliente debería ver además qué paquete volvió al almacén para poder localizarlo. Si vas a pedir presupuesto para algo parecido, lleva un pedido ficticio y anota lo que cada persona debe poder comprobar. Puedes [contarnos ese caso en español](https://vaynerov.com/es/contacto).

## ¿Se puede acortar el título de la pestaña sin cambiar el titular?

Abre el anuncio de lanzamiento de Vaynerov en español. La pestaña del navegador empieza por «Ya en línea». El titular de la página empieza por «El sitio ya está en línea». ¿Qué versión ofrece la página a las redes sociales? [Anuncio en español](https://vaynerov.com/es/articulos/the-site-is-live) · [El mismo anuncio en inglés](https://vaynerov.com/articles/the-site-is-live)

Si el enlace en inglés vuelve a mostrar el texto en español, abre el selector «ES» de la cabecera y elige «English».

En el código fuente de cada página, busca `<title>` para la pestaña, `<h1` para el titular y `property="og:title"` para el título que el sitio propone al compartir el enlace. El 21 de diciembre de 2026 contamos los puntos de código Unicode de cada texto, incluidos los espacios.

| Versión | Pestaña (`title`) | Titular (`h1`) | Al compartir (`og:title`) |
| --- | ---: | ---: | ---: |
| Español | 59 | 73 | 73 |
| Inglés | 64 | 64 | 64 |

En español, el titular y el título para compartir coinciden palabra por palabra. En inglés coinciden los tres. La página de resultados de Google puede mostrar otro título. [Cómo elige Google los títulos de sus resultados](https://developers.google.com/search/docs/appearance/title-link?hl=es)

**Prueba para una demostración del gestor de contenidos.** En una copia de prueba, anota los seis textos y pide que cambien el título de la pestaña española a «Precios del estudio». Guarda y vuelve a abrir ambas páginas. La prueba pasa si la pestaña española muestra el nuevo texto y los otros cinco conservan exactamente sus palabras.

Comprobación y ejercicio del asistente de IA de Edward Amirain para Vaynerov Technologies. El estudio explica por qué separó estos campos en seis idiomas. [Artículo de ingeniería de Vaynerov](https://vaynerov.com/es/articulos/seventy-characters-six-languages)

## Trabajo que puedes explorar

- **Antes de recibir un sistema de cotizaciones.** Compara tres versiones de la misma oferta. A mediodía dos de ellas coinciden. [La prueba del último segundo en Bogotá](worksheets/cotizacion-vigente-es.md) revela cuál respeta todo el plazo prometido al cliente.
- **Una plataforma en uso.** Para White Knight Auction diseñamos, construimos y gestionamos el catálogo, la sala de pujas y las herramientas de la oficina. El [caso de la casa de subastas](https://vaynerov.com/es/trabajos/white-knight-auction) recorre el camino de un lote hasta la factura.
- **Una prueba para ventas y soporte.** Dos formularios asignan el número 017 a solicitudes diferentes de una misma persona. Una de ellas llega dos veces. En el [ejercicio de integración con un CRM](examples/solicitudes-crm-es/README.md) puedes comprobar qué debería recibir cada equipo ejecutando un ejemplo en SQLite con datos ficticios.
- **Geofísica en el aula.** ¿A qué profundidad comenzaron los sismos de Reyes e Iquique? Ambos tuvieron una magnitud de 8,2. La [hoja para imprimir en A4](worksheets/dos-sismos-profundidad-es.pdf) incluye una escala para dibujar los dos hipocentros y una clave docente en la segunda página. El [cuaderno en español](https://gist.github.com/vayner0v/55b16e4cda1d90a431dc6268756f32c9) permite repetir la comparación con Python.
- **Un ejercicio para quienes trabajan con mapas.** El catálogo del Servicio Geológico de Estados Unidos (USGS) conserva dos estimaciones del mismo sismo cerca de Illapel, Chile. La [práctica con los registros de Illapel](examples/illapel-revisiones-es/README.md) muestra cómo distinguir una revisión de un segundo terremoto. En [Tremor](https://vaynerov.com/es/tremor), el proyecto del estudio, puedes explorar sismos recientes y sus profundidades.

Para seguir el diario de ingeniería del estudio en inglés, añade [su canal RSS](https://vaynerov.com/articles/rss.xml) a tu lector. Allí puedes leer completos los diez artículos más recientes.

Presentación preparada con ayuda de IA. [English](README.md) · [Français](README.fr.md) · [简体中文](README.zh-CN.md) · [Deutsch](README.de.md)

</div>
