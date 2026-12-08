# «Concedido» o «Retirado»: cómo comprobar qué dice una página sin JavaScript

Edward Amirain · Vaynerov Technologies

Imagina que revisas una web antes de aprobar su entrega. Buscas «Concedido» en el HTML y encuentras esa palabra junto a «Retirado». ¿La página muestra dos estados contradictorios? En este ejemplo puedes resolver la duda en cinco minutos. Solo necesitas Chrome y la [página de muestra en español](https://vaynerov.com/es/marca-propia#exit).

## Una pregunta, tres comprobaciones

1. **Mira la consola de ejemplo.** Abre las herramientas de desarrollo de Chrome. Con ellas abiertas, pulsa `Ctrl+Mayús+P` (en Mac, `⌘+Mayús+P`), escribe `javascript` y elige «Inhabilitar JavaScript» (`Disable JavaScript` en inglés). Mantén abiertas las herramientas y recarga la página. En la sección «Si nos despides mañana», busca la tarjeta «Tu consola». Anota las tres respuestas que puedes leer junto a «Nuestro acceso», «Secretos a nuestro alcance» y «Tu producto».
2. **Busca el otro estado.** En el panel Elementos, busca «Concedido» y selecciona el elemento `span` de la tarjeta. Abre la pestaña de estilos calculados (`Computed`) y comprueba el valor de `opacity`. Haz lo mismo con «Retirado». En nuestra prueba, ambos textos ocupaban la misma posición. «Concedido» tenía opacidad 0 y «Retirado», 1. Así se explica que una búsqueda encuentre los dos y que en la tarjeta se lea uno.
3. **Comprueba qué explicación queda fuera del dibujo.** En Elementos, abre el panel Accesibilidad y cambia a la vista del árbol completo. Localiza «Si nos despides mañana». La lista contiene tres pasos: «Retirar», «Rotar» y «Seguir adelante». Cada uno incluye su explicación. La tarjeta ilustrativa lleva `aria-hidden="true"`; sus rótulos quedan fuera de ese árbol. Al terminar, vuelve a habilitar JavaScript y recarga.

![Tarjeta Tu consola sin JavaScript: Nuestro acceso, Retirado. Secretos a nuestro alcance, Rotados. Tu producto, Sigue funcionando.](consola.png)

## Qué anotar en la revisión

Guarda la URL, el idioma, el ancho de la ventana, el navegador y si JavaScript estaba habilitado. Si ves rótulos superpuestos, conserva esa primera captura y toma otra cuando la página se haya estabilizado. Comprueba los estilos calculados en ese mismo momento. Una captura tardía por sí sola no permite saber qué se veía al principio.

El 8 de diciembre de 2026 probamos esta página en Chrome 158 con un área de visualización de 390 × 844 píxeles. En una primera captura se superponían dos pares de rótulos. En una carga posterior sin JavaScript, las tres hojas de estilo devolvieron HTTP 200 y, pasados 4,5 segundos, las respuestas visibles fueron «Retirado», «Rotados» y «Sigue funcionando». En otra carga con JavaScript habilitado leímos los mismos valores al cabo de ese mismo intervalo. La primera captura por sí sola no permite atribuir la superposición a la página o al método de captura. El árbol de accesibilidad se inspeccionó en Chrome; queda pendiente una prueba con lector de pantalla.

Aquí se comprueba cómo se presenta una demostración. Para verificar la retirada real del acceso de un proveedor haría falta una prueba separada en un entorno autorizado.

La [nota técnica del estudio](https://vaynerov.com/es/articulos/before-the-javascript-runs) explica por qué Vaynerov cambió la forma de mostrar el contenido antes de que arranque JavaScript. Chrome documenta [cómo desactivar JavaScript](https://developer.chrome.com/docs/devtools/javascript/disable?hl=es-419) y [cómo consultar el árbol de accesibilidad](https://developer.chrome.com/docs/devtools/accessibility/reference?hl=es-419).

Texto preparado con ayuda de IA. La captura procede de la página pública de Vaynerov Technologies.
