extends SceneTree
## Contrôle physique à deux manettes virtuelles. Les profils restent en mémoire.
const Prefs=preload("res://preferences.gd")
const Marche=preload("res://marche.gd")
const Guide=preload("res://plateau/guide.gd")
const Immersion=preload("res://immersion.gd")
const Paysage=preload("res://paysage.gd")
const Controle=preload("res://controle.gd")
const HAUT:=Vector2(0.,1.)
const BAS:=Vector2(0.,-1.)
const DT:=1./60.
var decouvertes:=Guide.GROUPES.find("Découvertes")
var traversees:=Guide.GROUPES.find("Traversées")
var paysages:=Guide.GROUPES.find("Paysages")
var p:=Prefs.new(true)
var monde:=Paysage.new()
var joueur:=Marche.new()
var xr:=Immersion.new()
var gauche:=XRControllerTracker.new()
var droite:=XRControllerTracker.new()
var stereo:=false
var album: String
var total:=0
var echecs:=PackedStringArray()
var validations:=0

func _initialize() -> void: _verifier.call_deferred()

func _ok(valide: bool, nom: String) -> void:
	total+=1
	if not valide:
		echecs.append(nom)
		printerr("Échec    ",nom)

func _main(manette: XRControllerTracker, noeud: XRController3D, nom: StringName) -> void:
	manette.name=nom
	manette.hand=XRPositionalTracker.TRACKER_HAND_LEFT if manette==gauche else XRPositionalTracker.TRACKER_HAND_RIGHT
	XRServer.add_tracker(manette)
	noeud.tracker=nom
	noeud.pose=&"aim"
	manette.set_pose(&"aim",Transform3D(Basis.IDENTITY,Vector3(.32,1.3,-.56)),
		Vector3.ZERO,Vector3.ZERO,XRPose.XR_TRACKING_CONFIDENCE_HIGH)

func _bouton(manette: XRControllerTracker, nom: StringName) -> void:
	manette.set_input(nom,true)
	manette.set_input(nom,false)

func _x() -> void: _bouton(gauche,&"ax_button")
func _a() -> void: _bouton(droite,&"ax_button")
func _b() -> void: _bouton(droite,&"by_button")

func _stick(v: Vector2) -> void:
	droite.set_input(&"primary",Vector2.ZERO)
	xr.physique(DT)
	droite.set_input(&"primary",v)
	xr.physique(DT)
	droite.set_input(&"primary",Vector2.ZERO)

func _pas() -> void:
	xr.physique(DT)
	monde.prairie.passage(joueur.global_position,joueur.velocity)
	xr.afficher(DT)

func _attendre(n: int) -> void:
	for i in n:
		await physics_frame
		_pas()

func _photo(nom: String) -> void:
	if not stereo: return
	var lecture:=Controle.new()
	root.add_child(lecture)
	for i in 4: await process_frame
	await RenderingServer.frame_post_draw
	var texture:=root.get_texture().get_rid()
	RenderingServer.call_on_render_thread(lecture._lire_yeux.bind(texture,album+nom+"_"))
	for i in 120:
		await process_frame
		if lecture.stereo_fini: break
	var yeux:=lecture.stereos
	_ok(lecture.stereo_fini and yeux.get("couches")==2 and yeux.get("sorties")==2,"Deux vues de "+nom)
	if nom!="voile": _ok(yeux.get("differentes",false),"Parallaxe de "+nom)
	lecture.free()

func _ouvrir() -> void:
	_x()
	for i in 4: _stick(HAUT)
	_a()

func _sans_validation(action: String) -> void:
	_ok(validations==0 and not xr.edition and p.donnees.detail==0,
		action+" sans appliquer le rendu en attente")
	validations=0

