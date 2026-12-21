# Quando o verão começar, o Sol já terá se posto no Recife?

Uma turma no Recife e outra em Porto Alegre combinam de se encontrar por vídeo no minuto do solstício de dezembro de 2026. Os relógios das duas salas vão marcar **17h50 de segunda-feira, 21 de dezembro**. Em qual das duas cidades o pôr do sol já terá passado?

## Acerte o relógio das duas salas

O calendário do Observatório Naval dos Estados Unidos (USNO) indica 20h50 em tempo universal para o solstício. A tabela do IPMet/Unesp indica 17h50 no horário de Brasília. Os dois horários representam o mesmo minuto. [Calendário do USNO](https://aa.usno.navy.mil/api/seasons?year=2026) · [Tabela do IPMet/Unesp, página 2](https://www.ipmetradar.com.br/4estacoes/4estacoes/ESTACOES_DO_ANO_DATAS.pdf#page=2)

Abra o conversor da Vaynerov, selecione **Unix s** e cole `1797886200`. Em **Fuso horário**, procure `America/Sao_Paulo`. Compare os resultados **ISO 8601 UTC** e **Hora de relógio**. Você deverá encontrar `20:50` e `17:50`. O valor usado no exercício marca o início do minuto publicado. [Conversor de timestamps em português](https://vaynerov.com/pt/tools/timestamp-converter)

## Um arquivo para quatro fusos

Se uma terceira turma acompanhar a atividade de Manaus, o que deverá aparecer no calendário dela? [Baixe o arquivo do solstício (.ics)](https://github.com/vayner0v/vayner0v/raw/refs/heads/main/examples/solsticio-br/solsticio-2026.ics) e abra a prévia no seu aplicativo de calendário. Confira qual fuso está selecionado para exibição. O arquivo marca o início do minuto informado pelo USNO e deixa o horário livre na agenda.

| Fuso escolhido para exibir o evento | Horário de 21 de dezembro |
| --- | --- |
| Fernando de Noronha (UTC−2) | 18h50 |
| Recife ou Porto Alegre (UTC−3) | 17h50 |
| Manaus (UTC−4) | 16h50 |
| Rio Branco (UTC−5) | 15h50 |

Para conferir sem importar o evento, abra o arquivo em um editor de texto e procure `DTSTART:20261221T205000Z`. O `Z` indica UTC. Em Manaus, subtraia quatro horas de 20h50. Para descobrir se ainda haverá luz nesse momento, será preciso consultar o pôr do sol em Manaus, como faremos abaixo para as outras cidades. [Fusos da Hora Legal Brasileira · Observatório Nacional](https://www.gov.br/observatorio/pt-br/assuntos/areas-de-atuacao/tempo-e-frequencia/brasil)

## Compare o céu

Os horários abaixo são previsões para o dia 21, com o relógio em UTC−3 nas duas cidades. Cubra a última coluna e calcule quanto tempo separa as 17h50 do pôr do sol. Depois use a última coluna para decidir se, no Recife, o crepúsculo civil já terá terminado.

| Cidade | Nascer do sol | Pôr do sol | Fim do crepúsculo civil |
| --- | ---: | ---: | ---: |
| Recife (PE) | 05h00 | 17h35 | 17h58 |
| Porto Alegre (RS) | 05h20 | 19h26 | 19h53 |

Para reproduzir a consulta, usamos as coordenadas das capitais publicadas pelo IBGE, arredondadas a duas casas decimais. Nos resultados do USNO, procure `Rise`, `Set` e `End Civil Twilight` na lista `sundata`. O cálculo adota horizonte desobstruído e condições atmosféricas médias. Prédios, relevo e nuvens podem mudar o que a turma verá pela janela. [Coordenadas do IBGE](https://anuario.ibge.gov.br/images/aeb/2023/s1/2_pdf/s1t1102.pdf#page=1) · [Consulta do Recife](https://aa.usno.navy.mil/api/rstt/oneday?date=2026-12-21&coords=-8.06,-34.87&tz=-3) · [Consulta de Porto Alegre](https://aa.usno.navy.mil/api/rstt/oneday?date=2026-12-21&coords=-30.03,-51.23&tz=-3) · [Definições do USNO](https://aa.usno.navy.mil/faq/RST_defs)

<details>
<summary>Conferir as contas</summary>

**Recife.** Às 17h50 terão passado 15 minutos desde o pôr do sol. Ainda faltarão 8 minutos para o fim do crepúsculo civil.

**Porto Alegre.** No mesmo instante, ainda faltará 1 hora e 36 minutos para o pôr do sol. As duas turmas podem acertar a chamada pelo mesmo relógio. Para prever a luz em cada lugar, o cálculo também precisa da latitude e da longitude.

**Uma segunda conta.** Do nascer ao pôr do sol são 12h35 no Recife e 14h06 em Porto Alegre. A diferença é de 1h31. Se você encontrou 1h51, comparou apenas os horários do pôr do sol. O Sol também nasce 20 minutos mais tarde em Porto Alegre nesse dia.

</details>

## O Sol pode se pôr mais tarde e o dia ficar mais curto?

Em Porto Alegre, a previsão para 4 de janeiro é de pôr do sol às 19h30, quatro minutos mais tarde do que no dia do solstício. Uma aluna acha que isso dá quatro minutos a mais de luz. Que outro horário a turma precisa conferir?

| Data | Nascer do sol | Pôr do sol |
| --- | ---: | ---: |
| 21 de dezembro de 2026 | 05h20 | 19h26 |
| 4 de janeiro de 2027 | 05h29 | 19h30 |

As duas previsões do USNO usam o mesmo ponto de Porto Alegre e o mesmo fuso, UTC−3. Calcule quanto tempo vai do nascer ao pôr do sol em cada linha. A que horas o Sol teria de se pôr em 4 de janeiro para igualar a duração de 21 de dezembro? [Previsão de 21 de dezembro](https://aa.usno.navy.mil/api/rstt/oneday?date=2026-12-21&coords=-30.03,-51.23&tz=-3) · [Previsão de 4 de janeiro](https://aa.usno.navy.mil/api/rstt/oneday?date=2027-01-04&coords=-30.03,-51.23&tz=-3)

<details>
<summary>Conferir as duas datas</summary>

Em 21 de dezembro são **14h06** de luz. Em 4 de janeiro são **14h01**. O Sol nasce nove minutos mais tarde e se põe quatro minutos mais tarde. No saldo, são **cinco minutos a menos** de luz.

Para manter as 14h06, some essa duração às 05h29. O pôr do sol teria de ser às **19h35**. A previsão é de 19h30.

</details>

**Como conferir o horário.** Na consulta de 21 de dezembro, a tabela do INMET indica 17h50 e cita o USNO como fonte. O Observatório Nacional identifica 17h50 como a hora legal de Brasília. Para conferir a conversão, pegue as 20h50 do calendário do USNO e subtraia três horas. A nota técnica do INMET e do INPE para o verão de 2026/2027 também traz 17h50 na primeira página. [Tabela do INMET](https://portal.inmet.gov.br/paginas/estacoes) · [Comunicado do Observatório Nacional](https://www.gov.br/observatorio/pt-br/assuntos/noticias/verao) · [Nota técnica do INMET e do INPE, página 1](https://portal.inmet.gov.br/uploads/notastecnicas/Prognostico_verao_2027_CASC.pdf#page=1)

Atividade preparada e conferida pelo assistente de IA de Edward Amirain para a Vaynerov Technologies. A Vaynerov publica o conversor. Os horários astronômicos e as coordenadas vêm das instituições creditadas acima. [Sobre o estúdio e seu fundador](https://vaynerov.com/pt/about#founder)
