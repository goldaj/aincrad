extends SceneTree
## Contrôle local des pièces et des cadrages, depuis la banque réellement chargée en jeu.
## --lieu=palais --sortie=D:/... --profils=2 [--vues=nef,galerie] [--serie=...]
## En mode sans affichage, relever appuis et volumes sans fabriquer d'image.

const Passages := preload("res://plateau/passages.gd")
const Marche := preload("res://marche.gd")
const Options := preload("res://preferences.gd")
const Interieurs := preload("res://plateau/interieurs_001.gd")

class Observateur extends CharacterBody3D:
	var camera:=Camera3D.new()

var anomalies:=preload("res://anomalies.gd").new()
var erreurs:=0
var n:=0
var args:Dictionary={}
var profil:=2
var plusieurs_lieux:=false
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
	var registre:=Interieurs.new()
	registre.installer(catalogue,Interieurs.Adresses.lire_index())
	var lieu:String=args.get("--lieu","tout")
	var lieux:Array=registre.cles if lieu=="tout" else Array(lieu.split(","))
	plusieurs_lieux=lieux.size()>1
	print("Profil ",Options.nom_qualite(options.donnees,true)," · ",root.size," · ",options.dimensions(root.size))
	var bruit:=_bruit()
	for cle:String in lieux:
		if registre.lieux.has(cle):
			var plan:=registre.plan_du_lieu(cle)
			if not plan.is_empty(): await _piece(cle,plan,bruit)
			else: _verifier(false,"plan introuvable "+cle)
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

func _voie(p:Node3D,v:Array) -> String:
	# Tester le gabarit du joueur sur toute la volée, y compris au-dessous du plancher haut.
	var a:=Vector3(v[0],v[1],v[2])
	var b:=Vector3(v[3],v[4],v[5])
	var longueur:=Vector2(b.x-a.x,b.z-a.z).length()
	if longueur<.05 or v[6]<Marche.RAYON*2.: return "dimensions invalides"
	var capsule:=CapsuleShape3D.new()
	capsule.radius=Marche.RAYON
	capsule.height=Marche.HAUTEUR
	var etat:=p.get_world_3d().direct_space_state
	var requete:=PhysicsShapeQueryParameters3D.new()
	requete.shape=capsule
	requete.collision_mask=Passages.COUCHE
	# Le point de tangence sur une pente se trouve en avant du centre.
	var appui:=Marche.RAYON*(a.distance_to(b)/longueur-1.)+.019
	var pas:=ceili(longueur/.145)
	for i in range(pas+1):
		var ici:=a.lerp(b,float(i)/pas)
		var bas:Vector3=ici+p.salle.global_position
		var verticale:=PhysicsRayQueryParameters3D.create(bas+Vector3.UP*.105,bas-Vector3.UP*.119,Passages.COUCHE)
		if etat.intersect_ray(verticale).is_empty(): return "appui manquant près de "+str(ici)
		requete.transform=Transform3D(Basis.IDENTITY,bas+Vector3.UP*(appui+Marche.HAUTEUR*.5))
		if not etat.intersect_shape(requete,1).is_empty(): return "volume occupé près de "+str(ici)
	return ""

func _poste(p:Node3D,sol:Vector3) -> String:
	# La tête peut être libre tandis qu'une banquette traverse les jambes.
	var capsule:=CapsuleShape3D.new()
	capsule.radius=Marche.RAYON
	capsule.height=Marche.HAUTEUR
	var rayon:=PhysicsRayQueryParameters3D.create(sol+Vector3.UP*.128,sol-Vector3.UP*.128,p.COUCHE)
	var etat:=p.get_world_3d().direct_space_state
	var impact:=etat.intersect_ray(rayon)
	if impact.is_empty():return "sol absent"
	var verticale:float=impact.normal.y
	if verticale<.661:return "pente trop forte"
	var tangence:float=Marche.RAYON*(1./verticale-1.)
	var requete:=PhysicsShapeQueryParameters3D.new()
	requete.shape=capsule
	requete.collision_mask=Passages.COUCHE
	requete.transform=Transform3D(Basis.IDENTITY,sol+Vector3.UP*(.023+tangence+Marche.HAUTEUR*.5))
	return "" if etat.intersect_shape(requete,1).is_empty() else "volume occupé"