func _catalogue() -> void:
	var debut:=joueur.position
	_ouvrir()
	_ok(xr.promenades and xr.carnet.visible and xr.pages[0].text.contains("Routes"),"Accès aux promenades au stick")
	await _photo("familles")
	for i in xr.famille: _stick(Vector2.LEFT)
	var cas:=0
	var attendu:=0
	for lot: Array in Guide.CHOIX: attendu+=lot.size()*2
	var juste:=Guide.CHOIX.size()==Guide.GROUPES.size() and decouvertes>=0 and traversees>=0
	for g in Guide.CHOIX.size():
		juste=juste and xr.famille==g and xr.pages[0].text.contains(Guide.GROUPES[g])
		if g==paysages: await _photo("paysages")
		for i in Guide.CHOIX[g].size():
			_a()
			var choix: Array=Guide.CHOIX[g][i]
			var longueur:=xr.apercu.longueur
			for sens in [0,1]:
				juste=juste and xr.apercu.groupe==g and xr.apercu.indice==i and xr.apercu.inverse==bool(sens)
				juste=juste and xr.apercu.depart==choix[sens] and xr.apercu.but==choix[1-sens]
				juste=juste and absf(xr.apercu.longueur-longueur)<.025 and xr.pages[5].text==Guide.mesure(xr.apercu.longueur)
				if g==paysages:
					var conseil:=xr.apercu.a_voir(p.donnees.horizon)
					juste=juste and xr.pages[7].visible and xr.pages[7].text==conseil and not conseil.is_empty()
				cas+=1
				_stick(Vector2.RIGHT)
			_b()
			_stick(BAS)
		_stick(Vector2.RIGHT)
	print("Catalogue ",[Guide.GROUPES.size(),cas])
	_ok(juste and cas==attendu and cas>0 and xr.famille==0 and xr.parcours==0,"Tous les tracés dans les deux sens")
	_b()
	_ok(xr.en_menu and not xr.promenades and not xr.apercu,"Retour au menu avec B")
	_b()
	_ok(not xr.en_menu and not xr.guide and joueur.position==debut and xr.sauts==0,"Consultation sans voyage")

func _selection(g: int, ligne: int, retour: bool) -> void:
	_ouvrir()
	for i in posmod(g-xr.famille,Guide.GROUPES.size()): _stick(Vector2.RIGHT)
	var n:int=Guide.CHOIX[g].size()+int(xr.guide!=null)
	for i in posmod(ligne-xr.parcours,n): _stick(BAS)
	_a()
	if xr.apercu.inverse!=retour: _stick(Vector2.LEFT)

func _depart(g: int, ligne: int, retour: bool, photos:=false) -> void:
	_selection(g,ligne,retour)
	var piste:=xr.apercu
	var ici:=joueur.position
	var hauteur:=xr.casque.position.y
	var sauts:=xr.sauts
	var nom:="%s vers %s"%[piste.depart,piste.but]
	if photos: await _photo("sens")
	if g==paysages and "deux-mares" in Guide.CHOIX[g][ligne]: await _photo("epis")
	if photos: xr.edition.donnees.detail=50
	_a()
	xr.physique(DT)
	_ok(joueur.position==ici and xr.prochaine==piste and not xr.voile_pret,"Attente du voile sur "+nom)
	xr.afficher(DT)
	_ok(joueur.position==ici and xr.voile.visible and xr.voile.material_override.albedo_color.a==1.,"Noir avant "+nom)
	if photos: await _photo("voile")
	xr.physique(DT)
	if photos: _sans_validation("Départ de la promenade")
	var pied:=Vector2(joueur.position.x,joueur.position.z)
	var regard:=xr.casque.global_basis.z
	_ok(xr.guide==piste and not xr.prochaine and not xr.en_menu and xr.sauts==sauts+1
		and pied.distance_to(piste.points[0])<.002 and joueur.accessible(joueur.position),"Départ de "+nom)
	_ok(absf(xr.casque.position.y-hauteur)<.002 and absf(wrapf(atan2(regard.x,regard.z)-piste.direction,-PI,PI))<.003,
		"Hauteur et cap au départ de "+nom)
	await _attendre(20)
	_ok(joueur.is_on_floor() and xr.boussole.visible and xr.indication.text==piste.indication(),"Sol et distance sur "+nom)
	if photos: await _photo("depart")

func _arreter() -> void:
	var ici:=joueur.position
	var sauts:=xr.sauts
	_ouvrir()
	for i in range(xr.parcours,Guide.CHOIX[xr.famille].size()): _stick(BAS)
	xr.edition.donnees.detail=50
	_a()
	_sans_validation("Arrêt de la promenade")
	xr.afficher(DT)
	_ok(not xr.en_menu and not xr.guide and not xr.boussole.visible and joueur.position==ici
		and xr.sauts==sauts,"Arrêt du suivi sur place")
	_x()
	_x()
	xr.afficher(8.)
	_ok(not xr.guide and not xr.boussole.visible and not xr.prochaine,"Aucun retour du guide après l’arrêt")


