# Edward Amirain · Vaynerov Technologies

Fundei a [Vaynerov Technologies](https://vaynerov.com/pt/sobre-nos) em janeiro de 2024. Desenvolvemos aplicativos, plataformas web e integrações. Também trabalhamos com agências que entregam o software com a própria marca.

[Conheça um projeto do estúdio](https://vaynerov.com/pt/projetos/white-knight-auction) · [Converse com a gente sobre seu projeto](https://vaynerov.com/pt/contato)

[Exercícios em português](examples/README.md#português)

## Três pedidos, três CNPJs. Dá para aprovar a migração?

Você está conferindo a troca do sistema de compras. A importação terminou sem erros. Os três pedidos chegaram, os três CNPJs também, e os dígitos verificadores conferem. O sistema novo mostra os pedidos em outra ordem.

**Antes de liberar as compras, confira qual estabelecimento vai receber cada pedido. Quais linhas você corrigiria?**

| Pedido na origem | CNPJ do fornecedor |
| --- | --- |
| 41 | `01.234.567/0001-95` |
| 42 | `01.234.567/B001-70` |
| 43 | `01.234.567/M001-70` |

| Pedido no destino | CNPJ do fornecedor |
| --- | --- |
| 43 | `01.234.567/B001-70` |
| 41 | `01.234.567/0001-95` |
| 42 | `01.234.567/M001-70` |

Os pedidos e os identificadores foram montados para o exercício. Não houve consulta cadastral.

<details>
<summary>Conferir a resposta</summary>

O pedido **42** deveria ir para o estabelecimento `B001` e o **43** para o `M001`. Os CNPJs desses dois pedidos foram trocados. O 41 está certo.

Se você ordenar só a coluna de CNPJs nas duas listas, vai encontrar os mesmos três valores. Use o número do pedido para localizar a linha correspondente e compare o CNPJ inteiro. A raiz `01.234.567` é a mesma nos três casos.

</details>

<details>
<summary>Por que os CNPJs dos estabelecimentos B001 e M001 têm os mesmos dígitos verificadores?</summary>

No [cálculo da Receita Federal](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/documentos-tecnicos/cnpj/manual-dv-cnpj.pdf), a letra B vale 18 e a M vale 29. A diferença é 11. Como a letra ocupa a mesma posição nos dois CNPJs, a troca altera a soma de cada etapa por um múltiplo de 11. O resto da divisão por 11 continua igual. Nos dois exemplos, o primeiro dígito verificador é 7 e o segundo é 0.

Há outro jeito de perder a distinção. Uma rotina que apaga tudo o que não é algarismo elimina o B e o M. Sobram os mesmos 13 algarismos nos dois casos.

</details>

<details>
<summary>Testar a comparação em SQLite</summary>

Copie a consulta. Ela usa apenas os valores abaixo e não grava nada. Cada pedido deve aparecer uma única vez em cada sistema, com o mesmo CNPJ. Aqui o CNPJ já vem como texto sem a pontuação da máscara. O zero inicial e as letras fazem parte do valor.

```sql
WITH pedidos (sistema, pedido, cnpj) AS (
  VALUES
    ('origem',  41, '01234567000195'),
    ('origem',  42, '01234567B00170'),
    ('origem',  43, '01234567M00170'),
    ('destino', 43, '01234567B00170'),
    ('destino', 41, '01234567000195'),
    ('destino', 42, '01234567M00170')
)
SELECT pedido
FROM pedidos
GROUP BY pedido
HAVING SUM(sistema = 'origem') <> 1
    OR SUM(sistema = 'destino') <> 1
    OR COUNT(cnpj) <> 2
    OR COUNT(DISTINCT cnpj) <> 1
ORDER BY pedido;
```

A consulta retorna **42** e **43**. No destino, troque entre si os CNPJs dos pedidos 42 e 43 e execute a consulta de novo. O resultado fica vazio. Agora duplique a linha do pedido 41 no destino. O 41 deve aparecer.

Esta consulta pressupõe números de pedido preenchidos e estáveis. Ela compara os dois sistemas. Um erro idêntico nos dois lados pode passar despercebido, assim como um pedido ausente das duas listas.

</details>

### Um teste para pedir à equipe

Peça que mostrem, para cada pedido de uma amostra, o CNPJ do fornecedor antes e depois da importação. Inclua um CNPJ só com números, outro com letras e pelo menos um com zero inicial. Guarde a lista de origem para poder repetir a conferência.

Ao introduzir o CNPJ alfanumérico, a Receita Federal [preservou os CNPJs existentes](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/programas-e-atividades/cnpj-alfanumerico). A [primeira inscrição com letras](https://www.gov.br/fazenda/pt-br/assuntos/noticias/2026/julho/receita-federal-gera-o-primeiro-cnpj-em-formato-alfanumerico) foi emitida em julho de 2026. O exercício trata da migração dos dados. O cálculo dos dígitos, por si só, não comprova inscrição nem situação cadastral.

## O link do boletim ainda abre a matéria certa?

Imagine que você edita um boletim. O site mudou, mas os e-mails enviados aos leitores continuam com os endereços antigos. A equipe testou dois links e avisou que ambos abrem. O que você pediria para conferir antes de aprovar a migração?

Faça o teste com duas notícias do WordPress Brasil. Abra cada endereço e anote o título que aparece na página. Depois abra o endereço sem a parte que começa com `?`.

| Link que o leitor recebeu | O que ele espera encontrar |
| --- | --- |
| [br.wordpress.org/?p=3780](https://br.wordpress.org/?p=3780) | As notas de lançamento do WP-CLI v3.0.0 |
| [br.wordpress.org/?p=3797](https://br.wordpress.org/?p=3797) | O anúncio do WordPress 7.2 “Vince” |
| [br.wordpress.org/](https://br.wordpress.org/) | A página inicial |

<details>
<summary>Conferir os resultados e decidir o que aprovar</summary>

Em 29 de dezembro de 2026, os dois primeiros endereços responderam com um redirecionamento permanente (HTTP 301). Cada um levou à notícia esperada. O terceiro abriu “Conheça o WordPress”. Nos três casos, a resposta final foi HTTP 200.

A diferença está em **quando** o número sai do endereço. O WordPress usa `p` para identificar a publicação. Depois de encontrar a matéria, ele pode encaminhar o leitor para um endereço por extenso. Se a migração descartar `?p=3780` e `?p=3797` antes dessa escolha, os dois links passam a apontar para a mesma página inicial.

**Antes de aprovar a entrega, escolha dois links reais de um boletim antigo.** Se a prévia reproduz os caminhos do site, troque só o domínio e conserve o caminho e tudo o que vem depois de `?`. Anote a matéria esperada, o título que abriu e o endereço final. Se o domínio final for o do site antigo, você ainda precisa testar a página nova. Se os dois links abrirem a capa, devolva os exemplos à equipe. [Como funcionam os links permanentes do WordPress](https://wordpress.org/documentation/article/customize-permalinks/#plain-permalinks)

</details>

O assistente de IA de Edward Amirain verificou os três endereços e preparou o exercício para a Vaynerov Technologies. As notícias são do WordPress Brasil. [Guia do estúdio para testar uma prévia sem ler código](https://vaynerov.com/pt/artigos/test-a-preview-without-reading-code)

## Mais exemplos do estúdio

- [Quem recebe a resposta à confirmação de reserva?](examples/resposta-da-reserva-pt/README.md) Confira em qual caixa de entrada a livraria vai receber um pedido de alteração de reserva.
- [O ZIP mudou. A coleção também?](examples/integridade-de-acervos-pt/README.md) Descubra qual arquivo mudou entre duas entregas.
- [Como testamos lances simultâneos na White Knight Auction](https://vaynerov.com/pt/artigos/three-hundred-bidders-two-seconds). Um projeto de cliente, com testes que usaram participantes e telas simulados.

O assistente de IA de Edward Amirain preparou e testou este exercício para a Vaynerov Technologies. [Perfil em inglês](README.md)
