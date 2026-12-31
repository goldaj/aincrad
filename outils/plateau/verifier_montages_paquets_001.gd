extends SceneTree
## Hôte de montage/lecture/instance hors arbre; aucun trajet, aucune collision
## ni rendu, aucun joueur. Le même module Paquets que le pilote natif.
const Paquets:=preload("res://plateau/paquets_interieurs_001.gd")
var n:=0
var erreurs:=0
var montes:int=0
func _initialize()->void:call_deferred("_lancer")
func controle(ok:bool,msg:String)->bool:
	n+=1
	if not ok:
		erreurs+=1
		printerr(msg)
	return ok
func trace(cle:String,i:int,etape:String,ms:float,nodes:=0,maillages:=0)->void:
	print("CYCLE_PAQUET ",JSON.stringify({"cle":cle,"i":i,"etape":etape,"utc":Time.get_unix_time_from_system(),"ms":ms,"memoire_godot":OS.get_static_memory_usage(),"montes":montes,"nodes":nodes,"maillages":maillages}))
func _lancer()->void:
	print("CYCLE_PID ",OS.get_process_id())
	var chemin:=""
	for a in OS.get_cmdline_user_args():
		if a.begins_with("--paquets-interieurs="):chemin=a.trim_prefix("--paquets-interieurs=")
	if not controle(FileAccess.file_exists(chemin),"manifeste absent"):
		quit(2)
		return
	var d:Dictionary=JSON.parse_string(FileAccess.get_file_as_string(chemin))
	var plans:Dictionary={}
	var lieux:Dictionary={}
	var clefs:Array=d.lieux.keys()
	clefs.sort()
	var p:=Paquets.new()
	for cle:String in clefs:
		var plan:Variant=JSON.parse_string(FileAccess.get_file_as_string("res://monde/interieurs_001_additions/"+cle+".json"))
		if not controle(plan is Dictionary,"plan absent "+cle):
			quit(2)
			return
		plans[cle]=plan
		lieux[cle]={"id":d.lieux[cle].id}
		for res:String in p.banques(cle,plan):controle(not ResourceLoader.exists(res),"banque déjà présente "+res)
	if not controle(p.configurer(chemin,lieux),"manifeste invalide: "+p.erreur):
		quit(2)
		return
	for i in clefs.size():
		var cle:String=clefs[i]
		trace(cle,i+1,"avant_montage",0.)
		var debut:=Time.get_ticks_usec()
		var ok:=p.preparer(cle,plans[cle])
		if not controle(ok,"montage refusé "+cle+" "+p.erreur):break
		montes=p.montes.size()
		controle(montes==i+1,"exactement un nouveau paquet")
		trace(cle,i+1,"montage",(Time.get_ticks_usec()-debut)*.001)
		var noeuds:=0
		var maillages:=0
		debut=Time.get_ticks_usec()
		for res:String in p.banques(cle,plans[cle]):
			var scene:=ResourceLoader.load(res,"PackedScene") as PackedScene
			if not controle(scene!=null,"PackedScene disponible "+res):continue
			var obj:=scene.instantiate()
			var enfants:=obj.find_children("*","",true,false)
			var meshes:=obj.find_children("*","MeshInstance3D",true,false)
			noeuds+=enfants.size()+1
			maillages+=meshes.size()
			controle(not obj.is_inside_tree() and maillages>0,"instance hors arbre avec maillages")
			trace(cle,i+1,"charge",(Time.get_ticks_usec()-debut)*.001,noeuds,maillages)
			obj.free()
			enfants.clear()
			meshes.clear()
			scene=null
		await process_frame
		await process_frame
		trace(cle,i+1,"libere",0.,noeuds,maillages)
		controle(p.montes.get(cle,false),"paquet reste monté après instance libérée")
	controle(montes==clefs.size(),"tous les paquets distincts montés")
	for cle:String in clefs:
		for res:String in p.banques(cle,plans[cle]):controle(ResourceLoader.exists(res),"banque toujours adressable "+res)
	print("Cycles PCK : ",n," contrôles, ",erreurs," écarts")
	quit(1 if erreurs else 0)
