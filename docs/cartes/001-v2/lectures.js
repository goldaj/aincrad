// Concordance de chaque peinture, du plan de la série et du passage retenu.
// Indices d'images : lignes de haut en bas, puis colonnes de gauche à droite.
window.contenuAtlas=function(A){
const images={
depart0:['Les trois îlots','bassin','Ép. 1 · 02:10',1,'Le bassin coupe l’axe entre porte et place. Le pavillon est sur le plus grand îlot. Le nord, la longueur de l’avenue et les passages sur l’eau sont proposés.',57],
depart1:['Au pied des arcades','place','Ép. 1 · 10:28 et ép. 11 · 16:50',8,'Les arcades découpent les façades claires et la silhouette sombre du palais. Le roman guide l’orientation. Le cadran est un choix de synthèse.',16,64,6],
depart2:['Le marché de pierre claire','etals','Ép. 1 · 02:31–03:10',2,'La rue est traitée comme une succession d’ombres courtes sous les auvents. L’air libre et les étals sont documentés. La répartition des couleurs reste libre.',58,71],
depart3:['La ruelle des grilles','armes','Ép. 1 · 19:13 et ép. 11 · 18:25',2,'Des baies très hautes et le contraste entre la ruelle et son débouché guident le cadre. Le rapprochement avec l’armurerie de SAO 1 est proposé.',11,58,64],
faubourgs0:['L’église au bout des haies','eglise','Ép. 12 · 00:02',9,'On lit la façade entre les arbres. Trois rosaces et le pignon central viennent de la série. La croix et le toit bleu cendré sont recoupés avec le texte.',18,65],
faubourgs1:['Un jardin de l’est 6','jardins','SAO 2 · districts orientaux',9,'Les branches chargées de fruits jaunes et les petits jardins s’appuient sur deux passages. L’espèce, le portail et leur rapprochement dans une seule rue sont proposés.',7,26],
faubourgs2:['Derrière le palais','douve','SAO 2 · marches sous les douves',10,'L’escalier quitte la chaussée et passe sous le niveau des douves. Le revêtement, la largeur de l’eau et le sens des reflets sont choisis pour cette vue.',27,66],
faubourgs3:['Le hall bleu du Fer Noir','hall','SAO 8 · salle du monument',10,'Poutres et plaques métalliques, lanternes bleues et monument transversal. La composition des travées et les rythmes lumineux intérieurs sont interprétés.',21,6],
plaines0:['Le champ ouest','prairie','Ép. 1 · 03:19–03:41',3,'Les couleurs franches au sol passent au bleu sur les silhouettes effilées de l’horizon. L’étagement des masses dans la vue est proposé.',1,59,68],
plaines1:['La chute dans la lumière basse','table','Ép. 1 · 05:58–06:46',4,'L’embrun prend un éclat coloré. Un bois couronne une des tables lointaines. La nature des disques lumineux reste ouverte. Aucun lac précis n’est identifié à cette chute.',59,68],
plaines2:['Les pommiers d’Horunka','verger','The Seventh Day · départ vers la grotte',3,'Le verger se trouve au nord et l’embranchement de la porte à gauche en montant. Les murs, la teinte des fruits et la forme des parcelles sont choisis.',47,48],
plaines3:['Le chemin au bord du vide','parvis-r','Memorable Song · traduction chinoise',4,'Les dalles s’abîment sur la pente, les marches descendent vers l’arche. La dernière étendue est dépourvue de garde-corps. La taille des maisons reste libre.',99,100],
vestiges0:['Au ras des roseaux','marais','The Next Day · voie de Rata',3,'L’herbe cède aux sols humides avant le canyon. Cette succession est documentée. Le platelage, le reflet vert sombre et la largeur des mares sont proposés.',44,46],
vestiges1:['L’entaille grise','canyon','The Seventh Day · Dalhari',3,'La falaise grise sépare les deux moitiés du plateau. Les parois de ce couloir, le dessin des fissures et la section du ciel sont des choix de terrain.',46,98],
vestiges2:['Medai au-dessus des lacs','medai','Aria et The Next Day · trajet oriental',3,'La présence des lacs, la route en montagne et le nom du village ont des appuis différents. La vue dominante sur les cuvettes est proposée.',32,34,44],
vestiges3:['Un seuil dans les ruines','ruines','The Seventh Day · passage oriental',7,'Les ruines se situent au nord de Medai. Les piliers coupés et la végétation à l’entrée sont des choix de composition. La suite enterrée demeure inconnue.',46,98],
tolbana0:['Sur la terrasse de Tolbana','tolbana','The Seventh Day · panorama',5,'Deux groupes de toits, un pont suspendu, des moulins clairs, puis le bois et le fût. Leur disposition dans le cadre et la faille sous le pont sont proposées.',33,51],
tolbana1:['La pelouse de la fontaine','fontaine','Ép. 2 · 00:16',5,'Un arbre brise la lumière sur l’îlot d’herbe. Les tables se détachent devant le pavage. Forme de la vasque, placement du banc et taille de la place restent à trancher.',36,61],
tolbana2:['L’amphithéâtre en plein air','theatre','Ép. 2 · 02:17–03:20',6,'Rangs incurvés, colonnes et abords d’un porche. Le lieu de rassemblement change selon le support. Les gradins sont également visibles dans le récit du septième jour.',61,51],
tolbana3:['À travers le bois du nord','clairiere','Ép. 2 · 10:21–10:53',7,'Les rais vert jaune de la série croisent le sous-bois. Aria donne la mousse dorée et la tour à gauche du regard. L’angle de la vue est proposé.',35,62],
chemins0:['Le seuil des tours rousses','pno','Ép. 1 · 02:10 et 21:15',1,'Le motif à deux tours coniques est repris pour la porte nord-ouest. L’image n’établit pas cette identité. Les remparts roses et les champs au-delà viennent du panorama de SAO 1.',1,3,57],
chemins1:['La ferme et sa cour','ferme','Aria · bord est de Tolbana',5,'Les textes placent la prairie et la ferme à l’est, la cour sous la fenêtre sud et la chambre du côté est. Grange, clôtures et texture des façades restent des choix.',37,39],
chemins2:['Dernière lumière avant la grotte','grotte','The Seventh Day · sortie du bois',7,'Il reste moins de vingt mètres de prairie avant la paroi. Le calcaire clair et le contraste entre les hautes herbes et l’ouverture sombre sont proposés.',48,49],
chemins3:['Lambris de l’église','nef','Ép. 12 · 00:25 et 01:07',9,'Les murs clairs et les lambris foncés structurent le cadre. Les accès latéraux et l’étage intérieur s’appuient sur SAO 2. La symétrie du mobilier est proposée.',8,25,65],
profondeurs0:['Grande salle du passage ouest','chambre','The Seventh Day · salle profonde',0,'La lueur du fond rend les pointes rocheuses lisibles. Largeur et profondeur approximatives sont fournies par le récit. Le profil de la voûte est un choix.',49,50],
profondeurs1:['Sous la Cité','souterrain','Ép. 12 · 07:45 et 09:35',11,'Des arcs de brique, de gros fûts et des banquettes scandent la galerie noire. Le mouvement vers le point blanc conduit à la dernière intersection. Le nombre de travées est libre.',67,69,31],
profondeurs2:['Le seuil de la salle claire','salle','Ép. 12 · 13:45–14:05',12,'Le volume central est sombre et poli, la chambre a une seule porte. Le plan retient le cube de pierre noire du roman. La lumière blanche et les ombres bleues suivent l’épisode 12.',67,22,69],
profondeurs3:['Le dernier niveau de la tour','salle-tour','Ép. 2 · 11:00–11:30 et 21:10',0,'Le bleu profond et les entrelacs reprennent l’état de repos de la salle. Les couleurs vives n’envahissent pas toutes les scènes. Les dimensions sont tirées du texte traduit.',40,42,63],
rivages0:['Au petit port','port','World Anvil · gingadude15',0,'Proposition de fan. Le port se tient à l’ouest de la grande eau. La forme des barques, le revêtement du quai et le nombre de pontons viennent du projet.',134],
rivages1:['La cabane sur la rive','cabane','Project Aincrad · VierEspada',0,'Proposition de fan. La cabane est transférée sur le lac du sud-ouest du projet. Les troncs pâles, le toit bas et le profil de l’appontement sont libres.',136],
rivages2:['Le jardin derrière le lierre','clos','Fiction audio · transcription traduite',9,'Lierre, arbres d’angle, hautes herbes sur le dallage et brèche centrale. Le raccord des ruelles est proposé. La cave ne donne pas accès au donjon du palais.',103,104],
rivages3:['À la pointe sud','rampe','Memorable Song et fiction audio',4,'Le garde-corps est propre au passage décrit. La rampe basse, les reflets métalliques et le couchant sont réunis ici dans une seule étude.',100,102]
};
const titres={
1:'SAO 1 · ch. 2',2:'SAO 1 · place',3:'SAO 1 · sortie',4:'SAO 24–25',5:'SAO 1 · dalle',6:'SAO 1 · palais',7:'SAO 2 · rue',8:'SAO 2 · église',9:'SAO 2 · accès',10:'SAO 2 · transfert',11:'SAO 1 · armes',12:'SAO 2 · carte',13:'SAO 1 · écho',14:'SAO 2 · chambres',15:'SAO 1 · plafond',16:'SAO 2 · place',17:'SAO 2 · douves',18:'SAO 2 · parc',19:'SAO 8 · premier jour',20:'SAO 8 · mur',21:'SAO 8 · hall',22:'SAO 2 · bloc',23:'SAO 10',24:'SAO 1 · superficie',25:'SAO 2 · chambres',26:'SAO 2 · quartiers',27:'SAO 2 · égouts',28:'SAO 2 · croisement',29:'SAO 2 · prison',30:'SAO 11',31:'SAO 2 · angle mort',
32:'Aria · campagne',33:'Aria · vallée',34:'Aria · boutiques',35:'Aria · lisière',36:'Aria · place',37:'Aria · ferme',38:'Progressive 4',39:'Aria · moulins',40:'Aria · salle',41:'Aria · bain',42:'Aria · seuil',43:'The Next Day',44:'The Next Day',45:'The Next Day',46:'The Seventh Day · passages',47:'The Seventh Day · village',48:'The Seventh Day · départs',49:'The Seventh Day · galeries',50:'The Seventh Day · salle',51:'The Seventh Day · vallée',52:'Retour sur le serveur',53:'Aria · cuve',55:'abec · croquis',56:'SAO 8 · image',57:'Ép. 1 · 02:10',58:'Ép. 1 · 02:31',59:'Ép. 1 · 03:19',60:'Ép. 1 · 15:06',61:'Ép. 2 · 00:16',62:'Ép. 2 · 10:21',63:'Ép. 2 · 11:00',64:'Ép. 11 · 16:49',65:'Ép. 12 · 00:02',66:'Ép. 12 · 06:50',67:'Ép. 12 · 07:45',68:'Ép. 1 · 05:58',69:'Ép. 12 · 09:35',70:'Galerie S1',71:'Gourmet Seekers',72:'Gourmet Seekers',76:'Manga',88:'Film · promotion',89:'Notice du livret',96:'Version Web',97:'Version Web',98:'Memorable Song',99:'Memorable Song',100:'Memorable Song',101:'Curable Pain',102:'Récit audio',103:'Récit audio',104:'Récit audio',131:'Commentaire',132:'Index SAOP',133:'Croquis Atwiki',134:'World Anvil',135:'World Anvil',136:'VierEspada',137:'VierEspada'
};
const routes={
 all:{name:'Les voies du nord',steps:[],lines:[],color:'#fbdb8e',title:'De la Cité à la tour',text:'Depuis les trois portes, suivez le chemin de la grotte, du canyon ou des ruines. Les pointillés indiquent les raccords libres. Les tronçons enterrés restent ouverts.'},
 ouest:{name:'Ouest · Horunka',color:'#ffe5a0',title:'De la prairie à la grotte',text:'SAO 1 privilégie la porte nord-ouest. La voie traverse le bois et gagne Horunka. Le parcours mesuré contourne les pommiers par la porte du village.',lines:['ouest','nord-bois','sortie','col'],steps:['pno','prairie','foret','horunka','bifurcation','porte-bois','racines','grotte','belvedere','hauts','col','tolbana'],gap:'Grotte non mesurée',fit:[-1510,-450,1.58]},
 centre:{name:'Centre · Rata',color:'#7ff5f0',title:'Herbages, marais et canyon',text:'Le tracé le plus court passe par Rata. Les herbages laissent place aux roseaux, puis aux parois de Dalhari. Les récits ne donnent pas la largeur du canyon.',lines:['direct','nord-raccord','col'],steps:['pn','rata','marais','canyon','col','tolbana'],fit:[-140,-867,1.93]},
 est:{name:'Est · Medai',color:'#ffa68d',title:'Entre l’eau et le rocher',text:'Le sentier de montagne reste en retrait de la rive. L’accès aux ruines est au nord de Medai. La position de la sortie et la jonction sur les hauteurs sont proposées.',lines:['est','est-raccord','fin-est','col'],steps:['pne','montagne','medai','ruines','ruines-haut','col','tolbana'],gap:'Ruines non mesurées',fit:[1130,-489,1.67]},
 tour:{name:'De Tolbana à la tour',color:'#dbff98',title:'À travers les grands arbres',text:'La route part de la porte nord de Tolbana, rejoint le bois, puis le pied de la tour. La clairière est accessible par un petit détour qui ne modifie pas cette distance.',lines:['tour'],steps:['tolbana','porte-tol','sylve','seuil-tour','tour'],fit:[-10,-3720,6.35]},
 ville:{name:'Le parc et les trois districts',color:'#fff589',title:'De la place au terrain vague',text:'Le trajet rejoint le parc de l’est 7, puis les petites rues du 6 et l’arrière-boutique de l’est 5. La rivière reste à droite sur la dernière remontée. Son franchissement est incertain.',lines:['districts','venelles'],steps:['place','etals','fruitiers','sept','allee','eglise','bosquets','six','jardins','occasion','terrain'],fit:[593,3700,7.4]},
 douve:{name:'À l’arrière du palais',color:'#8bf8eb',title:'De la place aux égouts',text:'La chaussée fait le tour du palais, en évitant le portail. La ligne mesurée s’arrête au niveau de la descente. Le schéma distinct poursuit le parcours en profondeur.',lines:['dessous'],steps:['place','arcades','palais','douve','marches'],fit:[-90,2962,12.5]},
 verger:{name:'La fourche des pommiers',color:'#ffea88',title:'Sentier du verger',text:'Depuis la fourche au nord du restaurant, le sentier de droite passe par les pommiers et rejoint la voie du sous-bois. Les deux itinéraires d’Horunka sont conservés.',lines:['pommiers'],steps:['bifurcation','verger','racines'],fit:[-2902,40,22]},
 pente:{name:'Vers le bord sud-ouest',color:'#ffdc90',title:'Le détour de Rēzeru',text:'L’entrée de bois, la rue étroite et la pente ont pour appui le livret traduit. Ce chemin d’approche partant de la prairie est entièrement proposé. Sa longueur s’arrête à la porte.',lines:['pente'],steps:['prairie','porte-r','rezeru','rue-r','arche-r','parvis-r'],fit:[-3240,2410,4.4]},
 rive:{name:'La piste du port',color:'#deb2ff',title:'Le grand lac de World Anvil',text:'Cette proposition de lecteur dessine une piste qui rejoint la rive. L’accès traverse ici un ruisseau avant de s’arrêter à quai. Les pontons sont dessinés en eau libre.',lines:['quai'],steps:['montagne','passerelle','port'],fit:[1516,720,12]},
 traverse:{name:'La traverse',color:'#deb2ff',title:'Le chemin entre les prés',text:'La proposition de gingadude15 permet de changer de voie sans repasser par la Cité. Le parcours reste au sud du marais.',lines:['traverse'],steps:['traverse','montagne'],fit:[-788,954,2.1]},
 cabane:{name:'Le sentier de pêche',color:'#deb2ff',title:'Du coteau à la cabane',text:'Une bifurcation vers la petite cabane au nord du lac. Le tracé est une transposition libre d’un motif de Project Aincrad.',lines:['peche'],steps:['table','cabane'],fit:[-3486,2480,9]}
};
const names={o:'Œuvre officielle',x:'Extrapolation',f:'Apport de fans'};
const note=data=>{
 let f=data.niveau_de_verification;
 return f.includes('passage japonais consulté')?'JP':f.includes('traduit')||f.includes('traduct')?'trad.':data.support==='Animé'?'image':'';
};
const sourceLabel=(n)=>{
 const data=A.lectures[n-1];
 const q=note(data);return (titres[n]||data.support)+(q&&q!=='image'?' · '+q:'')
};
function qualite(a){
 if(a.genre!=='o')return names[a.genre];
 const k=a.preuves[0];
 const preuves=a.preuves.filter(n=>n<132).map(n=>A.lectures[n-1]);
 if([98,99,100,101].includes(k))return 'Livret · traduction à vérifier';
 if(k>=102&&k<=104)return 'Audio · transcription traduite';
 if(k===71||k===72)return 'Récit dérivé · japonais';
 const f=A.lectures[k-1];
 if(preuves.some(v=>note(v)==='JP')&&preuves.some(v=>note(v)==='trad.'))return 'Textes japonais et traductions';
 if(f.support==='Animé')return 'Animé de 2012';
 const src=f.ensemble==='Série principale SAO'?'SAO':f.ensemble==='Récit annexe'?'Récit annexe':f.ensemble;
 return src+(note(f)==='JP'?' · japonais':note(f)==='trad.'?' · traduction':'')
}
const fin=A.pistes.find(q=>q.id==='sortie').points.slice(-2);
if(!A.pistes.some(q=>q.id==='fin-est'))A.pistes.push({id:'fin-est',kind:'projet',name:'Derniers mètres communs',points:fin,way:['col'],width:4,d:'M'+fin[0].join(' ')+'L'+fin[1].join(' ')});
const lookup=Object.fromEntries(A.pistes.map(q=>[q.id,q]));
for(let r of Object.values(routes)){
 let courbes=r.lines.map(id=>{
 const shape=document.createElementNS('http://www.w3.org/2000/svg','path');shape.setAttribute('d',lookup[id].d);
 return shape
 });
 r.long=courbes.reduce((a,b)=>a+b.getTotalLength(),0);r.courbes=courbes
}
return {images,titres,routes,names,sourceLabel,qualite};
};
