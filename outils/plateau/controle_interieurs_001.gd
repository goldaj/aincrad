extends SceneTree
## Contrôle local des pièces et des cadrages, depuis la banque réellement chargée en jeu.
## --lieu=palais --sortie=D:/... --profils=2 [--vues=nef,galerie] [--serie=...]
## En mode sans affichage, relever appuis et volumes sans fabriquer d'image.

const Passages := preload("res://plateau/passages.gd")
const Options := preload("res://preferences.gd")
const Interieurs := preload("res://plateau/interieurs_001.gd")

class Observateur extends CharacterBody3D:
	var camera:=Camera3D.new()

var anomalies:=preload("res://anomalies.gd").new()
var erreurs:=0
var n:=0
var args:Dictionary={}
var profil:=2
var images:=false
var sortie:=""
var options:=Options.new(true)

func _initialize() -> void:
	OS.add_logger(anomalies)
	call_deferred("_lancer")

func _verifier(ok:bool,nom:String) -> void:
	n+=1
	if not ok:
		erreurs+=1
		printerr("Écart ",nom)

func _lancer() -> void:
	for a in OS.get_cmdline_user_args():
		args[a.get_slice("=",0)]=a.get_slice("=",1)
	images=DisplayServer.get_name()!="headless"
	sortie=args.get("--sortie","")
	if images and (not sortie.is_absolute_path() or DirAccess.make_dir_recursive_absolute(sortie)!=OK):
		printerr("Choisir un répertoire de sortie absolu hors du jeu")
		quit(2)
		return
	profil=int(args.get("--profils","2"))
	options.qualite(profil)
	options.donnees.soir=float(args.get("--soir","0."))
	options.appliquer(root,false,true)
	var catalogue:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://monde/interieurs_001.json"))
	var lieu:String=args.get("--lieu","tout")
	var lieux:Array=catalogue.lieux.keys() if lieu=="tout" else Array(lieu.split(","))
	print("Profil ",Options.nom_qualite(options.donnees,true)," · ",root.size," · ",options.dimensions(root.size))
	var bruit:=_bruit()
	for cle:String in lieux:
		if catalogue.lieux.has(cle):
			await _piece(cle,catalogue.lieux[cle],bruit)
		else:
			_verifier(false,"lieu inconnu "+cle)
	var bilan:=anomalies.bilan()
	OS.remove_logger(anomalies)
	_verifier(bilan.scripts==0 and bilan.shaders==0,"moteur "+str(bilan))
	print("Intérieurs 001    ",n," contrôles, ",erreurs," écarts")
	quit(1 if erreurs else 0)

func _bruit() -> ImageTexture:
	# Paramètres de la matière de jeu, sans charger le ciel extérieur.
	var generateur:=FastNoiseLite.new()
	generateur.seed=43057
	generateur.frequency=.012
	generateur.fractal_octaves=5
	generateur.fractal_gain=.51
	var texture:=generateur.get_seamless_image(512,512)
	texture.generate_mipmaps()
	return ImageTexture.create_from_image(texture)

func _piece(cle:String,d:Dictionary,bruit:ImageTexture) -> void:
	var p:=Passages.new()
	var observateur:=Observateur.new()
	root.add_child(p)
	p.joueur=observateur
	var camera:=observateur.camera
	p.add_child(observateur)
	observateur.add_child(camera)
	camera.current=true
	camera.near=.054
	camera.far=740.
	p.dossier=Interieurs.DOSSIER
	p._charger(cle,true)
	_verifier(p.banques.has(cle),cle+" · banque")
	if not p.banques.has(cle):
		p.queue_free()
		return
	p.salle=Node3D.new()
	p.salle.position=Vector3(d.centre[0],d.centre[1],d.centre[2])
	p.add_child(p.salle)
	p.plan=d
	p.site=cle
	p.entree=int(d.id)
	p.surface=Interieurs.matiere(d,bruit)
	if images and d.ambiance!="fer":
		_verifier(Interieurs.Matieres.monter([p.surface])>0,cle+" · matières")
	p._coque(p.banques[cle])
	p.lanterne=p._foyer("ffe3bd",6.58,1.14)
	p.lanterne.visible=p.lampe_allumee and not args.has("--sans-lanterne")
	camera.environment=Interieurs.ambiance(d)
	Interieurs.regler(p,Options.Portees.niveau(options.donnees),options.donnees.ombres>0,options.donnees.soir)
	await physics_frame
	await physics_frame
	var vues:Dictionary=d.vues
	if args.has("--serie"):
		vues=JSON.parse_string(FileAccess.get_file_as_string(args["--serie"]))
	var filtre:String=args.get("--vues","tout")
	var ids:Array=vues.keys() if filtre=="tout" else Array(filtre.split(","))
	for id:String in ids:
		if not vues.has(id):
			_verifier(false,cle+" · vue inconnue "+id)
			continue
		var pose:Array=vues[id]
		var point:=Vector3(pose[0],pose[1],pose[2])
		var but:=Vector3(pose[3],pose[4],pose[5])
		var depart:Vector3=point+p.salle.position
		var contact:Vector3=p.appui(depart)
		var dy:float=depart.y-contact.y+.061
		var haut:bool=pose.size()>7 and pose[7]>0.
		_verifier(contact.is_finite() and (haut or absf(dy-1.67)<.23),cle+" · appui "+id+" · %.2f m"%dy)
		var rayon:=PhysicsRayQueryParameters3D.create(depart,depart+Vector3.UP*.133,p.COUCHE)
		_verifier(p.sonder(rayon).is_empty(),cle+" · tête "+id)
		if not images: continue
		observateur.global_position=depart-Vector3.UP*1.67
		camera.global_position=depart
		camera.look_at(but+p.salle.position)
		camera.fov=pose[6]
		camera.v_offset=pose[8] if pose.size()>8 else 0.
		if pose.size()>9: camera.rotate_object_local(Vector3.BACK,deg_to_rad(pose[9]))
		p.suivre(depart,Vector3.ZERO,true)
		for j in maxi(4,int(args.get("--stabilisation","12"))):
			p.suivre(depart)
			await process_frame
		await RenderingServer.frame_post_draw
		var img:=root.get_texture().get_image()
		var fichier:=sortie.path_join(str(profil)+"-"+id+".png")
		_verifier(img.save_png(fichier)==OK,cle+" · écriture "+id)
		print("Vue ",cle," · ",id," · ",img.get_size()," · ",snappedf(dy,.001)," m")
	p.queue_free()
	await process_frame
