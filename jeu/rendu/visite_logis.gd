extends RefCounted
## Tester par la commande du marcheur. Seuls les voyages entre maisons
## utilisent la carte. Ni les perrons ni les escaliers ne déplacent la capsule.
const Lumiere = preload("res://rendu/lumiere_logis.gd")
const Marche = preload("res://marche.gd")
var controle:Node
var jeu:Node3D
var joueur:CharacterBody3D
var logis:RefCounted
var arbre:SceneTree
var ident:String
var pose:Transform3D
var album:=false
var max_pas:=0.
var perdus:=0

func _ok(etat:bool, nom:String) -> void:
	controle._ok(etat,ident+"_"+nom)

func _regard(dir:Vector3, pitch:=0.) -> void:
	joueur.cap=atan2(-dir.x,-dir.z)
	joueur.tangage=pitch
	joueur.camera.rotation=Vector3(pitch,joueur.cap,0.)

func _pied() -> Vector3:
	return pose.affine_inverse()*joueur.position

func _vers(cible:Vector2) -> bool:
	var destination:=pose*Vector3(cible.x,0,cible.y)
	var mini:=INF
	var bloque:=0
	var y:=joueur.position.y
	for i in 345:
		var dir:Vector3=(destination-joueur.position)*Vector3(1.,0.,1.)
		var d:=dir.length()
		if d<.039: break
		if d+.015<mini:
			mini=d
			bloque=0
		bloque+=1
		if bloque>49: break
		_regard(dir)
		jeu.commande_test=Vector3.FORWARD*minf(1.,d*2.7)
		await arbre.physics_frame
		max_pas=maxf(max_pas,absf(joueur.position.y-y))
		if not joueur.is_on_floor():
			perdus+=1
			if "--appuis-logis" in controle.args:
				print("appui ",ident," ",_pied()," ",joueur.velocity)
		y=joueur.position.y
	jeu.commande_test=Vector3.ZERO
	for i in 6: await arbre.physics_frame
	var p:=_pied()
	if cible.distance_to(Vector2(p.x,p.z))>.122:
		print(ident," arrêt ",p," vers ",cible," normale ",joueur.get_wall_normal())
		return false
	return true

func _vue(nom:String, x:float, z:float, angle:float) -> void:
	if not album: return
	var dir:=pose*Vector3(x,0,z)-joueur.position
	_regard(dir,angle)
	await controle._photo(ident+"_"+nom)

func _trajet(id:int) -> void:
	ident=Marche.PORTES[id][0]
	if not jeu.attente:
		controle._touche(KEY_M)
		jeu.interface.region_plan(Marche.MAISONS)
	jeu.interface.reperes[id].pressed.emit()
	Engine.max_fps=0
	await controle._images(12)
	var d:Dictionary=logis.fiches[ident]
	pose=d.pose
	var a:Dictionary=logis.actifs[ident]
	var b:float=d.murs[1]
	var etage:bool=not d.escalier.is_empty()
	var axe:float=d.escalier[1] if etage else -b+1.95
	var l:float=d.escalier[0]+.723 if etage else 0.
	var depart:=_pied()
	var chocs:int=joueur.nbr_collisions
	var distance:float=joueur.distance
	max_pas=0.
	perdus=0
	_ok(a.physique and a.ouverture==0. and joueur.is_on_floor() and depart.z>b+3.4,"perron")
	_ok(not jeu.village.get_node("Village").find_child("Maison_"+ident,true,false).visible,"coque_unique")
	if logis.rendu:
		_ok(a.surface != logis.monde.enduit and a.surface.get_shader_parameter("air_piece") != null,"lumiere")
	else:
		var lumiere:=Lumiere.new(ident,true)
		lumiere.attendre()
		_ok(lumiere.valide,"lumiere")
	await _vue("rue",0.,b,.104)
	if absf(depart.x)>.12:
		_ok(await _vers(Vector2(0.,b+2.688)),"approche")
	var parcours:Array[Vector2]=[Vector2(0.,b-1.785),Vector2(0.,-.097)]
	if etage:
		parcours.append_array([Vector2(-l,-.097),Vector2(-l,axe),Vector2(l,axe),
			Vector2(l,-.221),Vector2(.016,-.221)])
	else:
		parcours.append_array([Vector2(.825,-.891),Vector2(0.,axe)])
	if ident=="auberge-h": parcours.append_array([Vector2(5.489,-.541),Vector2(5.489,2.074)])
	for i in parcours.size():
		if not await _vers(parcours[i]):
			_ok(false,"aller_"+str(i))
			return
		if i==0:
			_ok(a.ouverture>.99 and absf(_pied().y-.45)<.048,"battants")
			_ok(logis.nom(joueur.position)==d.pieces[0] and jeu.village.semelle(joueur.position)=="bois","bas")
			await _vue("entree",0.,axe,-.058)
			await _vue("gauche",-4.1,.551,-.108)
			await _vue("droite",4.1,.551,-.108)
		if i==3:
			_ok(a.ouverture<.01,"refermee")
			if etage:
				await _vue("escalier",l,axe,.193)
			else:
				await _vue("atelier",-4.29,-.218,-.141)
				await _vue("retour",1.686,b,-.138)
		if i==4:
			_ok(absf(_pied().y-d.etage)<.055 and logis.nom(joueur.position)==d.pieces[1],"palier")
			await _vue("etage",0.,.857,-.117)
		if i==6:
			await _vue("fenetre",0.,b,-.126)
			if id==83:
				controle._touche(KEY_F)
				await controle._images(2)
				var vol:bool=joueur.libre and joueur.mobile.current
				controle._touche(KEY_G)
				await controle._images(9)
				_ok(vol and not joueur.libre and absf(_pied().y-d.etage)<.055,"pose_etage")
				if joueur.libre: controle._touche(KEY_F)
		if i==8: await _vue("chambre",3.52,b-.561,-.236)
	for i in range(parcours.size()-2,-1,-1):
		if not await _vers(parcours[i]):
			_ok(false,"retour_"+str(i))
			return
		if i==4: await _vue("descente",-l,axe,-.383)
		if i==0: await _vue("sortie",0.,b+4.8,-.095)
	var retour:=await _vers(Vector2(0.,depart.z))
	for i in 47: await arbre.physics_frame
	_ok(retour and _pied().z>b+3. and joueur.is_on_floor() and logis.nom(joueur.position)=="","rue")
	_ok(a.ouverture<.01 and jeu.village.semelle(joueur.position)!="bois","fermeture")
	_ok(joueur.nbr_collisions==chocs and max_pas<.112,"trajet")
	_ok(perdus==0,"appuis_continus")
	controle.mesures[ident+"_bilan"]={"metres":joueur.distance-distance,"chocs":joueur.nbr_collisions-chocs,
		"ecart_vertical":max_pas,"hors_sol":perdus}
	print(ident," ",controle.mesures[ident+"_bilan"])

