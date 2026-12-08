# ¿Cómo desaparecen 142 relámpagos al filtrar una tabla?

**Edward Amirain · Vaynerov Technologies**

Estás preparando un gráfico de energía óptica. El archivo de GOES-19 para el 1 de agosto de 2025 a las 12:00:00 UTC contiene 142 registros de relámpagos. Aplicas el intervalo de valores válidos de la columna de energía y te quedas con **cero filas**. Antes de publicar un mapa vacío, ¿qué comprobarías?

Abre la variable `flash_energy` con un lector que muestre los datos en bruto. Estas son tres pistas del propio archivo.

| Lo que lees | Lo que significa |
| --- | --- |
| `int16` | El lector presenta cada conjunto de 16 bits como un entero con signo. |
| `_Unsigned = "true"` | Para esta variable, hay que interpretar esos mismos bits como un entero sin signo. |
| `valid_range = [0, -6]`, `_FillValue = -1` | Los límites y el código reservado para un dato ausente también están empaquetados. |

**Prueba en papel.** El límite superior tiene los bits `1111 1111 1111 1010`. ¿Qué número representan si todos los bits cuentan para la magnitud? ¿Pasaría el valor bruto `1418` el filtro?

<details>
<summary>Ver la solución y comprobar un registro</summary>

El límite es **65 530**. El código reservado para un dato ausente es **65 535**. Si comparas cada valor con el intervalo de 0 a −6, ninguno pasa. Si interpretas los límites sin signo y excluyes el código reservado, pasan **los 142 valores**. En este archivo los valores brutos de energía van de 3 a 3186. El fallo está en la lectura del límite superior, aunque ninguno de los valores medidos parezca negativo.

Busca el relámpago **22336** en este archivo. Su código de energía es **1418**. Una vez validado el código, multiplícalo por el atributo `scale_factor` y suma `add_offset`. El resultado, redondeado, es **1418,28 femtojulios** (1 fJ = 10⁻¹⁵ J). Es la energía óptica recibida por el instrumento. El valor no indica cuánta energía liberó una descarga en tierra.

</details>

## Reproducir la comprobación

Guarda el [archivo original de NOAA (406 KiB)](https://noaa-goes19.s3.amazonaws.com/GLM-L2-LCFA/2025/213/12/OR_GLM-L2-LCFA_G19_s20252131200000_e20252131200200_c20252131200223.nc) como `observacion.nc`. Descarga [comprobar.py](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/energia-glm-es/comprobar.py) en la misma carpeta. Con Python 3 y el paquete `h5py` instalado, ejecuta:

```sh
python3 comprobar.py observacion.nc
```

El programa verifica la huella del archivo antes de comparar las dos lecturas. Utiliza `h5py` para leer los enteros almacenados. Si tu lector de netCDF ya convierte los enteros y aplica la escala automáticamente, trabaja con los valores que devuelve. Aplicar la escala dos veces daría un valor de energía incorrecto. La calidad se comprueba por separado. En este archivo, 129 registros tienen el indicador de calidad 0 y los otros 13 tienen el indicador 3.

**Para seguir explorando.** En [Project Arc](https://vaynerov.com/es/arc) puedes elegir una tormenta y examinar los grupos ópticos que forman un relámpago. [La nota del estudio](https://vaynerov.com/es/articulos/arc-is-live) explica cómo se leen los archivos de NOAA y qué mide el mapa. La ventana que muestra Arc cambia con el tiempo; este ejercicio usa un archivo histórico fijo.

Datos de NOAA, instrumento *Geostationary Lightning Mapper*. [Documentación del producto](https://www.ncei.noaa.gov/products/goes-terrestrial-weather-abi-glm) · [Convenciones de netCDF para datos empaquetados](https://docs.unidata.ucar.edu/nug/current/best_practices.html). Ejercicio preparado con ayuda de IA y comprobado con el archivo enlazado.
