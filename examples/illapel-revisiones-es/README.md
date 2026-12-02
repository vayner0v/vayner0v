# Illapel: dos magnitudes y dos relojes para un mismo sismo

**Una lectura de datos para quienes editan mapas, gráficos o noticias sobre sismos.** Edward Amirain · Vaynerov Technologies.

Dos registros del sismo del 16 de septiembre de 2015 cerca de Illapel, Chile, dan horas y magnitudes distintas. Antes de dibujar dos puntos en un mapa, mira tres campos del catálogo del Servicio Geológico de Estados Unidos (USGS). Ambos registros llevan la misma fuente (`us`), el mismo tipo de producto (`origin`) y el mismo código (`us20003k7a`). Son dos versiones de una estimación del mismo sismo.

| Versión | Hora estimada de inicio del sismo (UTC) | Creación de la versión (UTC) | Magnitud y método en el registro |
| --- | --- | --- | --- |
| A | 22:54:30.550 | 23:12:58.040 | 7,9 (`mwp`) |
| B | 22:54:31.290 | 23:22:49.040 | 8,3 (`mww`) |

La estimación del inicio de la ruptura se desplazó **0,740 segundos**. Entre la creación de A y la de B transcurrieron **9 minutos y 51 segundos**. En el archivo, la primera hora está en `properties.eventtime`; la segunda se obtiene de `updateTime`, expresado en milisegundos desde el 1 de enero de 1970 a las 00:00 UTC. Si citas la magnitud, conserva también su tipo: en estas dos soluciones cambian tanto el valor como el método.

## Una prueba para tu mapa

Imagina que llegan tres mensajes en orden **B, A, B**. Los valores son reales; el orden de entrega es un ejemplo inventado. ¿Qué magnitud dejarías en pantalla después de cada mensaje? ¿Cuántas versiones distintas guardarías?

| Mensaje recibido | Magnitud visible | Versiones en el archivo |
| --- | --- | ---: |
| B | 8,3 (`mww`) | 1 |
| A, con retraso | 8,3 (`mww`) | 2 |
| B, repetido | 8,3 (`mww`) | 2 |

A aporta una versión histórica que faltaba. Para este producto, la vista conserva la versión con el mayor `updateTime` y el archivo guarda cada versión una sola vez. El ejemplo compara únicamente las dos actualizaciones de la tabla. El catálogo completo incluye otras soluciones y USGS aplica sus propias reglas para elegir el producto preferido de un evento.

## Reprodúcelo

Guarda [comprobar.py](comprobar.py) y [versiones.json](versiones.json) en la misma carpeta. Con Python 3.8 o posterior, ejecuta `python3 comprobar.py`. Funciona sin conexión y muestra las dos diferencias de tiempo y las tres entregas.

Para cotejar los datos, guarda la [respuesta del catálogo USGS con las versiones anteriores](https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&eventid=us20003k7a&includesuperseded=true) como `catalogo.json` y ejecuta `python3 comprobar.py catalogo.json`. El programa busca las dos revisiones por fuente, tipo, código y marca de actualización, y compara todos los campos del extracto con la respuesta de USGS.

La [ficha de Illapel](https://earthquake.usgs.gov/earthquakes/eventpage/us20003k7a) recoge el evento; USGS explica [cómo identifica y selecciona sus productos](https://earthquake.usgs.gov/data/catalog/products.php). [Project Tremor](https://vaynerov.com/es/tremor), de Vaynerov Technologies, permite explorar sismos recientes y sus profundidades. Los registros históricos de esta práctica proceden de USGS. [Edward Amirain, fundador del estudio](https://vaynerov.com/about). Guía y código preparados con asistencia de IA.
