extends SceneTree
## Banc PC du premier plateau. Charge le jeu réel avec -- --jouer --lieu=palais,douves.
## Les franchissements se font au sol avec la commande E et la carte du jeu.
## Aucune commande du bureau n'est lue ni émise par le banc.
const PlansInterieurs:=preload("res://interface/carte_interieurs_001.gd")
const Itineraires := {
	"occasion":[[0,-7.794],[0,-13.523],[0,-8.32],[-8.574,-8.479],[-15.922,-8.601],
		[-15.887,-12.289],[-12.21,-12.326],[-12.165,-4.031],[-9.217,-3.987],[-5.884,-4.066],
		[-5.557,-7.968],[0.148,-8.156],[6.083,-8.167],[6.092,-3.377],[11.711,-3.144],
		[12.839,-3.305],[12.689,-8.404],[18.829,-8.854],[18.907,-9.443],[20.54,-9.608],
		[20.456,-13.455],[9.612,-13.445,3.87],[8.014,-11.637,3.87],[7.993,-8.682,3.87],[15.035,-8.783,3.87],
		[12.16,-8.564,3.87],[12.149,-3.424,3.87],[8.037,-3.325,3.87],[5.314,-2.628,3.87],[4.899,-2.192,3.87],
		[3.714,-2.037,3.87],[-5.442,-1.862,3.87],[-6.292,-4.568,3.87],[-6.248,-10.947,3.87],[-12.776,-11.74,3.87],
		[-13.942,-7.449,3.87],[-14.28,-5.806,3.87],[-12.844,-4.374,3.87],[-10.568,-3.206,3.87],[-8.138,-3.442,3.87],
		[-7.949,-6.211,3.87]],
	"armurerie":[[0,-5.074],[0,-3.747],[8.93,-3.729],[9.055,-7.445],[9.377,-12.179],
		[5.324,-12.294],[5.275,-8.347],[0.11,-8.299],[-5.677,-8.285],[-5.743,-4.143],
		[-10.745,-4.125],[-11.767,-4.257],[-11.891,-10.851],[-13.513,-10.946],[-13.518,-12.316],
		[-3.224,-12.313,3.94],[-3.201,-10.518,3.94],[-5.615,-10.523,3.94],[-5.748,-3.021,3.94],[-5.821,-10.528,3.94],
		[-3.37,-10.554,3.94],[0.03,-11.742,3.94],[7.544,-11.705,3.94],[6.167,-8.592,3.94],[6.224,-5.276,3.94],
		[5.889,-3.531,3.94],[12.592,-3.654,3.94],[12.697,-7.952,3.94],[10.732,-9.419,3.94],[7.036,-9.27,3.94]],
	"auberge":[[0,-6.623],[0.091,-14.996],[0.08,-7.265],[10.136,-7.265],[10.11,-11.858],
		[16.719,-11.897],[16.719,-16.882],[16.669,-11.932],[10.112,-11.937],[10.156,-7.238],
		[-13.447,-7.21],[-13.447,-14.929],[-21.422,-14.907],[-21.46,-17.658],[-9.367,-17.658,4.21],
		[-8.542,-10.536,4.21],[-13.623,-10.542,4.21],[-8.551,-10.542,4.21],[-8.551,-3.537,4.21],[-14.248,-3.537,4.21],
		[-8.471,-3.537,4.21],[0.011,-3.529,4.21],[8.574,-3.541,4.21],[14.493,-3.546,4.21],[8.561,-3.539,4.21],
		[8.571,-10.544,4.21],[13.615,-10.541,4.21],[8.566,-10.544,4.21],[8.576,-15.682,4.21],[20.513,-15.688,4.21],
		[20.537,-17.666,4.21],[9.19,-17.658,7.32],[8.58,-10.542,7.32],[14.347,-10.537,7.32],[8.554,-10.51,7.32],
		[8.602,-3.536,7.32],[14.424,-3.536,7.32],[8.578,-3.532,7.32],[-8.562,-3.531,7.32],[-15.426,-3.535,7.32],
		[-8.563,-3.54,7.32],[-8.567,-10.53,7.32],[-14.757,-10.539,7.32],[-8.572,-10.54,7.32],[-8.556,-17.968,7.32],
		[-15.074,-18.611,7.32]],
	"ecurie":[[0,-5.48],[-4.192,-5.499],[-4.263,-3.289],[-4.162,-6.617],[-2.612,-6.76],
		[0.01,-6.691],[0.862,-7.276],[0.852,-5.542],[4.161,-5.524],[4.152,-1.848],
		[4.121,-6.334],[7.451,-6.483],[7.524,-8.178],[8.342,-6.421],[8.303,-1.053]],
	"grange":[[0.006,-3.288],[3.847,-3.273],[4.777,-5.578],[5.914,-5.596],[4.161,-5.504],
		[3.83,-3.318],[-4.303,-3.341],[-4.789,-3.792],[-4.975,-3.73],[-5.054,-6.639],[-5.644,-6.644],
		[-4.721,-6.659],[2.125,-6.653,2.963],[2.047,-3.474,2.963],[4.834,-3.525,2.963],[4.745,-5.808,2.963],
		[2.132,-5.637,2.963],[1.842,-2.974,2.963]],
	"ferme":[[0,-4.566],[3.57,-4.566],[3.56,-3.324],[8.6,-3.324],[8.599,-10.217],
		[3.418,-10.219],[0,-10.22],[0,-5.953],[-9.787,-5.952],[-9.916,-2.811],
		[-9.934,-11.843],[-0.378,-11.843,3.588],[-0.013,-8.858,3.588],[-6.998,-8.896,3.588],[-0.013,-8.863,3.588],
		[0,-4.373,3.588],[6.423,-4.363,3.588],[6.42,-11.718,3.588],[6.42,-4.378,3.588],[8.872,-4.298,3.588],
		[0,-4.321,3.588],[-6.917,-4.354,3.588],[-8.542,-5.361,3.588],[-10.913,-5.371,3.588],[-9.281,-3.318,3.588],
		[-10.311,-3.223,3.588],[-8.544,-3.401,3.588],[-8.448,-1.123,3.588]],
	"palais":[[0,-20.56],[0,-16.52],[17.314,-16.52],[17.314,-34.7],[0,-34.7]],
	"eglise":[[0,-20.8],[8.611,-20.8],[0,-20.8],[0,-39.62],[0,-43.641,.332],
		[3,-43.069,.332],[3,-47.647,.332],[0,-47.647,.332],[-2.973,-47.647,.332],[-2.973,-42.012,.332],[0,-42.012,.332],
		[0,-34.415],[-15.553,-34.415],[-15.58,-23.116],[-19.037,-23.116],
		[-19.037,-11.758,4.686],[-12.364,-11.758,4.686],[-12.364,-31.25,4.686],
		[-16.908,-31.25,4.686],[-12.364,-31.25,4.686],[-12.364,-20.456,4.686],
		[-16.891,-20.456,4.686],[-12.364,-20.456,4.686],[-12.364,-4.978,4.686],
		[-16.792,-4.978,4.686],[-12.364,-4.978,4.686],[-12.364,-11.754,4.686],
		[-19.037,-11.754,4.686],[-19.037,-23.154],[-16.461,-23.154],
		[-16.452,-10.141],[-14.998,-9.843],[-14.998,-3.106]],
	"douves":[[0,-13,-3.4],[32,-13,-3.4],[32,-21,-3.4],[32,-46,-12.92],[32,-81,-12.92],
		[32,-98,-17.34],[32,-120.8,-17.34],[66.4,-120.8,-17.34],[66.4,-142.17,-17.34],
		[66.4,-105.9,-17.34],[66.4,-120.8,-17.34],[94.39,-120.8,-17.34],
		[94.39,-123.05,-17.34],[98.41,-123.05,-17.34],[98.41,-120.8,-17.34]],
}
var jeu:Node3D
var p:Node3D
var j:CharacterBody3D
var m:Control
var n:=0
var echecs:=0
var args:Dictionary={}
var vu:=""
var images:=false
var sortie:=""