func _commandes() -> void:
	var piste:=xr.guide
	var ancre:=joueur.position
	var sauts:=xr.sauts
	_a()
	xr.afficher(DT)
	_ok(not xr.boussole.visible and xr.guide==piste,"A masque seulement la boussole")
	_a()
	xr.afficher(DT)
	_ok(xr.boussole.visible and absf(xr.aiguille.rotation.z)<.01,"A rappelle le cap")
	if not stereo:
		# Tourner la tête et lever les yeux sans faire pivoter le corps.
		var base:=xr.casque.basis
		xr.casque.basis=Basis.from_euler(Vector3(.63,.26,.08))
		xr.afficher(DT)
		var au_dessous:=xr.casque.global_position.y-xr.boussole.global_position.y
		_ok(absf(xr.aiguille.rotation.z+.26)<.01 and absf(au_dessous-.51)<.01 and joueur.position==ancre,
			"Le regard donne le cap sans entraîner la boussole vers le haut")
		xr.casque.basis=base
	droite.set_input(&"primary",Vector2.RIGHT)
	_pas()
	droite.set_input(&"primary",Vector2.ZERO)
	await _attendre(8)
	_ok(absf(xr.aiguille.rotation.z-deg_to_rad(p.donnees.angle))<.01 and joueur.position.distance_to(ancre)<.01,
		"Cap relatif après un pivot à droite")
	await _photo("pivot")
	xr.afficher(6.5)
	_ok(not xr.boussole.visible and xr.guide==piste,"Le rappel s’efface tout seul")
	_selection(traversees,0,false)
	_b()
	_b()
	_b()
	xr.afficher(DT)
	_ok(xr.guide==piste and not xr.en_menu and not xr.boussole.visible and xr.sauts==sauts,
		"Annuler la direction opposée ne remplace pas le guide")
	_selection(traversees,0,true)
	await _photo("reprise")
	xr.edition.donnees.detail=50
	_a()
	_sans_validation("Reprise sur place")
	xr.afficher(DT)
	_ok(xr.guide==piste and xr.boussole.visible and joueur.position.distance_to(ancre)<.01 and xr.sauts==sauts,
		"Reprendre le même parcours sur place")
	_ouvrir()
	_stick(HAUT)
	await _photo("arret")
	_b()
	# Un avertissement de portée et une promenade doivent rester lisibles
	# ensemble. Annuler l’édition pour ne jamais charger cette distance.
	var horizon: int=p.donnees.horizon
	xr.edition.donnees.horizon=120
	xr.edition.donnees.detail=150
	xr._texte_menu()
	await _photo("menu")
	_b()
	_ok(xr.guide==piste and p.donnees.horizon==horizon and not xr.boussole.visible,
		"Annuler les réglages conserve la promenade sans réafficher le cap")

func _diriger(vers: Vector2) -> void:
	var pas:=vers-Vector2(joueur.position.x,joueur.position.z)
	var dir:=Vector3(pas.x,0.,pas.y).normalized()
	var avant:=-xr.casque.global_basis.z
	avant.y=.0
	avant=avant.normalized()
	gauche.set_input(&"primary",Vector2(dir.dot(avant.cross(Vector3.UP)),dir.dot(avant)))

func _marche() -> void:
	var piste:=xr.guide
	if not p.donnees.fluidite: _b()
	var chocs:=joueur.nbr_collisions
	var premier_choc:=false
	var maximum:=0.
	var cumul:=0.
	for i in ceili((piste.longueur/p.donnees.vitesse_vr+4.)/DT):
		if not xr.guide: break
		_diriger(piste.position_a(piste.avance+1.12))
		await _attendre(1)
		if not premier_choc and joueur.nbr_collisions!=chocs:
			premier_choc=true
			print("Contact en marche ",[piste.depart,piste.avance,piste.ecart,joueur.position])
		maximum=maxf(maximum,piste.ecart)
		cumul+=maxf(.0,absf(joueur.position.y-monde.altitude(joueur.position,true))-.08)
	gauche.set_input(&"primary",Vector2.ZERO)
	await _attendre(8)
	print("Marche ",[piste.depart,piste.but,piste.avance,piste.longueur,maximum,cumul,joueur.nbr_collisions-chocs])
	_ok(not xr.guide and piste.arrive() and xr.instruction.text.contains(piste.but)
		and not xr.boussole.visible,"Arrivée à pied et arrêt automatique · "+piste.but)
	_ok(joueur.nbr_collisions==chocs and maximum<.55 and cumul<.1,"Tenue du tracé au stick · "+piste.but)
	if p.donnees.fluidite: _b()

