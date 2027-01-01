extends RefCounted
## Les rangs des points du plan restent stables de la carte à la mini-carte.
const Plan=preload("res://interface/carte_etage.gd")
const NOMBRE=30
const GROUPES={
	"Friben":[0,1,2],"Prairie":[3,4,5],"Couronne":[6,7,8,26],"Pont sud":[9,10,11,12],
	"Jardins":[13,14,15],"Palais":[16,17,18],"Domaine":[19,20,27,29],"Pont nord":[21,22,23],
	"Est":[24,25,28]
}
const NOMS={
	0:["Seuil",-48,-6],1:["Friben",10,8],6:["Bois",9,-11],9:["Pont sud",12,-4],
	12:["Suruva",11,12],17:["Palais",12,-8],19:["Clé",10,-5],
	21:["Pont nord",11,-4],23:["Nacres",10,12],26:["Trois Chênes",-100,-12]
}
const NOTES={
	1:"L’entrée basse s’enfonce dans la roche. Au sommet, les toits suivent la courbe du piton.",
	2:"Dans la taverne, un plateau de bois poli conserve le dessin des cernes.",
	8:"À l’ouest, le cap avance entre les eaux de l’anneau et les bois de la rive.",
	12:"Les rues de la capitale ouvrent des vues sur le beffroi et sur la grande avenue.",
	13:"Deux échappées entre les buis mènent des corbeilles de fleurs aux étangs.",
	18:"Une galerie longe les reflets des flèches bleues et les fleurs de la cour.",
	28:"Entre les tentes, les balises de pierre indiquent la coupe violette. L’autre versant abrite un filon vert d’eau."
}

static func presenter(m:Control,dedans:bool) -> void:
	Plan.presenter(m,dedans,901,GROUPES,NOTES)

static func dessiner(c:Control) -> void:
	Plan.dessiner_plateau(c,NOMS)