func _initialize() -> void:
	call_deferred("_lancer")

func controle(ok:bool,nom:String) -> bool:
	n+=1
	if not ok:
		echecs+=1
		printerr("Écart ",vu," · ",nom," ",j.position-p.salle.position if p.salle else j.position)
	return ok

func attendre(tours:=15) -> void:
	for i in tours: await physics_frame

func _lancer() -> void:
	for a in OS.get_cmdline_user_args(): args[a.get_slice("=",0)]=a.get_slice("=",1)
	images=DisplayServer.get_name()!="headless"
	sortie=args.get("--sortie","")
	if images and (not sortie.is_absolute_path() or DirAccess.make_dir_recursive_absolute(sortie)!=OK):
		printerr("Choisir un répertoire de sortie absolu hors du jeu")
		quit(2)
		return
	jeu=load("res://horunka.tscn").instantiate()
	jeu.anomalies=jeu.Anomalies.new()
	OS.add_logger(jeu.anomalies)
	root.add_child(jeu)
	# Activer l'injection des axes après l'initialisation normale pour isoler ce scénario.
	jeu.test=true
	jeu.commande_test=Vector3.ZERO
	j=jeu.joueur
	p=jeu.passages
	m=jeu.interface
	if not jeu.demarre: jeu._jouer()
	await attendre()
	var filtres:String=args.get("--lieu","tout")
	var liste:Array=p.interieurs.cles if filtres=="tout" else Array(filtres.split(","))
	for cle:String in liste:
		vu=cle
		if not controle(p.interieurs.lieux.has(cle),"absent du catalogue"): continue
		var d:Dictionary=p.interieurs.lieux[cle]
		await etudier(cle,d)
		if not p.actif(): await autres_portes(d)
		print("Seuil ",cle," · ",n," contrôles cumulés, ",echecs," écarts, ",snappedf(j.distance,.01)," m à pied")
	jeu.commande_test=Vector3.ZERO
	var bilan:Dictionary=jeu.anomalies.bilan()
	controle(bilan.scripts==0 and bilan.shaders==0,"moteur "+str(bilan))
	print("Accès 001    ",n," contrôles, ",echecs," écarts")
	jeu._fermer(1 if echecs else 0)