func _bond(cible: Vector2) -> bool:
	# Viser une courte portée avec une main à 1,27 m du sol. Choisir la
	# pente du rayon la plus proche de la cible parmi les poses libres.
	var main:=joueur.position+Vector3.UP*1.27
	var vers:=(cible-Vector2(main.x,main.z)).normalized()
	var direction:=Vector3.ZERO
	var meilleur:=1.1
	for i in range(2,18):
		var tir:=Vector3(vers.x,-.05*i,vers.y).normalized()
		if not xr.trajectoire(main,tir): continue
		var distance:=Vector2(xr.destination.x,xr.destination.z).distance_to(cible)
		if distance<meilleur:
			meilleur=distance
			direction=tir
	if direction==Vector3.ZERO: return false
	var pose:=Transform3D(Basis.looking_at(direction),main)
	var viseur:=gauche if p.donnees.main_gauche else droite
	viseur.set_pose(&"aim",xr.origine.global_transform.affine_inverse()*pose,
		Vector3.ZERO,Vector3.ZERO,XRPose.XR_TRACKING_CONFIDENCE_HIGH)
	await process_frame
	await process_frame
	var sauts:=xr.sauts
	viseur.set_input(&"trigger",1.)
	await _attendre(1)
	var cible_valide:=xr.valable and xr.anneau.visible and not xr.boussole.visible
	viseur.set_input(&"trigger",0.)
	await _attendre(10)
	return cible_valide and xr.sauts==sauts+1 and not xr.anneau.visible and joueur.is_on_floor()

func _changer_main() -> void:
	var avant: bool=p.donnees.main_gauche
	var ancre:=joueur.position
	var piste:=xr.guide
	_x()
	for i in 3: _stick(BAS)
	_a()
	_x()
	_ok(p.donnees.main_gauche!=avant and joueur.position==ancre and xr.guide==piste,
		"Changement de main de visée sur place")

func _viser_appui(cible: Vector3, couche: int, attendu: bool, nom: String) -> void:
	# Vérifier le premier impact réel, y compris quand il doit être refusé.
	var main:=cible+Vector3.UP*1.27
	var sonde:=PhysicsRayQueryParameters3D.create(main,cible-Vector3.UP*.1,7)
	var contact:=joueur.get_world_3d().direct_space_state.intersect_ray(sonde)
	var corps:=contact.get("collider") as CollisionObject3D
	var vise:=xr.trajectoire(main,Vector3.DOWN)
	var juste:=corps!=null and corps.collision_layer==couche and xr.destination.distance_to(cible)<.004
	if not juste or vise!=attendu: print("Visée ",[nom,cible,xr.destination,vise,corps])
	_ok(juste and vise==attendu,nom)

func _obstacles(cible: Vector3) -> void:
	# Même plan qu'une marche autorisée. Un volume interposé doit toujours
	# masquer la marche et un obstacle latéral empêcher la pose de la capsule.
	_viser_appui(Vector3(-1281.8383,-2.67436,2535.9021),2,false,"Garde-corps de l’arche de Rēzeru")
	var bloc:=StaticBody3D.new()
	bloc.collision_mask=0
	var boite:=BoxShape3D.new()
	boite.size=Vector3(.32,.08,.54)
	var forme:=CollisionShape3D.new()
	forme.shape=boite
	bloc.add_child(forme)
	monde.plateau.ouvrages.add_child(bloc)
	bloc.collision_layer=4
	bloc.position=cible+Vector3.UP*.21
	await _attendre(2)
	_viser_appui(cible+Vector3.UP*.25,4,false,"Refus d’un faux palier au-dessus de la marche")
	bloc.collision_layer=2
	await _attendre(2)
	_viser_appui(cible+Vector3.UP*.25,2,false,"Refus d’un obstacle plat de type banc")
	bloc.position=cible+Vector3(.34,.86,0.)
	await _attendre(2)
	_viser_appui(cible,4,false,"Refus de la marche sans dégagement pour la capsule")
	bloc.position=cible+Vector3.UP*1.52
	await _attendre(2)
	_viser_appui(cible,4,false,"Refus de la marche sous un plafond trop bas")
	_viser_appui(cible+Vector3.UP*1.56,2,false,"Refus de la face supérieure du toit")
	bloc.free()
	await _attendre(2)
	_viser_appui(cible,4,true,"Marche de nouveau dégagée")

func _marches() -> void:
	# Plats repérés dans ouvrages.json et dalhari.json, avec une main à
	# 1,27 m du sol. Le bond emploie la gâchette et l’anneau du jeu.
	for cas in [
		["Rēzeru",Vector3(-1257.29,-1.9265,2521.795),Vector3(3.06,0.,-2.05)],
		["Belvédère",Vector3(-283.,21.852,-1711.58),Vector3.BACK*3.68],
		["Ruines",Vector3(5126.1792,8.5945,-1810.2216),Vector3(-2.31,0.,2.86)],
		["Sortie",Vector3(4964.1646,22.4495,-2009.2685),Vector3(-3.43,0.,-1.23)]]:
		var nom:String=cas[0]
		var cible:Vector3=cas[1]
		joueur.placer(cible+cas[2],.0,.0)
		xr.centrer()
		await _attendre(18)
		_viser_appui(cible,4,true,"Visée du plat · "+nom)
		if nom=="Rēzeru": await _obstacles(cible)
		var bond:=await _bond(Vector2(cible.x,cible.z))
		var point:=joueur.position
		print("Appui ",[nom,cible,point,bond])
		_ok(bond and point.distance_to(cible)<.6 and absf(point.y-monde.altitude(point,true))<.055,
			"Pose à la gâchette · "+nom)
	for retour in [false,true]:
		await _depart(decouvertes,6,retour)
		await _teleporter()
		if xr.guide: _arreter()

