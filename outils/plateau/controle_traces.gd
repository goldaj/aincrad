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
	print("Carte du 001 et de Galey · ",points," points, ",erreurs," écarts.")
	quit(1 if erreurs else 0)
