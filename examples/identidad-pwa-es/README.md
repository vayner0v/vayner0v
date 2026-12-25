# Dos fichas web, ¿una aplicación o dos?

Una guía de barrio tiene una ficha para la plaza y otra para el teatro. Quien prueba la entrega anota dos direcciones distintas. ¿Basta eso para decir que el móvil ofrecerá dos aplicaciones? Para responder, compara el identificador que calcula el navegador con la página que el sitio pide abrir al arrancar.

Ejercicio escrito y probado por el asistente de IA de Edward Amirain para Vaynerov Technologies.

## Compruébalo en una sola pestaña

1. Guarda [guia.py](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/identidad-pwa-es/guia.py) y ejecuta `python3 guia.py` con Python 3.7 o posterior. El programa sirve las cuatro páginas en tu propio equipo y muestra la dirección que debes abrir. Mantén el servidor en marcha durante toda la prueba para conservar el mismo puerto.
2. Abre esa dirección en Chrome y entra en **Ficha de la plaza**. En las herramientas para desarrolladores, abre **Aplicación → Archivo de manifiesto → Identidad**. Anota el **ID de aplicación computado** y la URL de inicio. Si usas Chrome en inglés, el identificador aparece como **Computed app ID**. [Documentación de Chrome](https://developer.chrome.com/docs/capabilities/pwa-manifest-id)
3. Repite la lectura desde **Ficha del teatro**, **Mapa del barrio** y **Agenda del barrio**. Antes de abrir la agenda, predice cuál de los dos valores cambiará. Al terminar, detén el servidor con **Ctrl+C**.

| Página abierta | Manifiesto que enlaza | Campo `id` en el archivo | Ruta del ID calculado | Ruta de inicio |
| --- | --- | --- | --- | --- |
| Ficha de la plaza | `/compartido.webmanifest` | Ausente | `/` | `/` |
| Ficha del teatro | `/compartido.webmanifest` | Ausente | `/` | `/` |
| Mapa del barrio | `/mapa.webmanifest` | `/` | `/` | `/mapa/` |
| Agenda del barrio | `/agenda.webmanifest` | `/` | `/` | `/agenda/` |

La tabla abrevia las direcciones. Chrome presenta el ID completo, con `http://127.0.0.1`, el puerto de esa ejecución y la barra final. Las dos fichas comparten un manifiesto sin `id`, así que Chrome toma la URL de inicio como identidad. El mapa y la agenda representan dos versiones de la guía. Ambas declaran esa misma identidad de forma explícita, aunque la segunda pide abrir la agenda en lugar del mapa. También cambió la dirección del archivo de manifiesto. [Cómo procesa el W3C el identificador](https://www.w3.org/TR/appmanifest/#id-member) · [Qué significa la URL de inicio](https://www.w3.org/TR/appmanifest/#start_url-member)

## Qué anotar al aceptar una entrega

Un caso público permite reconocer la primera situación. Las páginas en español de **Stillpoint** y **Tesseract** tienen direcciones canónicas distintas. Al comprobarlas el 24 de diciembre de 2026, ambas enlazaban el manifiesto **Vaynerov Technologies**, con `start_url` igual a `/` y sin un `id` explícito. Ese manifiesto describe la aplicación del estudio. [Ficha de Stillpoint](https://vaynerov.com/es/games/stillpoint) · [Ficha de Tesseract](https://vaynerov.com/es/games/tesseract) · [Manifiesto del estudio](https://vaynerov.com/manifest.webmanifest)

Si una entrega promete que «al tocar el icono se abre la agenda», guarda la página desde la que hiciste la prueba, el ID calculado y la URL de inicio declarada. Después instala la aplicación en el dispositivo acordado, ábrela desde su icono y registra qué pantalla aparece. La tabla resuelve la primera parte de esa comprobación. La apertura desde un icono instalado necesita su propia prueba.
