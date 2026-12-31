# Qual desafio diário muda às 21h em São Paulo?

Imagine combinar uma partida com um amigo às 21h01 de 22 de dezembro. No Starforge, vocês já podem abrir o tabuleiro do dia 23. No Stillpoint, se os dois aparelhos estiverem no fuso de São Paulo, ainda dá tempo de jogar o estudo do dia 22.

O Starforge escolhe o tabuleiro pela data em UTC. O Stillpoint escolhe a placa pela data local do aparelho. São Paulo está três horas atrás de UTC. Essa diferença aparece quando você **inicia uma rodada**. [Fusos do Brasil segundo o Observatório Nacional](https://www.gov.br/observatorio/pt-br/assuntos/areas-de-atuacao/tempo-e-frequencia/brasil)

| Início em São Paulo | Mesmo instante em UTC | Tabuleiro no Starforge | Estudo no Stillpoint | Primeira tecla |
| --- | --- | --- | --- | --- |
| 22/12, 20h59 | 22/12, 23h59 | 7 × 7 | 22 de dezembro | 998 Hz |
| 22/12, 21h01 | 23/12, 0h01 | 5 × 5 | 22 de dezembro | 998 Hz |
| 23/12, 0h01 | 23/12, 3h01 | 5 × 5 | 23 de dezembro | 220 Hz |

Para conferir, abra **Desafio Diário** no [Starforge](https://vaynerov.com/pt/games/starforge). No [Stillpoint](https://vaynerov.com/pt/games/stillpoint), abra **Menu**, escolha **Estudo do dia** e veja a data. Em **Jogar o estudo de hoje**, a primeira tecla mostra a frequência. Os exemplos da tabela são de dezembro de 2026.

**Uma forma de testar a diferença.** Com o relógio de teste fixo em 23/12 às 0h01 UTC, inicie uma rodada em cada jogo com o navegador no fuso de São Paulo. Depois repita em UTC, mantendo o instante fixo. No teste, o tabuleiro de 5 × 5 manteve as mesmas peças nas mesmas posições. A primeira tecla do Stillpoint passou de 998 para 220 Hz. Se você estiver comparando resultados com outra pessoa, anote o fuso junto com o horário da partida.

[Baixar os quatro casos de teste em CSV](casos.csv?raw=1)

## E se eu já estiver jogando às 21h?

Para continuar a partida, deixe o tabuleiro aberto. Para jogar o desafio que acabou de entrar, use **Voltar** e escolha **Desafio Diário** outra vez. **Reiniciar** serve para tentar de novo o tabuleiro que você já abriu.

Fizemos o teste no [Starforge em português](https://vaynerov.com/pt/games/starforge), com o relógio do navegador simulando a noite de 31 de dezembro de 2026 em São Paulo. Abrimos o desafio antes das 21h e giramos uma peça. Acompanhe o que aconteceu na mesma aba:

| Ação | Tabuleiro | Jogadas |
| --- | --- | --- |
| Giramos a peça antes das 21h | 5 × 5 | 1 |
| Deixamos a partida aberta até passar das 21h | 5 × 5, com a peça ainda girada | 1 |
| Usamos **Reiniciar** | 5 × 5, com a peça de volta à orientação inicial | 0 |
| Usamos **Voltar** e abrimos **Desafio Diário** de novo | 7 × 7 | 0 |

Ainda era 31 de dezembro em São Paulo. Em UTC, já era 1º de janeiro. Para conferir a troca, abrimos o desafio em uma sessão nova com o relógio às 21h01 de São Paulo. As 49 casas correspondiam, posição por posição, às do tabuleiro que apareceu ao voltar pelo menu.

O assistente de IA de Edward Amirain preparou e testou este exercício para a Vaynerov Technologies, estúdio que desenvolveu os dois jogos. Os testes usaram as versões públicas em português no Chrome, com relógio simulado. A primeira tabela compara rodadas recém-abertas. A segunda acompanha uma partida de Starforge em andamento.
