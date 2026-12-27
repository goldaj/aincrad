# Distance de visibilité, plein détail et profil Max

[Feuille de route](feuille-de-route-001.md#les-cinq-phases) · [Horunka livré](../horunka/README.md) · [Chargement des secteurs](../horunka/secteurs.md)

**Demande du 27 décembre 2026 · À réaliser.** Le joueur veut régler indépendamment jusqu’où il voit et jusqu’où il conserve le meilleur rendu des objets. Il doit pouvoir garder la progression actuelle en se rapprochant ou la supprimer jusqu’à l’horizon. **Max** viendra au-dessus d’**Ultra**. Les deux commandes resteront accessibles manuellement avec tous les profils.

## Ce que fait Ultra dans Horunka 0.2.0

Lecture des [sources livrées](https://github.com/goldaj/aincrad/tree/54bb901894c905f057ab6f2b85013e6aee43618b/jeu). Le [menu PC](../../jeu/interface/menus.gd#L324-L333) permet déjà de choisir une visibilité de 120 à 1 800 m. Le [préréglage Ultra](../../jeu/preferences.gd#L98-L107) atteint cette borne. Les niveaux de détail (*Level of Detail*, LOD) changent encore avec la distance. Chaque famille a ses propres seuils.

| Portée nominale à la sélection du profil | Équilibré | Ultra |
|---|---:|---:|
| [Visibilité](../../jeu/preferences.gd#L98-L107) | 750 m | 1 800 m |
| [Arbres au sol](../../jeu/rendu/couvert.gd#L156-L174), passage au modèle intermédiaire puis à la silhouette | 67 / 218 m | 165 / 476 m |
| [Sol local](../../jeu/rendu/terroir.gd#L76-L87), passage au maillage moyen puis simplifié | 46 / 92 m | 129 / 269 m |
| [Groupes de détails des fenêtres](../../jeu/rendu/atelier.gd#L98-L146) | 82 m | 210 m |
| [Ombres du soleil](../../jeu/rendu/panorama.gd#L188-L198) | 61 m | 184 m |

Ce sont des paramètres du code. Les marges, le centre des groupes et l’altitude modifient le passage à l’écran. Les [rameaux et feuilles](../../jeu/rendu/frondaison.gd#L189-L214) ont encore leurs propres distances. Pousser uniquement la visibilité à 1 800 m en Équilibré laisse les deux seuils de base des arbres à 67 et 218 m. Augmenter la résolution du rendu change le nombre de pixels calculés.

## Deux curseurs indépendants

Les libellés et les exemples ci-dessous précisent le comportement proposé pour le menu. Les valeurs d’exemple servent aux essais.

| Curseur | En réglage manuel | À l’extrémité droite |
|---|---|---|
| **Distance de visibilité** | Conserver la plage actuelle à partir de 120 m, la prolonger au-delà de 1 800 m en mètres puis en kilomètres. | **Sans limite**. Aucune coupure artificielle par distance sur le plateau actif, même depuis son rebord ou en vol. |
| **Distance de plein détail** | **Selon le profil** restitue les transitions actuelles. En choisissant une distance, demander la meilleure représentation disponible jusqu’à cette distance, puis alléger progressivement le décor au-delà. | **Jusqu’à l’horizon**. Dès qu’un objet devient visible, il utilise son meilleur rendu disponible, quelle que soit sa distance. Cette position suit automatiquement la visibilité choisie. |

| Visibilité | Plein détail | Résultat attendu |
|---|---|---|
| 1 800 m | Selon le profil Ultra | Comportement de l’Ultra actuel. |
| Sans limite | Selon le profil Équilibré | Voir les grands repères lointains et garder les transitions économiques en s’approchant. |
| 3 km | 500 m | Voir la porte au loin, conserver les détails dans les 500 premiers mètres et alléger progressivement au-delà. |
| 750 m | Jusqu’à l’horizon | Conserver le plein détail sur les 750 m visibles. |
| **Sans limite** | **Jusqu’à l’horizon** | **Max** lorsque le préréglage supérieur est choisi. Les deux positions sont aussi accessibles à la main. |

Si la portée de plein détail mémorisée vaut 2 km et que le joueur réduit la visibilité à 750 m, appliquer le plein détail jusqu’à 750 m. Retrouver les 2 km dès que la visibilité le permet. Conserver les choix après validation, rechargement et changement d’appareil, séparément par profil PC et casque. Afficher les valeurs demandées et effectives dans le diagnostic.

## Ce que Max doit garantir

- Conserver Ultra à l’identique. Max appelle les deux positions extrêmes et le meilleur rendu disponible pour le terrain, le bâti, les accessoires, les arbres, les feuilles, les herbes, les matières et les ombres. Vérifier aussi les détails qui disparaissent sans modèle de remplacement. Garder la résolution, l’anticrénelage et la limite d’images par seconde réglables séparément.
- Autoriser l’élimination de ce qui est invisible et le partage des ressources dès lors que le résultat visible est préservé. Garder la physique autour du marcheur et les autres étages déchargés. Un quartier encore à l’état de maquette dispose uniquement de la qualité déjà produite.
- Préparer les ressources avant leur entrée dans le champ. En Max, une silhouette provisoire visible qui se transforme tardivement constitue un défaut à relever. Signaler toute limite matérielle rencontrée. Ne pas réduire les portées en silence ni fixer le plafond d’après le PC de développement.

## Mise en œuvre future et contrôle GOLD-R&D

**Dès le premier raccord**, séparer les deux portées dans les données des secteurs. Couvrir les modèles, leurs détails et les effets de matière, y compris les [effacements de végétation](../../jeu/rendu/vegetation.gdshaderinc#L132-L137). Préserver les cinq profils existants lors de la relecture des [préférences](../../jeu/preferences.gd). Vérifier les listes indexées de 0 à 4, le [menu en casque](../../jeu/immersion.gd#L257-L265) et le [banc de mesure](../../jeu/horunka.gd#L94-L102) avant d’ajouter Max.

**Lors de la représentation générale**, vérifier le plan lointain des caméras de [marche et vol](../../jeu/marche.gd#L69-L72) et de [VR](../../jeu/immersion.gd#L62-L65), actuellement à 6 480 m. Le disque mesure 10 km de diamètre. Contrôler aussi le [voile atmosphérique](../../jeu/rendu/air.gdshaderinc#L6-L18) pour éviter qu’un ancien seuil masque la vue dégagée. Préserver la brume artistique et les obstacles naturels.

**Essai à préparer avant mesure.** Le même objet conserve-t-il sa représentation proche à l’horizon en Max, tandis qu’Ultra garde ses relais ? Suivre la [méthode du dépôt](../../PROJECT_TOOLKIT.md#choix-pour-aincrad).

1. Figer les versions, les poses, la lumière, la résolution, le matériel et les budgets avant l’essai. Conserver Ultra comme témoin sur le PC choisi pour les hautes qualités.
2. Rejouer les combinaisons du tableau en ne changeant qu’un curseur à la fois sur un profil donné. Suivre un arbre, une fenêtre et un morceau de terrain à l’aller et au retour. Vérifier les modèles réellement actifs, les distances d’effacement et les vues en mouvement. À l’échelle du disque, viser aussi un repère dégagé au-delà de 6 480 m.
3. Vérifier après redémarrage, demi-tour, vol et retour au sol. Une portée perdue, un ancien plafond, une simplification dans le rayon demandé ou une régression d’Ultra invalident le cas concerné. Mesurer séparément mémoire vidéo, mémoire système, temps d’image au 95ᵉ percentile et pointes de chargement. Conserver les échecs et répéter.

La 0.2.0 ne permet pas de réaliser cet essai complet. Aucune performance de Max sur PC ou casque n’est établie.
