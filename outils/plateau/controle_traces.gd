extends SceneTree
## Contrôler le tracé réellement dessiné, indépendamment du parcours physique.
const Carte=preload("res://interface/carte_etage.gd")
var erreurs:=0
var points:=0

func _verifier(valide:bool,message:String) -> void:
	if not valide:
		erreurs+=1
		push_error(message)

func _tracer(plan:Dictionary,voie:int,reference:Array) -> void:
	var avant:=reference.duplicate(true)
	var ligne:=Carte.chemin(plan,voie)
	_verifier(not avant.is_empty() and ligne.size()==avant.size(),"Nombre de points de la voie %s"%voie)
	for i in mini(avant.size(),ligne.size()):
		var pt:Array=avant[i]
		_verifier(ligne[i]==[pt[0],pt[-1]],"Projection de la voie %s au point %s"%[voie,i])
		points+=1
	_verifier(reference==avant,"Mutation du trajet source")

func _emprises(plan:Dictionary,nom:String) -> int:
	var n:=0
	var temoin:Array=plan.batiments.duplicate(true)
	for t:Array in plan.batiments:
		for pas in [.27,.74,2.1]:
			var centre:=Vector2(184.57,112.13)
			var coins:=Carte.emprise(centre,t,pas)
			var largeur:float=t[3]/pas
			var longueur:float=t[4]/pas
			var u:Vector2=coins[1]-coins[0]
			var v:Vector2=coins[3]-coins[0]
			var seuil:=maxf(.001,largeur*longueur*.00012)
			var forme:=coins.size()==4 and (coins[0]+coins[2]).distance_to(centre*2.)<.001
			forme=forme and (coins[1]+coins[3]).distance_to(centre*2.)<.001
			forme=forme and absf(largeur-u.length())<.001 and absf(longueur-v.length())<.001
			forme=forme and absf(u.cross(v)-largeur*longueur)<seuil
			forme=forme and u.normalized().distance_to(Vector2.from_angle(t[5]))<.001
			_verifier(forme,"Emprise %s %d à %.2f m/px"%[nom,n,pas])
		n+=1
	_verifier(temoin==plan.batiments and n>0,"Mutation des emprises "+nom)
	return n

func _initialize() -> void:
	var ouest:Array=JSON.parse_string(FileAccess.get_file_as_string("res://monde/chemins.json")).routes.ouest
	_tracer({"voies":[ouest]},0,ouest)
	var tour:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://monde/passages.json")).lieux.Tour
	_verifier(tour.axe.size()==tour.cotes.size()+1 and is_equal_approx(tour.volees[-1][4],4.6),"Profil du palier 001")
	var plan:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://monde/stachion.json"))
	_tracer(plan,0,plan.voies[0])
	_tracer(plan,11,plan.lacets["11"])
	_tracer(plan,12,plan.lacets["12"])
	var retour:Array=plan.lacets["12"].duplicate(true)
	retour.reverse()
	_tracer({"voies":[ouest],"lacets":{"0":retour}},0,retour)
	_verifier(retour[0].size()==3 and retour[0][1]>retour[-1][1]+20.,"Dénivelé de Galey")
	var comptes:=_emprises(plan,"stachion")
	for nom in ["lexio","friben"]:
		var autre:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://monde/"+nom+".json"))
		comptes+=_emprises(autre,nom)
	print(comptes," emprises aux trois échelles des cartes du 006 au 008.")
	print("Carte du 001 et de Galey · ",points," points, ",erreurs," écarts.")
	quit(1 if erreurs else 0)