func _teleporter() -> void:
	var piste:=xr.guide
	var precedent:=piste.avance
	var sauts:=xr.sauts
	var regularite:=true
	var traverse:=false
	var bois:=false
	var tabliers:=0
	for i in ceili(piste.longueur/2.):
		if not xr.guide: break
		var cible:=piste.position_a(piste.avance+3.68)
		if not await _bond(cible):
			print("Visée refusée ",[joueur.position,cible,xr.destination,xr.sauts])
			regularite=false
			break
		if piste.avance<=precedent or piste.ecart>1.2: regularite=false
		var sur_bois:=monde.semelle(joueur.position)=="bois"
		if sur_bois and not bois: tabliers+=1
		bois=sur_bois
		traverse=traverse or bois
		precedent=piste.avance
	print("Téléportations ",[piste.depart,piste.but,piste.avance,piste.longueur,xr.sauts-sauts,traverse])
	_ok(regularite and not xr.guide and piste.arrive(),"Arrivée par bonds · "+piste.but)
	_ok(not xr.boussole.visible and not joueur.libre and xr.sauts>sauts,"La gâchette garde le guide à pied · "+piste.but)
	if piste.groupe==decouvertes and piste.indice==2: _ok(traverse,"Pont suspendu de Tolbana franchi sur son tablier")
	if piste.groupe==paysages:
		var premier:String=Guide.CHOIX[piste.groupe][piste.indice][2]
		var attendu:={"deux-mares":2,"chataigniers":1,"pont-hauts":1}
		if premier in attendu:
			_ok(tabliers==attendu[premier],"Nombre de passages sur les lames · "+piste.but)


func _niveaux() -> void:
	# Distinguer le tablier du pont suspendu et le fond de la vallée.
	await _depart(decouvertes,2,true)
	var centre:=Vector3(3074.,0.,-3301.)
	var bas:=monde.altitude(centre,true)
	var haut:=monde.altitude(centre)
	_ok(haut-bas>2.2,"Deux cotes au-dessus du ravin")
	# Consulter la ligne d’arrêt, la quitter avec B puis changer de lieu.
	_ouvrir()
	for i in range(xr.parcours,Guide.CHOIX[xr.famille].size()): _stick(BAS)
	_b()
	_x()
	# Le jardin et les voies ont ici la même verticale.
	_x()
	for i in 2: _stick(HAUT)
	_a()
	for i in posmod(7-xr.region,Marche.REGIONS.size()): _stick(Vector2.RIGHT)
	_stick(BAS)
	_a()
	xr.afficher(DT)
	await _attendre(19)
	var jardin: Array=Marche.POINTS[Marche.REGIONS[7][1][1]]
	_ok(not xr.guide and not xr.boussole.visible and absf(joueur.position.y-jardin[5])<.1,
		"Un repère de la carte remplace le suivi sur le jardin suspendu")
	_ouvrir()
	_ok(xr.parcours<Guide.CHOIX[xr.famille].size(),"Aucun arrêt fantôme après un voyage")
	_b()
	_b()
	# Segment de contrôle distinct des chemins proposés au joueur.
	var debut:=[jardin[1],jardin[2]-5.]
	var fin:=[jardin[1],jardin[2]]
	var piste:=Guide.new()
	piste.preparer({"routes":{"lisiere":[debut,fin]}},decouvertes,0,false)
	xr.guide=piste
	_a()
	xr.afficher(DT)
	_ok(xr.guide==piste and piste.arrive() and xr.boussole.visible and not xr.aiguille.visible
		and xr.indication.text.contains("plus bas"),"Pas d’arrivée à l’étage supérieur")
	print("Jardin ",[joueur.position,xr.indication.text,monde.altitude(Vector3(jardin[1],0.,jardin[2]))])
	_arreter()

