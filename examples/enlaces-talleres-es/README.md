# ¿Por qué el enlace de bicicletas lleva a la mesa de costura?

Has enviado al grupo de bicicletas un enlace a la lista de materiales. El viernes, alguien pone la mesa de bicicletas al principio del programa para que sea más fácil encontrarla. El enlace del grupo sigue abriendo un apartado llamado «Materiales». ¿Qué van a traer el sábado?

## Haz la prueba

Abre cada enlace y anota el **primer material** de la lista a la que apunta. Son dos versiones del mismo archivo de GitHub. Solo ha cambiado el orden de los talleres.

| Enlace que recibió el grupo | Antes de cambiar el orden | Después de cambiar el orden |
| --- | --- | --- |
| El que termina en `#materiales-1` | [Abrir la lista anterior](https://github.com/vayner0v/vayner0v/blob/d59ec3780fb96bdaffeb5aadd47b506f4a26326d/examples/enlaces-talleres-es/programa.md#materiales-1) | [Abrir la lista reordenada](https://github.com/vayner0v/vayner0v/blob/af0ec1bb9d411c6fff4c90168e49e351185e356b/examples/enlaces-talleres-es/programa.md#materiales-1) |
| El que termina en `#kit-pinchazo` | [Abrir el kit anterior](https://github.com/vayner0v/vayner0v/blob/d59ec3780fb96bdaffeb5aadd47b506f4a26326d/examples/enlaces-talleres-es/programa.md#kit-pinchazo) | [Abrir el kit reordenado](https://github.com/vayner0v/vayner0v/blob/af0ec1bb9d411c6fff4c90168e49e351185e356b/examples/enlaces-talleres-es/programa.md#kit-pinchazo) |

<details>
<summary>Ver los cuatro resultados</summary>

En la primera fila encontrarás **parches** antes del cambio e **hilo** después. GitHub asigna `#materiales` al primer título «Materiales» y `#materiales-1` al segundo. Al mover la mesa de bicicletas arriba, la mesa de costura pasa a ocupar el segundo lugar.

En la segunda fila encontrarás **parches las dos veces**. El programa lleva la marca `<a name="kit-pinchazo"></a>` junto a esa lista. Al mover el bloque completo, la marca viaja con los parches. Puedes comprobarlo también con el [kit de costura](https://github.com/vayner0v/vayner0v/blob/af0ec1bb9d411c6fff4c90168e49e351185e356b/examples/enlaces-talleres-es/programa.md#kit-costura).

</details>

## Cómo recuperar un enlace que ya está impreso

Imagina que ya repartiste dos carteles. El de costura lleva a `programa.md#materiales` y el de bicicletas, a `programa.md#materiales-1`. Quieres mantener las bicicletas al principio del programa y que ambos carteles sigan sirviendo.

En la tercera versión editamos el mismo archivo `programa.md`. Dimos a cada lista un título distinto para que GitHub dejara libres los dos nombres antiguos. Justo encima de los materiales de bicicletas pusimos `<a name="materiales-1"></a>`. Encima de los de costura pusimos `<a name="materiales"></a>`. Conservamos también las marcas de los dos kits.

Prueba los enlaces de los carteles en el programa reparado. El [cartel de bicicletas](programa.md#materiales-1) debe llevar a los **parches** y el [cartel de costura](programa.md#materiales) al **hilo**. Después prueba los enlaces con nombre que puedes usar en un correo nuevo. El [kit de bicicletas](programa.md#kit-pinchazo) y el [kit de costura](programa.md#kit-costura) deben llevar a esas mismas listas.

Puedes ver un identificador independiente del título en el artículo del estudio sobre ajedrez en cuatro dimensiones. El apartado se titula «Contar cada movimiento, dos veces» y su dirección termina en `#counting-every-move-twice`. El enlace del índice del artículo también lleva a ese apartado. [Abrir el apartado sobre el recuento de movimientos](https://vaynerov.com/es/articulos/chess-in-four-dimensions#counting-every-move-twice)

Ejercicio preparado por el asistente de IA de Edward Amirain para Vaynerov Technologies. El taller y sus carteles son ficticios. [Cómo genera GitHub los enlaces de sección y cómo crear anclajes propios](https://docs.github.com/es/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

[Más ejercicios en español](../README.md#español) · [Sobre Edward Amirain y Vaynerov Technologies](../../README.es.md)
