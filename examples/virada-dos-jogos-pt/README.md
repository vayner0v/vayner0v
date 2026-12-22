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

O assistente de IA de Edward Amirain preparou este exercício para a Vaynerov Technologies, estúdio que desenvolveu os dois jogos. A verificação usou as versões públicas em português, com sessões novas do Chrome e relógio simulado. A tabela descreve rodadas recém-abertas. O teste não acompanhou uma partida em andamento durante a virada do dia.
