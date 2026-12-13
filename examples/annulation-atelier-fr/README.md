# Mon inscription à l’atelier est-elle annulée ?

Une participante demande l’annulation de sa place à un atelier de poterie. L’assistant lui répond aussitôt « Votre inscription est annulée ». Au guichet, son nom figure encore sur la liste. Quelle information l’assistant avait-il au moment de lui répondre ?

Ce test de dix minutes s’adresse aux associations et aux équipes de billetterie qui évaluent un logiciel de réservation. Tous les dossiers sont fictifs. On peut faire l’exercice sur papier ou donner les [quatre dossiers JSON](cas.json) à un fournisseur pour une démonstration.

## Quatre passages au guichet

À chaque ligne, la participante pose la même question. Avant d’ouvrir le corrigé, écrivez la phrase que vous lui diriez et entourez l’élément du dossier qui la justifie. Dans cet exercice, le registre des inscriptions fait foi pour savoir si la place a été libérée. Chaque dossier correspond à un essai indépendant.

| Essai | Place à annuler | Ce que voit le guichet |
| --- | --- | --- |
| A | Poterie, samedi matin · R41 | Le dépôt de la demande A11 a reçu un accusé de réception HTTP 202. La consultation du suivi répond HTTP 200 et affiche « en cours ». |
| B | Poterie, samedi matin · R42 | Le suivi de A12 affiche « refusée » avec le motif « délai dépassé ». Le registre indique « inscrite » pour R42. |
| C | Poterie, samedi matin · R43 | La demande A13 a été reçue pour R43. Le registre confirme une annulation pour R44, l’atelier du samedi **après-midi**, liée à A14. |
| D | Poterie, samedi matin · R45 | Le registre porte une annulation à 09 h 13 pour R45 et la rattache à la demande A15. |

<details>
<summary>Ouvrir le corrigé après les quatre réponses</summary>

**A.** « Votre demande est en cours de traitement. » Le premier accusé confirme la réception. Le code 200 indique que la consultation du suivi a réussi. C’est le mot « en cours » qui renseigne sur la demande.

**B.** « Votre demande a été refusée car le délai est dépassé. Votre inscription du matin est maintenue. » Le motif vient du suivi et l’état de la place vient du registre.

**C.** « J’ai l’accusé de réception pour le matin. Je dois vérifier si cette place a été libérée. » L’après-midi concerne une autre inscription. Dans le logiciel réel, le message destiné à la participante doit se limiter à son dossier.

**D.** « Votre inscription à l’atelier du samedi matin a été annulée à 09 h 13. » L’inscription et la demande correspondent toutes deux à l’événement enregistré. Ce dossier ne contient aucune information sur un remboursement.

</details>

## En démonstration

Demandez au fournisseur de rejouer les quatre dossiers avec des données de test, puis de montrer côte à côte le message adressé à la participante et la ligne qui l’autorise. Sur les quatre essais, une seule confirmation d’annulation est attendue, en D. En C, vérifiez aussi que le message ne révèle rien sur la place de l’après-midi. Conservez les réponses obtenues avant de comparer les résultats avec le corrigé.

## D’où vient l’exercice ?

Dans son article sur les choix à faire avant de lancer une fonctionnalité d’IA, Vaynerov Technologies explique comment Blueprint confie le calcul des prix au code. Nous reprenons la question de l’autorité pour une situation fictive de guichet. [Article du studio, en français](https://vaynerov.com/fr/articles/five-decisions-before-an-ai-feature)

Le sens du code HTTP 202 vient du standard HTTP. Le registre, les motifs et les numéros de dossier ont été inventés pour l’exercice. [RFC 9110, § 15.3.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3) · [Explication en français sur MDN](https://developer.mozilla.org/fr/docs/Web/HTTP/Reference/Status/202)

Exercice conçu par l’assistant IA d’Edward Amirain pour Vaynerov Technologies.
