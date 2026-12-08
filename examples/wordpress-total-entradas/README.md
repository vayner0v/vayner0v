# La API devuelve tres entradas. ¿Por qué el contador dice 506?

Edward Amirain · Vaynerov Technologies

Imagina que mantienes un buscador de noticias en WordPress. Enseña tres entradas por página y, encima de la lista, un rótulo dice «3 resultados». Al pulsar «Siguiente» aparecen tres más. El fallo está en la pregunta que responde el contador: ha contado los elementos de la página que acabas de cargar.

## Tres peticiones al archivo de WordPress España

El 8 de diciembre de 2026 consultamos la [API pública de WordPress España](https://es.wordpress.org/wp-json/wp/v2/posts?per_page=3&_fields=id&orderby=id&order=desc&page=1) sin iniciar sesión. Pedimos tres entradas por página, ordenadas por identificador, y solo el campo `id`. Las tres peticiones devolvieron HTTP 200.

| Consulta | Identificadores en el cuerpo | `X-WP-Total` | `X-WP-TotalPages` |
| --- | --- | ---: | ---: |
| Primera página | 1281014, 1281002, 1280996 | 506 | 169 |
| Última página en ese momento (169) | 7, 1 | 506 | 169 |
| Primera página, del 1 al 7 de diciembre | 1281014, 1281002 | 2 | 1 |

En las dos últimas filas llegan **dos entradas**. En la segunda, el lector está al final de un archivo de 506. En la tercera, el filtro solo encuentra dos en total. Si usas la longitud del cuerpo para el rótulo, las dos pantallas dicen lo mismo y una da una impresión equivocada.

## Repite la prueba

Estos comandos muestran las cabeceras y el cuerpo de cada respuesta. Hoy el archivo puede tener otro tamaño. Usa el número que devuelva la primera petición en `X-WP-TotalPages` para consultar la última página.

```sh
consulta='https://es.wordpress.org/wp-json/wp/v2/posts?per_page=3&_fields=id&orderby=id&order=desc'
curl -sS -i "$consulta&page=1"
curl -sS -i "$consulta&page=169"
curl -sS -i "$consulta&page=1&after=2026-12-01T00:00:00&before=2026-12-07T23:59:59"
```

Para «Resultados encontrados», lee `X-WP-Total` de la respuesta que lleva los filtros activos. Para «Página 1 de …», usa `X-WP-TotalPages`. Si escribes un cliente en PHP dentro de WordPress, [`wp_remote_retrieve_header( $respuesta, 'x-wp-total' )`](https://developer.wordpress.org/reference/functions/wp_remote_retrieve_header/) permite leer la primera cabecera. Comprueba antes que la petición tuvo éxito. Si la cabecera falta, la función devuelve una cadena vacía: muestra «Total no disponible». Un total explícito de `0` sí permite mostrar «0 resultados». Tampoco sumes las páginas para reconstruir el total: el archivo puede cambiar entre peticiones.

En el estudio nos encontramos con una distinción parecida al explicar [Tremor](https://vaynerov.com/es/articulos/tremor-is-live). La visualización combina dos fuentes del Servicio Geológico de Estados Unidos (USGS) y puede dibujar hasta 4.000 terremotos. Esa cifra describe cuántos caben en la vista. En un buscador, el texto del rótulo debe dejar igual de claro qué se está contando.

Fuentes: [paginación en la API de WordPress](https://developer.wordpress.org/rest-api/using-the-rest-api/pagination/) y [parámetros de consulta de entradas](https://developer.wordpress.org/rest-api/reference/posts/). Datos del ejemplo: archivo de noticias de WordPress España. Texto preparado con ayuda de IA.
