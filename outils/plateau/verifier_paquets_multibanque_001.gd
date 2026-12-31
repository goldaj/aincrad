extends SceneTree
## Pilote structurel de deux banques importées distinctes, clef de fixture e99999.
## N'effectue pas de marche dans une maison réelle.
const Paquets:=preload("res://plateau/paquets_interieurs_001.gd")
var n:=0
var erreurs:=0
func _initialize()->void:call_deferred("_lancer")
func controle(ok:bool,msg:String)->void:
	n+=1
	if not ok:
		erreurs+=1
		printerr(msg)
func _lancer()->void:
	var a:=OS.get_cmdline_user_args()
	if a.size()!=2:
		quit(2)
		return
	var p:=Paquets.new()
	var lieux:Dictionary={"e99999":{"id":199999}}
	var plan:Dictionary={"mobilier":"e99999_series"}
	var ressources:=p.banques("e99999",plan)
	controle(ressources.size()==2,"deux banques")
	controle(p.configurer(a[0],lieux),"manifeste fixture")
	for r:String in ressources:controle(not ResourceLoader.exists(r),"ressource absente initialement")
	if a[1]=="incomplet":
		controle(not p.preparer("e99999",plan) and "nombre d'entrées" in p.erreur,"paquet incomplet refusé avant montage")
		for r:String in ressources:controle(not ResourceLoader.exists(r),"aucune banque montée lors du refus")
	else:
		controle(p.preparer("e99999",plan) and p.montes.get("e99999",false),"montage dual")
		var noms:Array[String]=[]
		for r:String in ressources:
			var packed:=load(r) as PackedScene
			if packed==null:
				controle(false,"scène présente après montage")
				continue
			var node:=packed.instantiate()
			controle(node.get_child_count()>0,"scène instanciée")
			noms.append(String(node.get_child(0).name))
			node.free()
		controle(noms.size()==2 and noms[0]!=noms[1],"deux contenus différents")
		var second:=Paquets.new()
		controle(second.configurer(a[0],lieux),"manifeste même ID dans nouveau registre")
		controle(not second.preparer("e99999",plan) and "conflit ressource" in second.erreur,"collision de ressources refusée avant second montage")
	print("Multibanque PCK : ",n," contrôles, ",erreurs," écarts")
	quit(1 if erreurs else 0)
