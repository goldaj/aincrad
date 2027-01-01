extends RefCounted
## Plan commun à la carte de voyage et à la mini-carte du 007.
const Plan=preload("res://interface/carte_etage.gd")
const NOMBRE=36
const GROUPES={
	"Lexio":[0,1,2,9],"Vent":[10,3,33,4],"Tripla":[5,6,7,8],
	"Hauteurs":[32,34,35],"Volupta":[11,12,13,14],"Casino":[15,16,17],
	"Côte":[18,19,31],"Pramio":[20,21,22],"Harin":[23,24,25,26],"Aiguilles":[27,28,29,30]
}
const NOMS={
	0:["Escalier",-68,-8],1:["Lexio",-51,12],5:["Tripla",10,8],10:["Verdia",10,-7],
	11:["Volupta",12,15],21:["Pramio",-69,15],24:["Harin",10,-9],
	30:["Tour",11,-8],32:["Sources",9,12],4:["Torrent",9,14],31:["Salines",10,-5]
}
const NOTES={
	0:"Au sortir de l’escalier, le vent passe entre les cuves et les ailes des distilleries.",
	1:"Au pied des halles, la ville s'ouvre sur le départ des deux routes du vent.",
	2:"Dans le dernier coude de la ruelle, l’enseigne ronde se détache au-dessus de l’entrée.",
	10:"Les pales du rouet dominent les fleurs de la prairie. Un sentier longe la passerelle.",
	12:"La vasque occupe le nord-ouest du carrefour, entre les deux bras de l’avenue.",
	13:"Du palier supérieur, la mer se découvre dans l’axe des marches fleuries.",
	14:"Au bout des terrasses, la porte découpe un rectangle de lumière sur la plage.",
	23:"Les passerelles se séparent au-dessus de l’eau, sous les arches des branches.",
	24:"En suivant les pierres du sud, l’eau passe sous le porche d’un tronc immense.",
	25:"Entre les fûts et les piliers, la lumière des clairières se reflète dans les canaux."
}

static func presenter(m:Control,dedans:bool) -> void:
	Plan.presenter(m,dedans,801,GROUPES,NOTES)

static func dessiner(c:Control) -> void:
	Plan.dessiner_plateau(c,NOMS)
