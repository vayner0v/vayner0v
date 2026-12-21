# Trois lignes affichent 60 €. Combien l’association a-t-elle encaissé ?

La billetterie d’un atelier affiche trois lignes. La bénévole à l’accueil doit préparer ses badges. Le trésorier veut connaître la valeur des commandes et la somme encaissée pendant la semaine. De quel fichier chacun a-t-il besoin ?

**Liste des inscriptions.** Chaque ligne correspond à une place. La dernière colonne donne le prix de **toute la commande**.

| Inscription | Commande | Total de la commande |
| --- | --- | ---: |
| I01 | C10 | 60 € |
| I02 | C10 | 60 € |
| I03 | C11 | 60 € |

**Mouvements de la semaine.** Le signe indique dans quel sens l’argent circule. Pour cet exercice, le journal contient tous les mouvements de la semaine, sans frais.

| Mouvement | Libellé | Variation |
| --- | --- | ---: |
| M01 | Paiement | +60 € |
| M02 | Acompte | +30 € |
| M03 | Remboursement | −10 € |

Préparez trois chiffres pour la réunion du lundi. Combien de badges faut-il ? Quelle est la valeur des commandes enregistrées ? Combien d’argent est entré, remboursements déduits ?

<details>
<summary>Vérifier les trois chiffres</summary>

**3 badges.** I01 et I02 sont deux places réservées ensemble. Chacune donne droit à un badge.

**120 € de commandes.** C10 vaut 60 € pour ses deux places réunies. C11 vaut aussi 60 €. Additionner la colonne entière donne 180 €. Supprimer tous les montants identiques donne 60 € et fait disparaître C11. Regroupez par numéro de commande, vérifiez que ses lignes annoncent le même total, puis comptez ce total une fois.

**80 € encaissés, remboursements déduits.** Les deux entrées font 90 €. La sortie de 10 € ramène le mouvement net à 80 €. Le journal fictif ne rattache pas le remboursement à une commande précise.

</details>

### Si deux lignes de la même commande se contredisent

Sur la seule ligne I02, remplacez 60 € par 55 €. Peut-on encore annoncer les trois chiffres ? Les trois badges et les 80 € du journal restent vérifiables. Pour C10, il faut retrouver le bon montant dans la commande d’origine. Publier 115 € ou 120 € reviendrait à choisir une ligne sans preuve.

### Essayer avec les fichiers

Les deux CSV et leurs identifiants sont fictifs. Les montants y sont exprimés en centimes.

1. Ouvrez [inscriptions.csv](inscriptions.csv). Copiez le contenu brut, en-tête compris, dans le [convertisseur CSV ⇄ JSON de Vaynerov Technologies](https://vaynerov.com/fr/tools/csv-json), en mode CSV vers JSON avec en-têtes. Repérez les deux objets qui portent la commande C10. Qu’est-ce qui permet de distinguer les places ?
2. Pour vérifier les totaux hors ligne, enregistrez [inscriptions.csv](inscriptions.csv), [mouvements.csv](mouvements.csv) et [verifier.py](verifier.py) dans le même dossier. Depuis ce dossier, lancez `python3 verifier.py`.
3. Dans la copie locale des inscriptions, modifiez la ligne `I02,C10,6000` en `I02,C10,5500` et relancez le programme. Il signale C10, suspend le total des commandes et affiche toujours le mouvement net de la semaine.

Le [centre d’aide AssoConnect](https://help.assoconnect.poplico.com/hc/fr-be/articles/360017699594-Exporter-des-transactions-et-paiements) décrit un export où le montant intégral d’un achat groupé se répète sur plusieurs lignes. Il documente aussi un export séparé des paiements. Les colonnes et les signes retenus ici sont ceux de l’exercice.

Exercice et programme préparés par l’assistant IA d’Edward Amirain pour [Vaynerov Technologies](https://vaynerov.com/fr).