func verifier(c:Node) -> void:
	controle=c
	jeu=c.jeu
	joueur=jeu.joueur
	logis=jeu.village.logis
	arbre=jeu.get_tree()
	album=c.rendu and "--album-logis" in c.args
	ident="horunka"
	jeu._jouer()
	await controle._images(10)
	_ok(logis.actifs.is_empty() and controle._sur_la_place(),"depart_cite")
	controle._touche(KEY_M)
	jeu.interface.region_plan(Marche.MAISONS)
	var ui:Control=jeu.interface
	await controle._images(4)
	var carte:Control=ui.carte
	var libre:=true
	for i in carte.marqueurs:
		var p:Vector2=carte.marqueurs[i]
		for j in carte.marqueurs:
			if j!=i and p.distance_to(carte.marqueurs[j])<36.: libre=false
		if carte._choix(p)!=i or ui.reperes[i].get_rect().end.y>587.: libre=false
	_ok(libre and carte.marqueurs.size()==10 and logis.fiches.size()==10,"plan")
	for id in Marche.PORTES:
		ui._accentuer(id)
		var attendu:String=Marche.PORTES[id][0] if id in [2,3,82,84,85,86] else ""
		_ok(ui.origine_plan.text.contains(Marche.PORTES[id][1]) and
			jeu.village.plateau.reseau.appuis[id][0]==attendu,"origine_"+str(id))
	if album:
		ui._accentuer(82)
		await controle._photo("plan_logis")
	for id in Marche.PORTES:
		await _trajet(id)
	ident="horunka"
	jeu._repere(0)
	await controle._images(5)
	var village:Node=jeu.village.get_node("Village")
	var libere:=true
	for id:String in logis.fiches:
		if id in logis.actifs: continue
		var masque:=village.get_node_or_null("Masque_"+id) as OccluderInstance3D
		if not village.find_child("Maison_"+id,true,false).visible or (masque and not masque.visible): libere=false
	_ok(libere and not logis.actifs.has("maison-est"),"retour_coques")
	jeu._repere(Marche.DEPART)
	for i in 180:
		await controle._images(1)
		if not logis.charge and logis.preparation == null and i>=14: break
	_ok(logis.actifs.is_empty() and not logis.charge and controle._sur_la_place(),"retour_cite")
	var relache:bool=logis.preparation==null
	for d:Dictionary in logis.fiches.values():
		if d.has("lumiere"): relache=false
	_ok(relache,"retour_lumieres")
