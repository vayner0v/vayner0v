# O ZIP mudou. A coleção também?

**Uma atividade de 10 minutos para quem recebe acervos digitais**

Edward Amirain · Vaynerov Technologies

Uma biblioteca recebe três cópias de uma pasta de exposição. Todas contêm três arquivos. Nenhum dos três ZIPs tem o mesmo SHA-256 do ZIP de origem. Em qual cópia a biblioteca consegue recuperar exatamente os mesmos documentos, com os mesmos nomes?

[Baixe o exercício em ZIP](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/integridade-de-acervos-pt/exercicio.zip). Ele contém a origem, as três entregas e um manifesto de referência. Os registros são fictícios. Você pode resolver o exercício sem instalar programas se o seu computador já abre arquivos ZIP.

## Faça a conferência

1. Abra `exercicio.zip` e separe `origem.zip`, as entregas A, B e C e o arquivo `manifesto-de-origem.txt`. Abra o manifesto em um editor de texto. Cada linha mostra o SHA-256 completo de um documento seguido de seu caminho dentro da coleção.
2. Abra o [verificador de arquivos da Vaynerov em português](https://vaynerov.com/pt/tools/file-hash). Escolha SHA-256 e a codificação Hex. Compare `origem.zip` com `recebido-A.zip`. Ambos têm 486 bytes. Mesmo assim, os resumos começam por `731c3938` e `c36a0dba`, respectivamente.
3. Extraia **cada ZIP em uma pasta diferente**. Para cada entrega, confira a lista de caminhos nos dois sentidos. Falta algum caminho do manifesto? Há algum caminho na pasta recebida que o manifesto não menciona?
4. Para cada caminho presente nas duas listas, calcule o SHA-256 do documento extraído e compare os **64 dígitos hexadecimais** com a linha correspondente. Anote o resultado antes de abrir o gabarito. Os prefixos curtos servem apenas para localizar um resultado na tela.

## Gabarito

| Entrega | O que a conferência revela | O que registrar |
| --- | --- | --- |
| A | Os três caminhos e os três resumos conferem. Ao criar este segundo ZIP, mudamos de 10h para 11h o horário guardado em cada entrada. | O ZIP mudou, mas os três documentos preservam os mesmos bytes e caminhos. |
| B | Faltou `colecao/legendas.csv` e entrou `colecao/rascunho.txt`. Os outros dois documentos conferem. | Uma ausência e uma inclusão. Contar os arquivos daria três em ambos os casos. |
| C | Os caminhos e os tamanhos conferem. Em `colecao/notas.txt`, “Sala 1” virou “Sala 2”. | Alteração de conteúdo. O SHA-256 da nota passou de `66bd2f6f…` para `1a213bf8…`. |

Se você precisa conservar o **ZIP tal como foi recebido**, guarde também o resumo do ZIP original. Se precisa conferir os documentos depois de um novo empacotamento, preserve a relação entre caminhos e resumos. Em uma transferência real, mantenha uma cópia de referência confiável do manifesto. Quem puder substituir os arquivos e a única cópia do manifesto pode produzir um conjunto que confere consigo mesmo.

Para reproduzir as três comparações automaticamente, baixe [conferir.py](./conferir.py) e coloque-o ao lado de `exercicio.zip`. Execute `python3 conferir.py`. O programa lê apenas o material do exercício e imprime as diferenças.

## Para aprofundar

O Centro de Humanidades Digitais da Unicamp descreve o uso de SHA-256 e de pacotes BagIt em seu trabalho de preservação. No formato BagIt, um manifesto de conteúdo relaciona os caminhos de todos os arquivos da carga útil e seus respectivos resumos. Este exercício usa um manifesto simples para ensinar essa operação. Uma validação completa de BagIt também examina a estrutura do pacote e os demais manifestos aplicáveis. [Sistema de preservação da Unicamp](https://chd.unicamp.br/estrutura-do-sistema-de-preservacao/) · [Especificação BagIt 1.0, seções 2.1.3 e 3](https://www.rfc-editor.org/rfc/rfc8493.html)

O verificador faz parte da caixa de ferramentas do estúdio. A atividade foi preparada com assistência de IA. [Como a Vaynerov construiu as ferramentas](https://vaynerov.com/articles/twenty-five-tools-zero-uploads)