func capture(nom:String) -> void:
	if not images: return
	for i in int(args.get("--stabilisation","12")): await process_frame
	await RenderingServer.frame_post_draw
	var fichier:=sortie.path_join("2-"+vu+"-"+nom+".png")
	controle(root.get_texture().get_image().save_png(fichier)==OK,"capture "+nom)

func face(angle:float,inclinaison:=0.) -> void:
	j.cap=angle
	j.tangage=inclinaison
	j.camera.rotation=Vector3(inclinaison,angle,0.)

func marcher(chemin:Array) -> bool:
	var a:Vector3=p.salle.position
	for cible:Array in chemin:
		var b:=Vector3(cible[0],float(cible[2]) if cible.size()>2 else .0,cible[1])+a
		var delta:Vector3=b-j.position
		delta.y=0.
		var delai:=ceili((delta.length()/4.12+1.25)*Engine.physics_ticks_per_second)
		var precedent:Vector3=j.position
		var calage:=0
		while delta.length()>.116 and delai>0:
			face(atan2(-delta.x,-delta.z))
			jeu.commande_test=Vector3.FORWARD*minf(1.,delta.length()*2.9)
			await physics_frame
			delta=b-j.position
			delta.y=0.
			delai-=1
			calage=calage+1 if j.position.distance_to(precedent)<.0025 else 0
			precedent=j.position
			if calage>18: break
		jeu.commande_test=Vector3.ZERO
		await attendre(7)
		if not controle(j.position.distance_to(b)<.245 and j.is_on_floor(),"marche vers "+str(cible)): return false
	return true

func franchir(id:int,dedans:bool) -> bool:
	if not controle(j.is_on_floor() and p.trouver()==id and not p._indication(id).is_empty(),"E au seuil "+str(id)): return false
	p.demander()
	if not controle(p.bascule==id,"début du fondu"): return false
	await attendre(ceili(Engine.physics_ticks_per_second*.89))
	return controle(p.actif()==dedans and p.fondu<=0. and p.bascule==-1,"fin du fondu")

func liberations() -> void:
	controle(not p.actif() and p.salle==null and p.banques.is_empty() and p.lumieres.is_empty(),"libération")
	controle(j.collision_mask==7 and j.camera.environment==null and j.mobile.environment==null,"retour de l’éclairage et des appuis")
	controle(jeu.village.is_processing() and jeu.village.visible and j.is_on_floor(),"retour sur le plateau")