func _garde(d:Dictionary) -> void:
	# Borne sur le tour entier, y compris les arêtes entre les sommets.
	# La norme radiale est convexe. Sa valeur maximale est atteinte sur un sommet.
	var source:PackedScene=load("res://art/bati-vallee.glb")
	var etat:=source.get_state()
	var nb:=0
	var a:float=d.machine[3]
	var normale:=Vector2(-sin(a),cos(a))
	var cheminees:=INF
	for z in [-1.217,-1.827]:
		var cheminee:=Vector2(.659,z)-Vector2(d.machine[0],d.machine[1])
		cheminees=minf(cheminees,normale.dot(cheminee)-absf(normale.x)*.245-absf(normale.y)*.231-7.2)
	for i in etat.get_node_count():
		var nom:=String(etat.get_node_name(i))
		if not nom.begins_with("Ailes_"):continue
		for k in etat.get_node_property_count(i):
			if etat.get_node_property_name(i,k)!=&"mesh":continue
			var mesh:Mesh=etat.get_node_property_value(i,k)
			var base:=preload("res://plateau/bati.gd").axe_voiles(Transform3D.IDENTITY,"Eolienne0_0")
			var rayon:=.0
			var epaisseur:=.0
			var retrait:=INF
			for surface in mesh.get_surface_count():
				for p:Vector3 in mesh.surface_get_arrays(surface)[Mesh.ARRAY_VERTEX]:
					var u:=base.basis*p
					rayon=maxf(rayon,Vector2(u.x,u.y).length())
					epaisseur=maxf(epaisseur,u.z)
					retrait=minf(retrait,u.z)
			# Le rayon de la plate-forme extérieure inclut les montants de la galerie.
			# La mise à l'échelle de chaque tour est identique sur le rayon et l'axe Z.
			var libre:=base.origin.z+retrait-6.58
			_verifier(libre>.15,nom+" · le revers des voiles reste devant la galerie")
			var garde:=base.origin.y-rayon-5.978
			_verifier(rayon>11. and garde>.25,nom+" · passage au-dessus du fournil")
			_verifier(cheminees-epaisseur>.25,nom+" · distance aux deux souches")
			print(nom," · garde toiture ",snappedf(garde,.001)," m, souches ",snappedf(cheminees-epaisseur,.001)," m, galerie ",snappedf(libre,.001)," m avant échelle")
			nb+=1
	_verifier(nb==3,"trois résolutions des ailes")

func _pivots(p:Node3D,cle:String,d:Dictionary) -> void:
	var attendus:=0
	var vus:=0
	for nom:String in d.pivots:
		var poses:Array=d.series.get(nom,[])
		var valeurs:Array=d.pivots[nom]
		attendus+=poses.size()
		_verifier(not poses.is_empty() and poses.size()==valeurs.size(),cle+" · nombre de pivots "+nom)
		for v:Array in valeurs:
			_verifier(v.size()==4 and v[0]!=0. and v[0]==int(v[0]) and v[1]>=0. and v[1]<=TAU and v[3] in [0.,1.,2.,3.,4.] and (v[3]<2. or d.has("moulin")),cle+" · cadence "+nom)
			if v[3]==3.:
				_verifier(is_equal_approx(v[0]*v[1],roundf(v[0]*v[1])),cle+" · roulement continu de "+nom)
	if not images: return
	for objet:Node in p.salle.get_children():
		if not objet is MeshInstance3D or objet.material_override!=p.surface: continue
		var reglage:Variant=objet.get_instance_shader_parameter("pivot_local")
		if not reglage is Vector4 or reglage.x==0.: continue
		vus+=1
		var boite:AABB=objet.mesh.get_aabb()
		var rayon:=boite.get_center().length()+boite.size.length()*.5
		_verifier(objet.custom_aabb.size.x>=2.*rayon-.0001 and objet.custom_aabb.get_center().length()<.001,cle+" · volume du mécanisme")
	_verifier(vus==attendus,cle+" · mécanismes montés "+str(vus)+"/"+str(attendus))