func _rive() -> void:
	# Près du port oriental, l’arche de téléportation atteint le fond.
	# Le rejet doit subsister même si le sol physique se trouve à portée.
	var origine:=joueur.position
	var echec:=false
	for i in range(3,76):
		var point:=origine+Vector3.RIGHT*i
		point.y=monde.altitude(point,true)
		var eau:=monde.plateau._interpoler(point,monde.plateau.eaux)
		if eau-point.y<.4: continue
		var autorise:=xr.trajectoire(point+Vector3.UP*3.,Vector3.DOWN)
		if xr.destination.distance_to(point)>.2: continue
		xr.valable=autorise
		echec=not autorise and not xr.transporter() and joueur.position==origine
		print("Eau ",[point,eau,autorise])
		break
	_ok(echec,"Le fond du lac ne permet pas de bond")


func _ecart() -> void:
	await _depart(traversees,3,false)
	var piste:=xr.guide
	var gauche_du_chemin:=(piste.position_a(6.)-piste.points[0]).normalized().orthogonal()
	var complet:=true
	for i in 4:
		var base:=Vector2(joueur.position.x,joueur.position.z)
		if not await _bond(base+gauche_du_chemin*3.68):
			complet=false
			break
	if not xr.boussole.visible: _a()
	xr.afficher(DT)
	print("Bifurcation ",[joueur.position,piste.avance,piste.ecart,xr.indication.text])
	_ok(complet and xr.guide==piste and xr.boussole.visible and xr.indication.text.begins_with("Hors tracé"),
		"Écart latéral de plus de dix mètres")
	await _photo("ecart")
	for i in 4:
		var base:=Vector2(joueur.position.x,joueur.position.z)
		if not await _bond(base-gauche_du_chemin*3.68):
			complet=false
			break
	_ok(complet and xr.guide==piste and piste.ecart<1.6,"Reprise de la route après le détour")
	_arreter()

func _destinations() -> void:
	for i in Marche.POINTS.size():
		xr.menu(true)
		xr._voyager(i)
		xr.afficher(DT)
		xr.physique(DT)
		var libre:=joueur.accessible(joueur.position)
		var depart:=joueur.position
		await _attendre(11)
		var stable:=joueur.is_on_floor() and joueur.accessible(joueur.position)
		if not libre or not stable: print("ESCALE ",[i,depart,libre,joueur.position,stable])
		_ok(libre and stable and not xr.guide,"Sol de "+str(Marche.POINTS[i][0]))


func _anse() -> void:
	var ancre:=joueur.position
	var hauteur:=xr.casque.position.y
	_x()
	# Modifier la rotation puis proposer le premier cran de plein détail.
	# Le voyage garde la commande immédiate et abandonne le seul aperçu.
	for i in 2: _stick(BAS)
	_stick(Vector2.RIGHT)
	for i in 5: _stick(BAS)
	_stick(Vector2.RIGHT)
	_ok(xr.edition.donnees.detail==50 and p.donnees.angle==45,"Commande et aperçu distincts avant le départ")
	for i in 9: _stick(HAUT)
	_a()
	_ok(xr.destinations and xr.texte.text.contains("Ensemble"),"Ouverture des destinations sur l’ensemble")
	_stick(Vector2.LEFT)
	_ok(xr.region==Marche.MAISONS and xr.texte.text.contains("Maisons"),"Accès aux dix perrons depuis l’ensemble")
	_stick(Vector2.LEFT)
	var nom:="Bassin de l’anse"
	var repere: int=Marche.REGIONS[xr.region][1][xr.ligne]
	var choix: Array=Marche.POINTS[repere]
	_ok(xr.texte.text.contains("Haltes") and xr.texte.text.contains("›    "+nom+"    ‹") and choix[0]==nom,
		"Le deuxième cran à gauche choisit le bassin de l’anse")
	await _photo("haltes")
	_a()
	_pas()
	_ok(xr.voile.visible and xr.voile_pret and joueur.position==ancre and xr.voyage==repere,
		"Le voile précède le voyage vers l’anse")
	await _attendre(22)
	_sans_validation("Voyage vers l’anse")
	_ok(p.donnees.angle==45,"Rotation immédiate conservée pendant le voyage")
	var ici:=Vector2(joueur.position.x,joueur.position.z)
	_ok(ici.distance_to(Vector2(choix[1],choix[2]))<.01 and xr.instruction.text==nom and not xr.voile.visible
		and absf(xr.casque.position.y-hauteur)<.002 and joueur.is_on_floor() and joueur.accessible(joueur.position),
		"Arrivée au bassin sur un point accessible")
	print("Bassin ",joueur.position)
	await _photo("anse")
	# Après un nom sur fond contrasté, rendre sa taille au diagnostic.
	p.donnees.infos=true
	xr.etat_stats="Contrôle du profil"
	xr.afficher(4.)
	_ok(xr.instruction.text==xr.etat_stats and xr.instruction.font_size==36 and not xr.fond_lieu.visible,
		"Diagnostic distinct du bandeau de l’escale")
	_x()
	_x()
	xr.afficher(DT)
	var initial:=xr.instruction.visible and xr.instruction.text==xr.etat_stats
	xr.etat_stats="Mesure suivante"
	xr.afficher(1.)
	_ok(initial and xr.instruction.visible and xr.instruction.text==xr.etat_stats,
		"Diagnostic mis à jour après fermeture du menu")
	_x()
	for i in 6: _stick(HAUT)
	_a()
	_x()
	xr.afficher(DT)
	_ok(not p.donnees.infos and not xr.instruction.visible,"Masquage du diagnostic au retour du menu")
	xr.etat_stats=""
	_x()
	for i in 2: _stick(BAS)
	_stick(Vector2.LEFT)
	_b()