func photos(cle:String,d:Dictionary) -> void:
	var ici:Vector3=j.position
	var initial:float=j.camera.fov
	var cible:String=args.get("--cadre","")
	j.basculer()
	var molette:=InputEventMouseButton.new()
	molette.pressed=true
	molette.alt_pressed=true
	molette.button_index=MOUSE_BUTTON_WHEEL_UP
	controle(p.interieurs.zoom(p,molette) and absf(j.mobile.fov-initial+1.)<.01,"zoom en vol")
	for nom:String in d.vues:
		if cible!="tout" and not nom in cible.split(","): continue
		var pose:Array=d.vues[nom]
		var point:Vector3=Vector3(pose[0],pose[1],pose[2])+p.salle.position
		var visee:Vector3=Vector3(pose[3],pose[4],pose[5])+p.salle.position
		j.mobile.global_position=point
		j.mobile.look_at(visee)
		j.mobile.fov=pose[6]
		j.cap=j.mobile.rotation.y
		j.tangage=j.mobile.rotation.x
		if pose.size()>9: j.mobile.rotate_object_local(Vector3.BACK,deg_to_rad(pose[9]))
		await attendre(4)
		controle(j.libre and j.mobile.global_position.distance_to(point)<.002,"position de la caméra "+nom)
		controle(absf(j.mobile.fov-pose[6])<.001 and (-j.mobile.global_basis.z).dot(point.direction_to(visee))>.99999,"visée "+nom)
		if images:
			m.hide()
			await capture(nom)
			m.show()
	j.basculer()
	await attendre(5)
	controle(j.position.distance_to(ici)<.037 and not j.libre and absf(j.mobile.fov-initial)<.001,"restitution "+cle)

func autres_portes(d:Dictionary) -> void:
	for lien:Dictionary in d.get("issues",[]):
		var id:=int(lien.id)
		p.interieurs.rejoindre(p,id)
		await attendre(26)
		controle(j.is_on_floor() and j.accessible(j.position),"recul à "+lien.rue)
		await capture("exterieur"+str(id))
		if not await franchir(id,true): return
		var point:Vector3=p.interieurs.point_issue(lien)
		var axe:Vector3=p.interieurs.axe_interieur(lien)
		var but:Vector3=p.salle.position+point-axe*float(lien.accueil)
		controle(j.is_on_floor() and j.accessible(j.position) and j.position.distance_to(but)<.176,"arrivée depuis "+lien.rue)
		controle(p._indication(p.trouver()).is_empty(),"dos à la porte intérieure "+lien.rue)
		# La boutique relie réellement les deux rues par l'allée sous l'horloge.
		if d.id==1009 and not args.has("--court"):
			var face_rue:=atan2(d.dehors[0],d.dehors[1])
			if not await marcher([[0.,-9.526],[0.,-2.249]]): return
			face(PI)
			if not await franchir(int(d.id),false): return
			liberations()
			var attendu:=Vector2(d.seuil[0],d.seuil[1])+Vector2(d.dehors[0],d.dehors[1])*float(d.recul)
			controle(Vector2(j.position.x,j.position.z).distance_to(attendu)<.185,"sortie côté étals")
			face(face_rue)
			if not await franchir(int(d.id),true): return
			if not await marcher([[0.,-9.526],[0.,-13.513]]): return
		face(atan2(-axe.x,-axe.z))
		await capture("interieur"+str(id))
		if not await franchir(id,false): return
		liberations()
		controle(j.accessible(j.position) and p._indication(p.trouver()).is_empty(),"retour vers "+lien.rue)
		var sortie_b:=Vector2(lien.seuil[0],lien.seuil[1])+Vector2(lien.dehors[0],lien.dehors[1])*float(lien.recul)
		controle(Vector2(j.position.x,j.position.z).distance_to(sortie_b)<.185,"extérieur de "+lien.rue)
	for lien:Dictionary in d.get("traverses",[]):
		var id:=int(lien.id)
		p.interieurs.rejoindre(p,id)
		await attendre(26)
		controle(j.is_on_floor() and j.accessible(j.position),"départ de "+lien.rue)
		await capture("exterieur"+str(id))
		if not await franchir(id,false): return
		liberations()
		var ici:Vector2=Vector2(j.position.x,j.position.z)
		var face_b:Dictionary=p.interieurs.acces[int(lien.autre_cote)]
		var but:=Vector2(face_b.seuil[0],face_b.seuil[1])+Vector2(face_b.dehors[0],face_b.dehors[1])*float(face_b.recul)
		controle(j.accessible(j.position) and ici.distance_to(but)<.184,"autre côté de "+lien.rue)
		controle(p._indication(p.trouver()).is_empty(),"sortie sans retour immédiat")
		await capture("apres"+str(id))

