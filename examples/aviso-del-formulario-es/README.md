# El código ya es correcto. ¿Por qué sigue apareciendo el aviso?

Una persona intenta apuntarse a una mesa en un taller bilingüe. La tarjeta de la mesa dice **M7**, pero el formulario muestra **M8**. El aviso inicial es correcto. ¿Qué debería pasar con él si la persona cambia de idioma? ¿Y si después corrige el código?

**[Descargar la prueba para usarla sin conexión](https://github.com/vayner0v/vayner0v/raw/refs/heads/main/examples/aviso-del-formulario-es/prueba.html).** Guarda el archivo como `prueba.html` y ábrelo en un navegador con JavaScript activado. Si GitHub muestra el código, usa «Download raw file» en la [vista del archivo](prueba.html). Solo necesitas los dos códigos del ejemplo. No hay que registrarse ni enviar ningún dato.

## Haz dos pasadas

1. Empieza con **A · Conserva el aviso inicial**. Pulsa **Check** con M8. Deja el código tal cual y cambia el idioma del formulario a español. Lee el botón y el aviso en voz alta. ¿Cambiaron los dos?
2. Cambia M8 por **M7** y pulsa **Comprobar**. Fíjate en si el campo admite ese valor, además de leer el mensaje.
3. Elige **B · Actualiza el aviso**. Volverás a M8 en inglés. Repite las dos comprobaciones.

<details>
<summary>Comparar con los resultados de la prueba</summary>

| Momento | Versión A | Versión B |
| --- | --- | --- |
| M8 al pulsar «Check» | Rechaza M8 y muestra el aviso en inglés. | Rechaza M8 y muestra el aviso en inglés. |
| Cambio a español, todavía con M8 | El botón dice «Comprobar». El aviso sigue en inglés. | El botón y el aviso pasan al español. |
| M7 al pulsar «Comprobar» | Rechaza M7 y conserva el aviso en inglés. | Al escribir M7, el campo ya lo admite y el aviso desaparece antes de pulsar el botón. |

En la primera versión, el programa guarda un mensaje mediante `setCustomValidity()` y lo deja en el campo. El navegador sigue considerando el campo inválido mientras ese mensaje contenga texto. En la segunda, el programa vuelve a evaluar el código al editarlo o cambiar de idioma. Si M7 coincide, borra el error con una cadena vacía. El aviso que ves en la prueba procede de `validationMessage`.

</details>

Para revisar un formulario de tu equipo, elige un error que puedas provocar con datos ficticios en una copia de prueba. Antes de cambiar el valor, cambia solo el idioma. Después corrige el dato. Así podrás registrar por separado el idioma del aviso y si el formulario reconoce la corrección.

El estudio cuenta cómo organiza sus [páginas y textos en seis idiomas](https://vaynerov.com/es/articulos/six-languages-one-codebase). Este taller usa un formulario ficticio y dos mensajes escritos para el ejercicio. La [referencia de MDN](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/setCustomValidity) explica cómo se asigna y se borra el error personalizado.

Preparado y probado por el asistente de IA de Edward Amirain para Vaynerov Technologies. Prueba realizada sin conexión con Chrome 159 en macOS el 31 de diciembre de 2026.