func _pause_et_retour() -> void:
	var piste:=xr.guide
	for i in 3:
		_ok(await _bond(piste.position_a(piste.avance+3.68)),"En chemin depuis la Tour")
	var ancre:=joueur.position
	var avance:=piste.avance
	var sauts:=xr.sauts
	_ok(avance>9. and not monde.hameau.bilan().physique,"Traversée en cours hors du village")
	if not p.donnees.fluidite: _b()
	_x()
	gauche.set_input(&"primary",HAUT)
	droite.set_input(&"trigger",1.)
	await _attendre(65)
	gauche.set_input(&"primary",Vector2.ZERO)
	droite.set_input(&"trigger",0.)
	_ok(xr.en_menu and not xr.boussole.visible and not xr.anneau.visible and xr.guide==piste
		and piste.avance==avance and ancre==joueur.position and xr.sauts==sauts,
		"Pause sans déplacement ni visée, stick et gâchette maintenus")
	await _photo("pause")
	_b()
	await _attendre(4)
	_ok(not xr.boussole.visible and xr.guide==piste and xr.sauts==sauts and ancre.distance_to(joueur.position)<.01,
		"Fin de la pause sans réapparition de l’indication")
	if p.donnees.fluidite: _b()
	_a()
	xr.afficher(DT)
	_ok(xr.boussole.visible and xr.indication.text==piste.indication(),"Rappel du cap après la pause")
	_ok(await _bond(piste.position_a(avance+3.68)) and piste.avance>avance+2.,"Poursuite de la traversée")
	print("Pause ",[avance,piste.avance])
	_x()
	for i in 3: _stick(HAUT)
	xr.edition.donnees.detail=50
	_a()
	_pas()
	_ok(xr.voyage==Marche.DEPART and xr.voile.visible and xr.guide==piste,"Raccourci de retour à la Cité sous le voile")
	await _attendre(24)
	_sans_validation("Retour direct à la Cité")
	var place: Array=Marche.POINTS[Marche.DEPART]
	var ici:=Vector2(joueur.position.x,joueur.position.z)
	_ok(ici.distance_to(Vector2(place[1],place[2]))<.01 and xr.instruction.text.contains("Cité du Départ")
		and not xr.guide and not xr.boussole.visible and not xr.voile.visible and joueur.is_on_floor()
		and not monde.hameau.bilan().physique and joueur.accessible(joueur.position),
		"Pied et collisions de retour à la Cité sans reprise du guide")
	await _photo("retour")

func _paysages_en_relief() -> void:
	# La manette retourne le visiteur sur place pour regarder la plaine.
	# La boussole ne doit pas l'entraîner vers l'autre bout du sentier.
	_ok(paysages>=0,"Famille des paysages disponible")
	if paysages<0: return
	for trace: String in ["eperon","deux-mares","greve-est"]:
		var ligne:=-1
		for i in Guide.CHOIX[paysages].size():
			if trace in Guide.CHOIX[paysages][i]: ligne=i
		_ok(ligne>=0,"Vue en relief de "+trace)
		if ligne<0: continue
		await _depart(paysages,ligne,trace=="eperon")
		await _photo(trace)
		if trace=="eperon":
			var ancre:=joueur.position
			var regard:=-xr.casque.global_basis.z
			for i in roundi(180./float(p.donnees.angle)): _stick(Vector2.RIGHT)
			await _attendre(8)
			_ok(joueur.position.distance_to(ancre)<.015 and regard.dot(xr.casque.global_basis.z)>.999
				and xr.guide!=null and not xr.voile.visible,"Demi-tour sur place face à la plaine")
			await _photo("plaine")
		_arreter()