func etudier(cle:String,d:Dictionary) -> void:
	var id:=int(d.id)
	jeu._menu("plan")
	m.choisir_passage(cle)
	await process_frame
	if not controle(m.reperes.has(id),"bouton extérieur"): return
	m.reperes[id].pressed.emit()
	await attendre(24)
	var dehors:=Vector3(d.dehors[0],0.,d.dehors[1])
	var direction:=atan2(dehors.x,dehors.z)
	var rue:=Vector2(j.position.x,j.position.z)
	var seuil:=Vector2(d.seuil[0],d.seuil[1])
	controle(absf(rue.distance_to(seuil)-d.recul)<.18,"recul extérieur")
	controle(j.accessible(j.position),"espace devant le porche")
	controle(not p.actif() and p.banques.is_empty(),"pièce absente dans la rue")
	await capture("rue")
	if images:
		j.basculer()
		j.mobile.global_position+=dehors*8.15+Vector3.UP*.43
		j.mobile.rotation=Vector3(.1,direction,0.)
		await capture("facade")
		j.basculer()
		await attendre()
	face(direction+PI)
	p.demander()
	controle(p.bascule<0,"dos à la porte")
	face(direction)
	if not await franchir(id,true): return
	controle(p.entree==id and p.site==cle and p.niveau==0,"identité de la pièce")
	controle(not jeu.village.visible and not jeu.village.is_processing() and j.collision_mask==p.COUCHE,"isolation du secteur")
	controle(j.is_on_floor() and j.accessible(j.position),"arrivée")
	controle(p._indication(p.trouver()).is_empty(),"entrée sans rebond")
	await capture("arrivee")
	jeu._menu("plan")
	await process_frame
	controle(m.souterrain==cle and m.reperes.has(id) and m.carte.plan.id==id,"carte de l’intérieur")
	await capture("plan")
	m.onglet_carte(1)
	m.onglet_carte(-1)
	controle(m.souterrain==cle and m.reperes.has(id),"changement d’onglet")
	var cles:Array=p.interieurs.cles
	if cles.size()>4:
		var depart_page:=floori(cles.find(cle)/4.)
		PlansInterieurs.page(m,1)
		var attendu:=posmod(depart_page+1,ceili(cles.size()/4.))
		controle(m.souterrain==cles[4*attendu],"page suivante")
		PlansInterieurs.page(m,-1)
		controle(m.souterrain==cles[4*depart_page],"page précédente")
		PlansInterieurs.ouvrir(m,cle)
	jeu._jouer()
	await photos(cle,d)
	if not m.mini or not m.mini.ouverte: m.carte_en_jeu(false,false)
	m.mini.suivre(j.position,j.cap,null)
	controle(m.mini.site==cle and m.mini.galerie.plan.id==id,"mini-carte")
	var etat:bool=p.lanterne.visible
	p.basculer_lanterne()
	controle(p.lanterne.visible!=etat,"lanterne")
	p.basculer_lanterne()
	var depart:Vector3=j.position
	var trajet:Array=Itineraires.get(cle,[]).duplicate()
	if not args.has("--court") and not trajet.is_empty():
		var succes:=await marcher(trajet)
		if succes:
			await capture("fond")
			trajet.pop_back()
			trajet.reverse()
			trajet.append([0.,-float(d.get("accueil",2.29))])
			succes=await marcher(trajet)
		if not succes:
			j.placer(depart+Vector3.UP*.06,PI,0.,true)
			await attendre()
	face(PI)
	if not await franchir(id,false):
		p.liberer()
		return
	liberations()
	face(direction)
	if not await franchir(id,true): return
	jeu._menu("plan")
	if not controle(m.reperes.has(id),"bouton retour"): return
	m.reperes[id].pressed.emit()
	await attendre(21)
	liberations()
