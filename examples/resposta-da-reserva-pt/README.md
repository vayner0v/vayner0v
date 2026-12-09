# Quem recebe a resposta à confirmação de reserva?

Edward Amirain · Vaynerov Technologies

A Livraria Duas Dobras oferece uma oficina de encadernação. Lia reservou duas vagas pelo site, mas só vai precisar de uma. A confirmação pede que ela responda à mensagem para fazer a alteração. **Em qual caixa de entrada a equipe deve procurar esse pedido?**

## Faça o teste

As duas mensagens abaixo representam versões da mesma confirmação fictícia. A livraria quer receber as alterações em `oficinas@livraria.example`. Em cada arquivo, localize a linha que começa com `From:` e anote o nome que Lia pode ver na caixa de entrada. Em seguida, preveja o endereço que o aplicativo vai sugerir quando ela clicar em **Responder**.

| Mensagem | Nome exibido | Endereço sugerido ao responder | Atende ao pedido da livraria? |
| --- | --- | --- | --- |
| [Confirmação A](confirmacao-a.eml) | | | |
| [Confirmação B](confirmacao-b.eml) | | | |

Abra os arquivos como texto. Se o navegador os baixar, use um editor de texto simples. São exemplos para leitura com endereços fictícios sob o domínio reservado `.example`. O exercício termina antes do envio.

<details>
<summary>Conferir as respostas</summary>

| Mensagem | Nome declarado em From | Destino padrão da resposta | Resultado |
| --- | --- | --- | --- |
| A | Livraria Duas Dobras | `oficinas@livraria.example` | A equipe indicou essa caixa para alterações. |
| B | Livraria Duas Dobras | `reservas@livraria.example` | A sugestão leva a outra caixa. |

Só uma linha mudou. **Reply-To** aparece em A e sugere o endereço da equipe de oficinas. Na ausência desse campo em B, o aplicativo normalmente oferece o endereço de **From**, que identifica a autoria declarada da mensagem. Lia ainda pode editar o destinatário. Poderia também existir um encaminhamento entre as caixas, algo que esses arquivos não mostram.

As duas versões trazem `Return-Path: <falhas@entregas.example>`. Na entrega final, o servidor registra ali o endereço de retorno do envelope. Esse endereço é usado para avisos automáticos de falha de entrega. Ao clicar em **Responder**, Lia pode conferir o destinatário sugerido no campo **Para**.

</details>

## Um critério de aceite para a loja

Antes de liberar a confirmação para clientes, faça uma reserva de teste usando uma caixa de e-mail da equipe. Abra a mensagem recebida, clique em **Responder** e registre o endereço que apareceu no campo **Para**. Em seguida, envie uma frase combinada, por exemplo “Teste da reserva 42: reduzir para uma vaga”. Peça à pessoa que atende as oficinas que localize a frase na fila de atendimento e registre onde ela apareceu. O primeiro passo verifica a sugestão do aplicativo. O segundo acompanha a correção até a equipe que pode agir.

A ideia vem do [ensaio da Vaynerov Technologies sobre marcas próprias](https://vaynerov.com/pt/artigos/private-label-vs-white-label), que inclui o nome do remetente entre os lugares onde a marca aparece. A livraria, a reserva e as duas mensagens foram criadas para este exercício, preparado com auxílio de IA.

**Referências técnicas.** [RFC 5322, seção 3.6.2, sobre From e Reply-To](https://datatracker.ietf.org/doc/html/rfc5322#section-3.6.2) · [RFC 5321, seção 4.4, sobre Return-Path](https://datatracker.ietf.org/doc/html/rfc5321#section-4.4) · [RFC 2606, seção 2, sobre .example](https://datatracker.ietf.org/doc/html/rfc2606#section-2).