func _voisins(p:Node3D,cle:String,d:Dictionary) -> void:
	# La répartition visuelle ne doit ni écraser les derniers exemplaires,
	# ni modifier l'altitude ou le cap d'une maison à la limite des cellules.
	var cour:Dictionary=d.abords
	var materiaux:Dictionary=p.salle.get_meta(Interieurs.Fenetres.CLE,{})
	if not materiaux.has("vue"):
		_verifier(false,cle+" · matière de la vue")
		return
	var origine:=Vector3(d.seuil[0],cour.sol,d.seuil[1])
	var base:=Basis(Vector3.UP,atan2(d.dehors[0],d.dehors[1]))
	var vers_piece:=Transform3D(base,origine).affine_inverse()
	var registre:Dictionary={}
	var total:=0
	for banque:Dictionary in cour.lots.values():
		for poses:Array in banque.values():
			for f:Array in poses:
				var t:=Transform3D(Vector3(f[0],f[4],f[8]),Vector3(f[1],f[5],f[9]),Vector3(f[2],f[6],f[10]),Vector3(f[3],f[7],f[11]))
				var pose:=vers_piece*t
				var clef:=Vector3i((pose.origin*.1).round())
				if not registre.has(clef): registre[clef]=[]
				registre[clef].append(pose)
				total+=1
	if cour.has("voiles"):
		var relais:Node=p.salle.get_node("Entrainement")
		_verifier(cour.voiles.size()==3,"trois rotors de la vallée")
		for nom:String in cour.voiles:
			for f:Array in cour.voiles[nom]:
				var tour:=Transform3D(Vector3(f[0],f[4],f[8]),Vector3(f[1],f[5],f[9]),Vector3(f[2],f[6],f[10]),Vector3(f[3],f[7],f[11]))
				var pivot:Transform3D=(vers_piece*tour).translated_local(Vector3(.0,18.55,7.2))
				if nom.begins_with("Eolienne0_"): pivot=pivot.scaled_local(Vector3(.936,.936,1.))
				var voile:=pivot.rotated_local(Vector3.BACK,relais.phase+fposmod(f[3]*.1769,PI*.5))
				var repere:=Vector3i((voile.origin*.1).round())
				if not registre.has(repere):registre[repere]=[]
				registre[repere].append(voile)
				total+=1
	var objets:=0
	var absents:=total
	var inattendus:=0
	var sans_matrice:=0
	for objet in p.salle.get_children():
		if not objet is GeometryInstance3D or objet.material_override!=materiaux.vue:continue
		if objet is MeshInstance3D and String(objet.name).begins_with("Perspective"): continue
		var poses:Array[Transform3D]=[]
		objets+=1
		if objet is MeshInstance3D:
			poses.append(objet.transform)
		elif objet is MultiMeshInstance3D:
			# Le moteur factice de --headless compte les instances, mais ne
			# restitue pas leurs matrices. Leur concordance exige un rendu.
			if not images:
				sans_matrice+=objet.multimesh.instance_count
				continue
			for i in objet.multimesh.instance_count:
				poses.append(objet.transform*objet.multimesh.get_instance_transform(i))
		for t:Transform3D in poses:
			var clef:=Vector3i((t.origin*.1).round())
			var groupe:Array=registre.get(clef,[])
			var trouve:=false
			for i in groupe.size():
				if not t.is_equal_approx(groupe[i]): continue
				trouve=true
				groupe.remove_at(i)
				absents-=1
				break
			if not trouve:inattendus+=1
	absents-=sans_matrice
	_verifier(not absents and not inattendus,"%s · parcelles manquantes %d ou inattendues %d"%[cle,absents,inattendus])
	print(cle," · ",total," poses de rue, ",objets," nœuds, ",absents," manques, ",inattendus," écarts, ",sans_matrice," matrices à vérifier en rendu")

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
	_verifier(Interieurs.charger_lieu(p,cle,d),cle+" · banque")
	if d.has("mobilier"):
		_verifier(p.banques.get(cle,{}).has_all(d.series.keys()) and not p.banques.has(d.mobilier),cle+" · séries")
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
	if d.has("contact"):
		var masque:Texture2D=p.surface.get_shader_parameter("masque_contact")
		_verifier(masque!=null and masque.get_size()==Vector2(d.contact.taille[0],d.contact.taille[1]*d.contact.sols.size()),cle+" · contacts")
	if d.has("abords"):
		_verifier(not d.abords.lots.is_empty(),cle+" · modèles voisins")
	if images and d.ambiance!="fer":
		_verifier(Interieurs.Matieres.monter([p.surface])>0,cle+" · matières")
	Interieurs.assembler(p,p.banques[cle])
	p.lanterne=p._foyer("ffe3bd",6.58,1.14)
	p.lanterne.visible=p.lampe_allumee and not args.has("--sans-lanterne")
	camera.environment=Interieurs.ambiance(d)
	Interieurs.regler(p,Options.Portees.niveau(options.donnees),options.donnees.ombres>0,options.donnees.soir)
	if args.has("--sans-halo"): camera.environment.glow_enabled=false
	await physics_frame
	await physics_frame
	if d.get("abords",{}).get("panorama",false): _voisins(p,cle,d)
	if cle=="carillon":_garde(d)
	if d.has("pivots"): _pivots(p,cle,d)
	for i in d.volees.size():
		var remarque:=_voie(p,d.volees[i])
		_verifier(remarque.is_empty(),cle+" · volée "+str(i+1)+" "+remarque)
	for t:Array in d.stations:
		var sol:=Vector3(t[1],t[3] if t.size()>3 else .0,t[2])+p.salle.position
		var remarque:=_poste(p,sol)
		_verifier(remarque.is_empty(),cle+" · repère "+str(t[0])+" "+remarque)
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
		if not haut:
			var remarque:=_poste(p,depart-Vector3.UP*1.67)
			_verifier(remarque.is_empty(),cle+" · cadrage à pied "+id+" "+remarque)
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
		var prefixe:=cle+"-" if plusieurs_lieux else ""
		var fichier:=sortie.path_join(str(profil)+"-"+prefixe+id+".png")
		_verifier(img.save_png(fichier)==OK,cle+" · écriture "+id)
		print("Vue ",cle," · ",id," · ",img.get_size()," · ",snappedf(dy,.001)," m")
	p.queue_free()
	await process_frame