func _verifier() -> void:
	var args:=OS.get_cmdline_user_args()
	var interface: XRInterface
	stereo="--stereo" in args
	if stereo:
		var native:=XRServer.find_interface("Native mobile") as MobileVRInterface
		if not native or DisplayServer.get_name()=="headless":
			quit(2)
			return
		native.eye_height=1.67
		native.iod=6.4
		native.oversample=1.
		if not native.initialize():
			quit(2)
			return
		interface=native
	p.charger("quest" if "--profil=quest" in args else "cv1")
	p.appliquer(root,true,true)
	Engine.physics_ticks_per_second=60
	if not stereo: Engine.max_fps=0
	root.add_child(monde)
	monde.construire()
	monde.regler(p.donnees)
	root.add_child(joueur)
	root.add_child(xr)
	joueur.installer(monde,p.donnees,true)
	xr.creer(joueur,p.donnees,interface,not stereo)
	xr.simulation=true
	xr.casque.current=true
	xr.regler.connect(func(cle,valeur): p.donnees[cle]=valeur)
	xr.rendu_valide.connect(func(_rendu:Dictionary): validations+=1)
	_main(gauche,xr.gauche,&"essai_gauche")
	_main(droite,xr.droite,&"essai_droite")
	await process_frame
	await _attendre(26)
	_ok(xr.gauche.get_has_tracking_data() and xr.droite.get_has_tracking_data() and xr.initialise,"Casque et deux manettes simulés")
	joueur.basculer()
	_ok(not joueur.libre and xr.casque.current,"Aucun vol en casque")
	if stereo:
		album="user://controle/promenades_%s_%d/"%[p.profil,Time.get_ticks_msec()]
		DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(album))
		print("ALBUM ",ProjectSettings.globalize_path(album))
	_x()
	for i in 4: _stick(HAUT)
	_ok(xr.choix==10 and not xr.texte.text.contains("Tracés de contrôle"),"Menu sans parcours imposé")
	_stick(BAS)
	_ok(xr.choix==12 and not xr.promenades,"Recentrer puis Cité du Départ")
	_x()
	xr.banc_itineraires=true
	await _catalogue()
	await _anse()
	if "--menus" not in args: await _deplacements(args)
	await _bilan()

func _deplacements(args: PackedStringArray) -> void:
	await _depart(traversees,0,true,true)
	await _commandes()
	await _pause_et_retour()
	await _ecart()
	if stereo:
		await _paysages_en_relief()
	else:
		await _niveaux()
		await _depart(decouvertes,3,false)
		await _marche()
		await _depart(decouvertes,2,false)
		await _teleporter()
		if "--marches" in args: await _marches()
		if "--traversees" in args:
			await _depart(decouvertes,7,false)
			await _teleporter()
			_rive()
			await _depart(decouvertes,5,true)
			_changer_main()
			await _teleporter()
			_changer_main()
			await _depart(decouvertes,6,true)
			await _marche()
		if "--departs" in args:
			for g in Guide.CHOIX.size():
				for i in Guide.CHOIX[g].size():
					for retour in [false,true]:
						await _depart(g,i,retour)
			_arreter()
			await _destinations()
		# Un parcours complet à la gâchette éprouve aussi les très longues
		# boucles. Conserver les entrées par famille pour rejouer une correction.
		var familles:={"Détours":"--detours","Cité":"--rues","Paysages":"--paysages"}
		for titre: String in Guide.GROUPES:
			if not ("--integrale" in args or (titre in familles and familles[titre] in args)): continue
			var groupe:=Guide.GROUPES.find(titre)
			_ok(groupe>=0,"Famille %s disponible"%titre)
			if groupe<0: continue
			for ligne in Guide.CHOIX[groupe].size():
				for retour in [false,true]:
					await _depart(groupe,ligne,retour)
					await _teleporter()
					if xr.guide: _arreter()
					# Une visée peut franchir un obstacle trop bas pour le rayon.
					if groupe==paysages or "theatre" in Guide.CHOIX[groupe][ligne] or "rue-40" in Guide.CHOIX[groupe][ligne]:
						await _depart(groupe,ligne,retour)
						await _marche()
						if xr.guide: _arreter()

func _bilan() -> void:
	await _attendre(18)
	XRServer.remove_tracker(gauche)
	XRServer.remove_tracker(droite)
	if not stereo:
		xr.free()
		joueur.free()
		monde.free()
		await process_frame
	print("Promenades VR    %d contrôles, %d écarts"%[total,echecs.size()])
	quit(0 if echecs.is_empty() else 1)
