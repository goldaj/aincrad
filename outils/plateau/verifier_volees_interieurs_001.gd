extends SceneTree
## Même prédicat dans dessiner() avant les branches plan et mini-carte.
const Carte:=preload("res://interface/carte_interieurs_001.gd")
var n:=0
var erreurs:=0
func _initialize() -> void: call_deferred("_lancer")
func controle(ok:bool,msg:String)->void:
	n+=1
	if not ok:
		erreurs+=1
		printerr(msg)
func visibles(d:Dictionary,y:float)->Array[int]:
	var rep:Array[int]=[]
	for i in d.volees.size():
		if Carte.volee_visible(d,d.volees[i],y):rep.append(i)
	return rep
func _lancer()->void:
	var exemple:Dictionary={"id":100008,"superpose":true,"pieces":[[0,0,2,2,0.],[0,0,2,2,3.770135447],[0,0,2,2,7.035276422]],"volees":[[0,.001,0,0,3.771135447,1],[0,3.771135447,1,0,7.036276422,2]]}
	controle(visibles(exemple,0.)==[0],"RDC uniquement volée 1")
	controle(visibles(exemple,3.770135447)==[0,1],"niveau intermédiaire deux volées")
	controle(visibles(exemple,7.035276422)==[1],"haut uniquement volée 2")
	controle(visibles(exemple,.061)==[0],"altitude réelle du joueur au RDC")
	controle(visibles(exemple,3.831)==[0,1],"altitude réelle du joueur au palier")
	controle(visibles(exemple,7.096)==[1],"altitude réelle du joueur en haut")
	controle(visibles(exemple,1.)==[0],"choix du niveau le plus proche")
	var inverse:=exemple.duplicate(true)
	inverse.volees[1][1]=7.036276422
	inverse.volees[1][4]=3.771135447
	controle(visibles(inverse,7.035276422)==[1],"volée descendante symétrique")
	var bas:=exemple.duplicate(true)
	bas.id=1004
	controle(visibles(bas,0.)==[0,1],"ancienne carte intacte")
	bas.id=100008
	bas.superpose=false
	controle(visibles(bas,0.)==[0,1],"carte non superposée intacte")
	for chemin in OS.get_cmdline_user_args():
		if not chemin.is_absolute_path():continue
		var d:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(chemin))
		var hauteurs:=Carte.niveaux_plan(d)
		for i in hauteurs.size():
			var attendu:Array[int]=[]
			if i>0:attendu.append(i-1)
			if i<hauteurs.size()-1:attendu.append(i)
			controle(visibles(d,hauteurs[i])==attendu,"plan réel "+str(d.id)+" niveau "+str(i))
			controle(visibles(d,hauteurs[i]+.061)==attendu,"mini-carte altitude sol "+str(d.id)+" niveau "+str(i))
	print("Volées 001 : ",n," contrôles, ",erreurs," écarts")
	quit(1 if erreurs else 0)
