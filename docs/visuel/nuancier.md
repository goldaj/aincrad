# Nuancier des décors observés

[Guide visuel](README.md) · [Mesures et positions](../../donnees/ambiances.csv) · [Cartouches](cartouches.md)

**28 plans et 84 zones de décor.** Les trois teintes d’une ligne proviennent du même plan. Dans le classeur, les cellules montrent la couleur mesurée. Les libellés aident à retrouver le bon objet dans le cadre. Les observations et le choix des points sont interprétatifs.

Les valeurs sont des médianes par canal dans un carré de 9 × 9 pixels du fichier fourni, décodé en RVB avec FFmpeg à 960 pixels de largeur, sans surimpression des sous-titres. Les positions x,y du CSV sont en millièmes de la largeur et de la hauteur, depuis le coin supérieur gauche. Le résultat varie avec la compression, la version vidéo, la lumière et le décodage. Il indique une couleur **vue à l’écran**. Il ne prescrit ni la couleur physique du matériau sous éclairage neutre ni une valeur officielle de production.

| Étage | Épisode et temps | Sujet | Repère A | Repère B | Repère C | Comment le lire |
|---|---|---|---|---|---|---|
| 1 | [01 · 02:10](01.md) | Ville vue d’en haut | Flanc de la coupole `#687A71` | Bassin `#76C0A6` | Haie `#6D9A53` | Le vert du jardin et l’eau interrompent les toits très clairs et la masse grise de la coupole. |
| 1 | [01 · 02:31](01.md) | Rue du marché | Mur clair `#8A8681` | Auvent bleu `#3F6E85` | Maçonnerie à l’ombre `#90835B` | Les toiles font varier localement une rue minérale sans changer toutes les façades. |
| 1 | [01 · 03:19](01.md) | Prairie ouest | Herbe éclairée `#7DB736` | Feuillage lointain `#B9E7EB` | Ciel latéral `#91CADB` | À distance le relief se fond dans l’azur, les herbes proches gardent leur saturation. |
| 1 | [01 · 06:00](01.md) | Prairie au couchant | Ciel doré `#F9C36C` | Talus sombre `#3C2F28` | Herbe du premier plan `#E0BE52` | La lumière rasante découpe le relief en couches de valeurs très différentes. |
| 1 | [02 · 00:16](02.md) | Place de Tolbana | Pelouse `#A4DB60` | Pavement `#D0C2A2` | Façade claire `#90927E` | La pelouse et le sol dallé distinguent le centre planté des circulations. |
| 1 | [02 · 02:17](02.md) | Gradins | Gradin `#A0A074` | Sol `#D1D49A` | Façade `#DFD1BE` | Le relief vient surtout des ombres des marches. Garder les nuances de la pierre. |
| 1 | [02 · 10:21](02.md) | Bois du premier plateau | Feuillage `#B5C38C` | Trouée `#DBFF78` | Sous-bois `#42594D` | La percée claire est verticale. Préserver des plages sombres au pied des fûts. |
| 11 | [03 · 00:02](03.md) | Rue de Taft | Ciel `#171F2E` | Crépi `#423627` | Baie `#ECD454` | Les fenêtres ponctuent une courbe et ne transforment pas les façades entières en lumière. |
| 11 | [03 · 09:30](03.md) | Canal probable | Eau `#226277` | Paroi `#86B3C9` | Ombre `#06060B` | La masse très sombre de la voûte renforce la profondeur et le reflet turquoise. |
| 19 | [06 · 05:49](06.md) | Colline brumeuse | Sous-bois `#2C303E` | Brume `#5D6581` | Ciel `#3E4257` | La silhouette centrale se lit avec peu d’écart entre les teintes bleues. |
| 19 | [06 · 21:00](06.md) | Clairière à la fin de la scène | Tronc `#3D2A37` | Sol éclairé `#AB84A9` | Brume `#F3D8E9` | Comparer le même arbre à la nuit et dans une percée rose. La couleur finale reste liée à la scène. |
| 20 | [03 · 03:41](03.md) | Forêt au soleil | Tronc `#E0C9B2` | Fougère `#A4C94C` | Terre ocre `#D49D59` | Le sol réchauffe les ombres vertes et les fûts clairs. |
| 27 | [03 · 11:29](03.md) | Couloir | Panneau `#46BCBD` | Retrait `#166146` | Sol `#65FCED` | L’alternance entre pans lumineux et retraits suit la perspective. |
| 27 | [03 · 11:59](03.md) | Salle au repos | Dalle `#AFFAF3` | Mur `#75978C` | Bord de dalle `#8AC3BE` | Le sol est encore pâle. Comparer les panneaux avant et pendant l’alerte. |
| 27 | [03 · 12:04](03.md) | Alerte | Panneau haut `#DB838D` | Panneau bas `#F39BA8` | Retrait `#7F0218` | Cet état de quelques instants n’est pas à généraliser à la montagne. |
| 28 | [03 · 06:26](03.md) | Plaine de nuit | Étendue d’eau `#56707B` | Herbe `#336862` | Bloc de pierre `#142336` | Un léger décalage entre bleu et vert suffit à distinguer les couches froides. |
| 35 | [03 · 15:18](03.md) | Forêt sous la neige | Neige `#516D85` | Sous-bois `#182E36` | Ramure `#5F7D94` | La surface neigeuse reflète le ciel froid, sans blanc pur généralisé. |
| 35 | [04 · 04:44](04.md) | Bois à la tombée de la nuit | Feuillage lointain `#161227` | Sol `#292551` | Halo `#ADAE92` | Une plage éclairée très courte laisse les fûts et le couvert dans le même violet profond. |
| 35 | [04 · 06:25](04.md) | Mishe vue du toit | Pavés `#54351A` | Toit `#301F16` | Mur `#A77F3A` | Distinction entre toiture sombre et rectangle plus clair du sol. Les fenêtres s’organisent en lignes. |
| 47 | [04 · 11:03](04.md) | Portail de Floria | Pierre ornée `#E4DDD9` | Ciel `#84C9E9` | Fleurs `#77ACA7` | La pierre et le ciel très clairs laissent les massifs choisir les accents de couleur. |
| 47 | [04 · 11:07](04.md) | Parterres | Fleurs orangées `#AE9438` | Briques `#C38A7E` | Massif bleu `#9EC0D9` | La géométrie des plates-bandes porte le contraste entre complémentaires. |
| 47 | [04 · 15:06](04.md) | Chemin au milieu des fleurs | Chemin `#D3A8A5` | Floraison `#D79384` | Couronne `#6D895A` | Une bande claire vers l’horizon alterne avec des taches de végétation plus denses. |
| 49 | [03 · 13:25](03.md) | Marché de Noël | Ciel `#0B1C1C` | Toiture `#50331E` | Guirlandes du sapin `#C1964C` | Le cœur chaud de la place est entouré de silhouettes peu saturées. |
| 50 | [05 · 12:31](05.md) | Rue d’Algade | Toile rouge `#BC2619` | Mur `#664521` | Ciel `#614D28` | Les petits accents rouges s’ajoutent aux lanternes sans faire disparaître les zones sombres. |
| 56 | [05 · 00:02](05.md) | Aiguilles de Pani | Roche claire `#50514B` | Creux `#626657` | Herbe `#96C14C` | La base verte reste peu épaisse. C’est la roche qui domine le cadre. |
| 57 | [05 · 06:07](05.md) | Arcades de Marten | Enduit `#C29149` | Ombre sous arcade `#462319` | Pavage `#AF7635` | La pierre inférieure, l’enduit et les ombres se lisent en trois valeurs. |
| 57 | [05 · 14:50](05.md) | Parc par temps couvert | Chemin `#A8A8A7` | Pelouse `#625F4C` | Tuiles `#5F5052` | La brume réduit les contrastes et rend le découpage du parc plus lisible. |
| 59 | [05 · 03:13](05.md) | Herbe de Danac | Ombre `#2D441B` | Lumière `#8CBE2E` | Reflet des feuilles `#BED7C4` | Ombres ajourées sous la couronne et lumière directe sur le pré. |
