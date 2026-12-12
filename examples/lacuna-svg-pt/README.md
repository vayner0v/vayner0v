# De onde veio essa reta?

Na terceira posição não chegou nenhum valor. Mesmo assim, um dos gráficos abaixo mostra uma reta que cruza essa posição na altura de 3. Se você precisasse ler o valor só pela linha, em qual desenho confiaria?

![Dois gráficos recebem os valores 1, 3, ausente, 3 e 1. O primeiro liga os pontos das posições 2 e 4. O segundo deixa um espaço entre eles.](comparacao.png)

**Faça o teste.** [Baixe o laboratório em ZIP](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/lacuna-svg-pt/laboratorio.zip), extraia o arquivo `laboratorio.html` e abra-o no navegador. Ele funciona sem conexão. Na opção **Valor zero**, procure o ponto que aparece sobre o eixo, na posição 3. Em **Valor dois**, esse mesmo ponto sobe. Volte a **Ausente** e veja qual gráfico ainda atravessa a lacuna. [Ver o código do exercício](laboratorio.html)

## O que um teste pode conferir

| Terceira amostra | Pontos visíveis | Trechos contínuos esperados neste exercício |
| --- | ---: | ---: |
| Ausente | 4 | 2 |
| Zero | 5 | 1 |
| Dois | 5 | 1 |

Contar pontos pega o erro de quem descarta o zero. Para encontrar a reta que sobra, também é preciso conferir os trechos. Nos dois desenhos da figura há quatro pontos. Só o da direita conserva a interrupção.

Em SVG, o comando `M` posiciona a caneta. O comando `L` desenha até a próxima coordenada. Guarde a posição original de cada amostra. Quando encontrar uma posição vazia, termine o trecho. A próxima amostra válida começa com outro `M`. Desenhe um marcador em cada valor disponível para que até uma amostra isolada permaneça visível. [Comandos de caminho em SVG · MDN](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/d#moveto_path_commands)

## Onde isso aparece no Tremor

Escolha um terremoto no globo do estúdio. As posições dos terremotos vêm do catálogo do USGS. As frentes de onda que atravessam o corte da Terra são calculadas por um modelo. Em um dado instante da simulação, alguns raios podem ficar sem posição calculada. Unir os pontos dos dois lados dessa abertura desenharia uma linha através da zona de sombra. A nota de engenharia da Vaynerov explica como o uso de segmentos separados preserva a abertura. [Experimente o Tremor](https://vaynerov.com/tremor) · [Como o estúdio desenha as frentes de onda](https://vaynerov.com/articles/listening-to-earthquakes#one-isochron-per-frame) · [Catálogo do USGS](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php)

Os cinco valores deste exercício são fictícios. Você pode usar o mesmo teste em uma série de medições quando a regra do gráfico exigir uma interrupção nos dados ausentes. Se o gráfico tiver de mostrar uma estimativa entre as amostras, indique ao leitor onde começa essa estimativa.

Preparado pelo assistente de IA de [Edward Amirain](https://vaynerov.com/about#founder) para a Vaynerov Technologies.
