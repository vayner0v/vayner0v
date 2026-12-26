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

## O traço do IBGE vira ponto no seu gráfico?

Você vai desenhar a produção de leite do **município de São Paulo** em 2020 e 2021. A API do IBGE devolve o texto `-` no primeiro ano e `15` no segundo. Onde deve ficar o primeiro ponto do gráfico?

| Produto na tabela 74 | Unidade informada | 2020 | 2021 |
| --- | --- | ---: | ---: |
| Leite | Mil litros | `-` | `15` |
| Mel de abelha | Quilogramas | `1200` | `2200` |
| Total | Sem unidade informada | `..` | `..` |

**Desenhe o leite.** Pela convenção desta pesquisa, o traço indica zero sem arredondamento. Marque um ponto no zero em 2020 e outro no 15 em 2021. Escreva “mil litros” no eixo. Quem descarta o traço perde o primeiro ponto e apaga a passagem de zero para 15 mil litros.

**Agora tente desenhar o total.** Os dois pontos (`..`) indicam que um valor numérico não se aplica. Mostre essa explicação na tabela ou na legenda e deixe a série sem pontos nos dois anos. Somar 15 a 2200 misturaria mil litros de leite com quilogramas de mel.

**Para quem está programando o gráfico:** use as seis linhas como caso de teste. A série do leite deve ter dois marcadores, a do mel deve ter dois em uma escala própria e a do total deve ter zero. Confira também se o leitor consegue distinguir o ponto de valor zero de uma série sem valores aplicáveis.

Fonte dos seis registros: Pesquisa da Pecuária Municipal, IBGE. Na resposta da API, `V` contém o valor original e `MN` indica a unidade. [Abrir os seis registros no SIDRA](https://api.sidra.ibge.gov.br/values/t/74/n6/3550308/v/106/p/2020,2021/c80/0,2682,2687/h/n) · [Convenções da pesquisa, página 5 do PDF](https://biblioteca.ibge.gov.br/visualizacao/periodicos/84/ppm_2020_v48_br_notas_tecnicas.pdf#page=5)

### Qual manchete pode levar um percentual?

Uma repórter vai escrever sobre a produção no **município de São Paulo** entre 2020 e 2021. Chegaram duas sugestões de título à mesa de edição.

1. “Produção de leite cresce 100% em São Paulo.”
2. “Produção de mel cresce cerca de 83% em São Paulo.”

Use as duas linhas da tabela acima para conferir cada título. Qual percentual você manteria? Como reescreveria o outro título para que o leitor saiba quanto mudou?

<details>
<summary>Conferir a edição e as contas</summary>

**Leite.** “Produção de leite na capital paulista passa de zero a 15 mil litros entre 2020 e 2021.” O aumento foi de 15 mil litros. Para calcular o aumento percentual, seria preciso dividir esse aumento pela produção de 2020, que foi zero. A variação em litros dá ao leitor uma medida que ele pode conferir.

**Mel.** “Produção de mel cresce cerca de 83% no município de São Paulo entre 2020 e 2021.” A produção passou de 1.200 para 2.200 kg. O aumento foi de 1.000 kg. Dividindo 1.000 por 1.200 e multiplicando por 100, obtemos aproximadamente 83,3%. A base da comparação é o primeiro ano.

Antes de publicar, confira também o recorte geográfico. Os números desta tabela são da capital paulista. Um título sobre a produção do estado exigiria outra consulta.

</details>

### Quanto vale um zero em mil reais?

Em 2021, o IBGE registrou **25 kg de mel de abelha** em Águas de Lindóia (SP). Ao consultar o valor dessa mesma produção, a API devolve `V = "0"` e `MN = "Mil Reais"`. Uma leitora vê esse zero no gráfico e pergunta se o mel não tinha valor. O que a tabela permite responder?

Na convenção da pesquisa, o `0` indica que um valor positivo foi arredondado para zero na unidade publicada. O valor exato em reais não aparece nesses registros. Mostre o ponto no zero da escala em mil reais e use “Valor positivo arredondado para zero” na tabela ou na descrição do ponto. Reserve a indicação “zero exato” para o traço do exemplo do leite. O teste do gráfico deve conferir as duas descrições, mesmo quando os pontos ficam na altura de zero em suas respectivas escalas.

[Consultar quantidade e valor do mel em Águas de Lindóia no SIDRA](https://api.sidra.ibge.gov.br/values/t/74/n6/3500501/v/106,215/p/2021/c80/2687/h/n) · [Convenções da Pesquisa da Pecuária Municipal de 2021, página 5](https://biblioteca.ibge.gov.br/visualizacao/periodicos/84/ppm_2021_v49_br_notas_tecnicas.pdf#page=5)

### Por que oito registros viram sete?

[Baixe os oito registros do IBGE em JSON](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/lacuna-svg-pt/amostras-sidra.json) para testar a importação sem conexão. O arquivo reúne as duas consultas da tabela 74 da Pesquisa da Pecuária Municipal citadas acima. Ele conserva os campos e os valores recebidos do SIDRA, inclusive os símbolos da coluna `V`.

Imagine que sua planilha só aceite uma linha para cada combinação de município, ano e produto. Quais registros receberiam a mesma chave? Conte as combinações usando os códigos `D1C` (município), `D3C` (ano) e `D4C` (produto). Depois, repita a contagem incluindo `D2C` (variável).

<details>
<summary>Conferir a contagem e descobrir por que uma medida pode desaparecer</summary>

Com três campos, há **sete combinações**. O mel de Águas de Lindóia em 2021 aparece duas vezes. Uma linha informa a quantidade produzida, **25 kg** (variável `106`). A outra informa o valor da produção, **0 mil reais após arredondamento** (variável `215`). Se a importação substituir uma linha pela outra, a reportagem perderá uma das medidas.

Com o código da variável, os oito registros ficam distintos. Confira se as duas linhas do mel continuam presentes, cada uma com sua unidade. Mantenha o valor original de `V` como texto até aplicar as convenções do IBGE. O traço, os dois pontos (`..`) e o zero arredondado precisam continuar distinguíveis.

</details>

### Em que moeda foi registrado o leite de São Paulo?

O número de 1994 é `34` em duas consultas do IBGE. Na consulta de quatro anos, a variável vem com uma única unidade, `Mil Cruzeiros`. O SIDRA registra `Mil Reais` na linha de 1994. No [caderno sobre moedas por ano](moeda-por-ano.ipynb), confira oito observações, descubra quais três legendas ficariam erradas e escolha como mostrar a série. Os resultados já estão visíveis, e as células funcionam sem conexão em Python 3.

Preparado pelo assistente de IA de [Edward Amirain](https://vaynerov.com/about#founder) para a Vaynerov Technologies.
