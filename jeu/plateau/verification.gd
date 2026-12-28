extends RefCounted
## Contrôles sur la capsule et les vrais objets du jeu, sans déplacer le pointeur.
## La lecture de points espacés et la marche au pas gardent des bilans distincts.

var controle: Node
var jeu: Node3D
var joueur: CharacterBody3D
var monde: Node3D
var plate: Node3D
var reseau: Dictionary
var arbre: SceneTree
const Guide = preload("res://plateau/guide.gd")

static func demande(args: PackedStringArray) -> bool:
	for arg in args:
		if arg.begins_with("--boussole=") or arg.begins_with("--traversee=") or arg.begins_with("--releve=") or arg.begins_with("--survol=") or arg in ["--premier-raccord","--escales","--departs","--voyage-guide","--corniches","--balcons","--seuils","--boulevards"]:
			return true
	return false

func verifier(hote: Node) -> void:
	controle=hote
	jeu=hote.jeu
	joueur=jeu.joueur
	monde=jeu.village
	plate=monde.plateau
	arbre=jeu.get_tree()
	reseau=plate.reseau
	jeu._jouer()
	Engine.max_fps=0
	await controle._images(22)
	controle._ok(plate.erreurs==0 and reseau.format=="aincrad.voies/1","ouverture_plateau")
	controle.mesures["volume_initial"]=plate.bilan()
	for arg in controle.args:
		if arg=="--escales": await _escales()
		if arg=="--balcons": await _balcons()
		if arg=="--corniches": await _corniches()
		if arg=="--boulevards": await _boulevards()
		if arg=="--seuils":
			await _vestiges()
			await _abris()
			await _portes()
			await _faille()
		if arg=="--departs": await _departs()
		if arg=="--voyage-guide": await _voyage_guide()
		if arg.begins_with("--boussole="): await _boussole(arg.get_slice("=",1).split(","))
		if arg.begins_with("--traversee=") or arg.begins_with("--releve=") or arg.begins_with("--survol=") or arg=="--premier-raccord":
			var liste: PackedStringArray=arg.get_slice("=",1).split(",")
			if arg=="--premier-raccord": liste=PackedStringArray(["raccord"])
			if liste[0]=="tout": liste=PackedStringArray(reseau.public)
			elif liste[0]=="ouvrages": liste=PackedStringArray(reseau.ouvrages)
			elif liste[0]=="jardins": liste=PackedStringArray(reseau.jardins)
			elif liste[0]=="rues": liste=PackedStringArray(reseau.quartiers)
			for nom in liste:
				if not reseau.routes.has(nom):
					controle._ok(false,"trajet_inconnu_"+nom)
					continue
				if arg.begins_with("--releve="):
					await _sondes(nom)
				elif arg.begins_with("--survol="):
					await _survol(nom)
				else:
					await _voyage(nom,arg=="--premier-raccord")
	jeu.commande_test=Vector3.ZERO
	controle.mesures["volume_final"]=plate.bilan()
	controle._ok(plate.erreurs==0 and plate.sols.size()<=25 and plate.entree_sol-plate.sortie_sol==plate.sols.size(),"restitution_sol")
	controle._ok(plate.charges-plate.retraits==plate.actives.size(),"restitution_relief")

func _point(xz: Array) -> Vector3:
	var p:=Vector3(xz[0],xz[2] if xz.size()>2 else 0.,xz[1])
	p.y=monde.altitude(p)
	return p

func _placer(p: Vector3) -> void:
	joueur.position=p+Vector3.UP*.036
	joueur.pos_sure=joueur.position
	joueur.velocity=Vector3.ZERO
	joueur._recaler_vue()
	jeu.commande_test=Vector3.ZERO
	monde.preparer_visite(p)
	await controle._images(6)

func _regard(dir: Vector3) -> void:
	joueur.cap=atan2(-dir.x,-dir.z)
	joueur.tangage=-.067
	joueur.camera.rotation=Vector3(joueur.tangage,joueur.cap,0.)

func _sondes(nom: String) -> void:
	# La capsule est interrogée tous les 50 cm sans prétendre qu'elle a marché.
	var points: Array=reseau.routes[nom]
	var espace:=jeu.get_viewport().world_3d.direct_space_state
	var precedent:=Vector3.INF
	var erreurs: Array=[]
	var nb:=0
	var obstructions:=0
	var hors_sol:=0
	var marge:=.0
	var invalide:=0
	var vide:=0
	var plus_raide:=.0
	var limite:=0.
	var dernier:=0.
	var cumul:=.0
	for i in range(1,points.size()):
		var p:=_point(points[i-1])
		var q:=_point(points[i])
		var direction:=(q-p)*Vector3(1.,0.,1.)
		var distance:=direction.length()
		if distance<.001: continue
		var n:=ceili(distance/.5)
		for j in range(n+1):
			var t:=float(j)/n
			var a:=p.lerp(q,t)
			a.y=monde.altitude(a)
			if a.distance_squared_to(precedent)>324.:
				precedent=a
				joueur.position=a+Vector3.UP*.025
				joueur.pos_sure=joueur.position
				joueur.velocity=Vector3.ZERO
				_regard(direction)
				if nb==0: monde.preparer_visite(a)
				else:
					plate.suivre(a,a,false)
					monde.hameau.suivre(a,a,false)
				await arbre.physics_frame
			# Les marches des ruines ont, elles aussi, leur propre appui sur la
			# couche 4. Ailleurs ignorer les perrons des maisons hors du chemin.
			var gradin:=is_finite(plate.ouvrages.escalier(a)) or is_finite(plate.belvedere(a))
			if not gradin: gradin=is_finite(plate.dalhari.palier(a))
			var couches:=5 if gradin else 1
			var scan:=PhysicsRayQueryParameters3D.create(a+Vector3.UP*2.,a-Vector3.UP*3.,couches)
			var r:=espace.intersect_ray(scan)
			var motif:=""
			var ecart:=0.
			if r.is_empty():
				motif="absence de sol"
				vide+=1
			else:
				ecart=absf(r.position.y-a.y)
				marge=maxf(marge,ecart)
				plus_raide=maxf(plus_raide,rad_to_deg(Vector3.UP.angle_to(r.normal)))
				if ecart>.023 or r.normal.y<.67:
					hors_sol+=1
					motif="hauteur ou pente"
			if not monde.praticable(a):
				invalide+=1
				motif="hors passage"
			elif not joueur.accessible(a+Vector3.UP*.015,false):
				obstructions+=1
				motif="obstacle"
			var avance:=cumul+t*distance
			if motif!="" and (erreurs.is_empty() or avance-dernier>=5.):
				if erreurs.size()<12: erreurs.append([motif,joueur.coordonnees(a),snappedf(avance,.01),snappedf(ecart,.001)])
				dernier=avance
			limite=avance
			nb+=1
		cumul+=distance
	var mesures:={"sondes":nb,"axe_m":limite,"trous":vide,"hors_sol":hors_sol,"inaccessibles":invalide,
		"obstacles":obstructions,"pente_max_deg":plus_raide,"ecart_sol_max_m":marge,"cas":erreurs}
	controle.mesures["sondes_"+nom]=mesures
	controle._ok(nb>=2 and erreurs.is_empty(),"axe_"+nom)
	print("RELEVE ",nom," ",JSON.stringify(mesures))
	jeu.journal.ecrire("sondes_"+nom,mesures,true)

func _engager(g: int, ligne: int, inverse: bool) -> RefCounted:
	var piste:=Guide.new()
	piste.preparer(reseau,g,ligne,inverse)
	jeu.interface.selection_trace=piste
	jeu._action("suivre")
	Engine.max_fps=0
	await controle._images(9)
	return piste

func _departs() -> void:
	# Essayer chaque sens depuis le même bouton que le visiteur. Les points
	# terminaux sont aussi testés en approchant à pied depuis le tracé.
	for g in Guide.CHOIX.size():
		for ligne in Guide.CHOIX[g].size():
			for inverse in [false,true]:
				var nom:="guide_%d_%d_%d"%[g,ligne,int(inverse)]
				var piste:=await _engager(g,ligne,inverse)
				var debut:Vector2=piste.points[0]
				var depart:bool=jeu.interface.hud.guide==piste and not jeu.attente and joueur.is_on_floor()
				depart=depart and debut.distance_to(Vector2(joueur.position.x,joueur.position.z))<.2
				var chocs:int=joueur.nbr_collisions
				jeu.commande_test=Vector3.FORWARD
				for k in range(Engine.physics_ticks_per_second):
					await arbre.physics_frame
					depart=depart and joueur.is_on_floor()
				jeu.commande_test=Vector3.ZERO
				await controle._images(7)
				controle._ok(depart and piste.avance>2. and piste.ecart<2. and joueur.nbr_collisions==chocs,nom+"_depart")
				var approche:Vector2=piste.position_a(piste.longueur-4.)
				var axe:Vector2=piste.points[-1]-approche
				_regard(Vector3(axe.x,0.,axe.y))
				await _placer(_point([approche.x,approche.y]))
				var fin:bool=joueur.is_on_floor() and jeu.interface.hud.guide==piste
				jeu.commande_test=Vector3.FORWARD
				for k in range(Engine.physics_ticks_per_second):
					await arbre.physics_frame
					fin=fin and joueur.is_on_floor()
				jeu.commande_test=Vector3.ZERO
				await controle._images(7)
				controle._ok(fin and jeu.interface.hud.guide==null and joueur.nbr_collisions==chocs,nom+"_arrivee")
				jeu.interface.hud.guide=null

func _boussole(choix: PackedStringArray) -> void:
	# La capsule ne connaît que le cap du guide, lu cinq fois par seconde.
	# Éprouver les deux sens sans l'amener directement aux sommets du tracé.
	var essayes:=0
	for g in Guide.CHOIX.size():
		for i in Guide.CHOIX[g].size():
			var trajet: String=Guide.CHOIX[g][i][2]
			if not ("tout" in choix or str(g) in choix or trajet in choix): continue
			for inverse in [false,true]:
				var piste:=await _engager(g,i,inverse)
				var nom:="boussole_%d_%d_%d"%[g,i,int(inverse)]
				var debut:float=joueur.distance
				var chocs:int=joueur.nbr_collisions
				var pire:=.0
				var lieu:=Vector3.ZERO
				var arret:=0
				var a_pied:=true
				var pas:=maxi(1,Engine.physics_ticks_per_second/5)
				var prochain:=0
				var loin:=.0
				var derniere_avance:=Engine.get_physics_frames()
				var active:bool=jeu.interface.hud.guide==piste
				while jeu.interface.hud.guide==piste and not jeu.termine:
					var tick:=Engine.get_physics_frames()
					if tick>=prochain:
						_regard(Vector3(-sin(piste.direction),0.,-cos(piste.direction)))
						jeu.commande_test=Vector3.FORWARD
						prochain=tick+pas
					await arbre.process_frame
					a_pied=a_pied and joueur.is_on_floor()
					if piste.ecart>pire:
						pire=piste.ecart
						lieu=joueur.position
					if piste.avance>loin+.2:
						loin=piste.avance
						derniere_avance=tick
					arret=tick-derniere_avance
					if arret>3*Engine.physics_ticks_per_second or joueur.distance-debut>1.25*piste.longueur+5.: break
				jeu.commande_test=Vector3.ZERO
				var ok:bool=active and jeu.interface.hud.guide==null and piste.arrive()
				var bilan:={"termine":ok,"pied":a_pied,"distance_m":joueur.distance-debut,"plan_m":piste.longueur,
					"chocs":joueur.nbr_collisions-chocs,"position":joueur.coordonnees(joueur.position),
					"avance_m":piste.avance,"ecart_m":pire,"pire":joueur.coordonnees(lieu)}
				controle.mesures[nom]=bilan
				controle._ok(ok and a_pied and bilan.chocs==0 and pire<3.,"passage_"+nom)
				print("BOUSSOLE ",nom," ",JSON.stringify(bilan))
				jeu.interface.hud.guide=null
				essayes+=1
	controle._ok(essayes>0,"liste_boussole_non_vide")
	var son:Dictionary=jeu.son.bilan()
	controle.mesures["mixage_boussole"]=son
	controle._ok(son.images>0 and jeu.son.semelles.size()==4,"mixage_en_marche")

func _voyage_guide() -> void:
	for inverse in [false,true]:
		var piste:=await _engager(2,0,inverse)
		var pts: Array=[]
		for p in piste.points: pts.append([p.x,p.y])
		var nom:="horunka_tour_"+("retour" if inverse else "aller")
		controle._ok(jeu.interface.hud.guide==piste and joueur.is_on_floor(),"depart_"+nom)
		if not await _suivre(pts,nom): break
		controle._ok(jeu.interface.hud.guide==null and piste.arrive(),"fin_guide_"+nom)
	jeu.interface.hud.guide=null

# Un trajet peut paraître régulier à 30 images/s malgré un enfoncement
# d’une seule étape à 90 Hz. Lire chaque contact après le déplacement.
class AppuiTablier extends Node:
	var joueur: CharacterBody3D
	var monde: Node3D
	var ouvrage: String
	var precedent:=Vector3.INF
	var mesures: Dictionary

	func demarrer(id: String) -> void:
		ouvrage=id
		precedent=joueur.position
		mesures={"pas":0,"pertes":0,"enfoncement_m":0.,"ecart_m":0.,"rayon_m":0.,"variation_m":0.}
		set_physics_process(true)

	func _physics_process(_dt: float) -> void:
		var p:=joueur.position
		var h:float=monde.altitude(p,true)
		var sonde:=PhysicsRayQueryParameters3D.create(p+Vector3.UP*.7,p-Vector3.UP*2.,1)
		var sol:=joueur.get_world_3d().direct_space_state.intersect_ray(sonde)
		if not joueur.is_on_floor() or sol.is_empty() or sol.collider.get_parent().name!=ouvrage:
			mesures.pertes+=1
		else:
			mesures.rayon_m=maxf(mesures.rayon_m,absf(sol.position.y-h))
		var saut:=absf(p.y-precedent.y)
		if saut>mesures.variation_m:
			mesures.variation_m=saut
			mesures.pic=[p.x,p.y,p.z]
		mesures.enfoncement_m=maxf(mesures.enfoncement_m,h-p.y)
		mesures.ecart_m=maxf(mesures.ecart_m,absf(h-p.y))
		mesures.pas+=1
		precedent=p

	func terminer() -> bool:
		set_physics_process(false)
		return mesures.pas>0 and mesures.pertes==0 and mesures.rayon_m<.001 and mesures.ecart_m<=.012 and mesures.variation_m<=.012

func _boulevards() -> void:
	var capteur:=AppuiTablier.new()
	capteur.joueur=joueur
	capteur.monde=monde
	capteur.process_physics_priority=20
	jeu.add_child(capteur)
	capteur.set_physics_process(false)
	var total:=0
	for d:Dictionary in plate.ouvrages.liste:
		if d.genre!="ville" or d.largeur<20.: continue
		var lateral:=Vector2(-d.sens.y,d.sens.x)
		var i:=0
		for ecart:float in [-9.46,-6.61,-4.02,-1.099,0.,1.099,4.02,6.61,9.46]:
			var id:="%s_%d"%[d.nom,i]
			var ligne:=[]
			for j in 28:
				var p:Vector2=d.centre+d.sens*lerpf(-53.,53.,j/27.)+lateral*ecart
				ligne.append([p.x,p.y])
			await _aller_retour(id,ligne,false,capteur,d.nom)
			i+=1
			total+=1
	controle._ok(total==90,"neuf_lignes_sur_dix_ponts")
	capteur.queue_free()

func _voyage(nom: String, vol: bool) -> void:
	await _aller_retour(nom,reseau.routes[nom],vol)

func _aller_retour(nom: String, aller: Array, vol: bool, capteur: AppuiTablier=null, pont:="") -> void:
	var retour: Array=reseau.routes.detour.duplicate() if vol else aller.duplicate()
	retour.reverse()
	var point:=_point(aller[0])
	_regard(_point(aller[1])-point)
	await _placer(point)
	controle._ok(joueur.is_on_floor() and joueur.accessible(joueur.position),"depart_"+nom)
	if capteur: capteur.demarrer(pont)
	var ok:=await _suivre(aller,nom+"_aller")
	if ok:
		if vol: await _vol(nom)
		ok=await _suivre(retour,nom+"_retour")
	if capteur:
		controle._ok(capteur.terminer(),"appui_"+nom)
		controle.mesures["tablier_"+nom]=capteur.mesures
	if ok: controle._ok(joueur.position.distance_to(point)<.64 and joueur.is_on_floor(),"boucle_"+nom)

func _suivre(pts: Array, nom: String, sous_ouvrage:=false) -> bool:
	# La sortie du vol peut rétablir les 30 i/s du mode de contrôle.
	Engine.max_fps=0
	var depart:Vector3=joueur.position
	var chocs: int=joueur.nbr_collisions
	var av:float=joueur.distance
	var images:=0
	var sol:=0
	var absents:=0
	var erreur:=.0
	var lieu_pied:=depart
	var tps:=PackedFloat32Array()
	var charge:=PackedFloat32Array()
	var nb:=1
	var tick:=Engine.get_physics_frames()
	var souhaite:=_point(pts[nb])
	var precedent:=Time.get_ticks_usec()
	var minimum:=INF
	var pic:=.0
	var lieu_pic:=Vector3.ZERO
	var repli:=joueur.position
	var longueur:=.0
	for k in range(1,pts.size()):
		longueur+=Vector2(pts[k-1][0],pts[k-1][1]).distance_to(Vector2(pts[k][0],pts[k][1]))
	var reportage:bool=controle.rendu and "--regards" in controle.args
	var vue:=0
	var reperes:=[.01,.04,.113,.124,.144,.158,.205,.28,.39,.45,.54,.67,.75,.84,.91,.957,.985,.997]
	while nb<pts.size() and not jeu.termine:
		var dir:=(souhaite-joueur.position)*Vector3(1.,0.,1.)
		var dist:=dir.length()
		if dist<(.28 if nb==pts.size()-1 else .356):
			nb+=1
			if nb>=pts.size(): break
			souhaite=_point(pts[nb])
			minimum=INF
			tick=Engine.get_physics_frames()
			continue
		if dist<minimum-.02:
			minimum=dist
			tick=Engine.get_physics_frames()
			repli=joueur.position
		if Engine.get_physics_frames()-tick>Engine.physics_ticks_per_second*2: break
		_regard(dir)
		jeu.commande_test=Vector3.FORWARD
		await arbre.process_frame
		if controle.rendu: await RenderingServer.frame_post_draw
		if reportage and vue<reperes.size() and joueur.distance-av>=longueur*reperes[vue]:
			controle._instantane("%s_%02d"%[nom,vue])
			vue+=1
		var maintenant:=Time.get_ticks_usec()
		var dt:float=(maintenant-precedent)*.001
		if images>4:
			tps.append(dt)
			charge.append(plate.cout_us*.001)
			if dt>pic:
				pic=dt
				lieu_pic=joueur.position
		precedent=maintenant
		images+=1
		if not joueur.is_on_floor(): sol+=1
		var ecart:float=absf(joueur.position.y-monde.altitude(joueur.position,sous_ouvrage))
		if ecart>erreur:
			erreur=ecart
			lieu_pied=joueur.position
		var cle:=Vector2i(((Vector2(joueur.position.x,joueur.position.z)-plate.ORIGINE)/plate.METRES).floor())
		if plate.grille.has(cle) and (not plate.sols.has(cle) or not plate.actives.has(cle)): absents+=1
		if sol>36 or absents>4 or erreur>1.2: break
	jeu.commande_test=Vector3.ZERO
	await controle._images(9)
	tps.sort()
	charge.sort()
	var distance:float=joueur.distance-av
	var fin:Vector3=joueur.position
	var effectif:bool=nb==pts.size() and fin.distance_to(_point(pts[-1]))<.65
	var bilan:={"distance_m":distance,"plan_m":longueur,"depuis":joueur.coordonnees(depart),
		"fin":joueur.coordonnees(fin),"point":nb,"points":pts.size(),"avance":joueur.coordonnees(repli),
		"chocs":joueur.nbr_collisions-chocs,"hors_sol":sol,"secteurs_absents":absents,"erreur_pied_m":erreur,
		"position_pied":joueur.coordonnees(lieu_pied),
		"images":images,"photos":vue,"plafond":Engine.max_fps,"pic_ms":pic,"position_pic":joueur.coordonnees(lieu_pic),"termine":effectif}
	if not tps.is_empty():
		var rang:=ceili(tps.size()*.95)-1
		bilan.merge({"p95_ms":tps[rang],"p50_ms":tps[tps.size()>>1],"p95_plateau_ms":charge[rang]})
	bilan["memoire_video_mio"]=RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_VIDEO_MEM_USED)/1048576.
	controle.mesures["marche_"+nom]=bilan
	controle._ok(effectif and distance>longueur*.965 and sol==0 and absents==0 and bilan.chocs==0,"passage_"+nom)
	print("TRAJET ",nom," ",JSON.stringify(bilan))
	jeu.journal.ecrire("trajet_"+nom,bilan,true)
	return effectif

func _vol(nom: String) -> void:
	var base:=joueur.position
	var ancre:Vector2i=plate.ancre
	var avant:Dictionary=plate.bilan()
	controle._touche(KEY_F)
	var absence:=0
	for i in range(114):
		var a:=float(i)/113.
		var p:=base+Vector3(730.*a,63.*a+1.67,-1330.*a)
		joueur.mobile.global_position=p
		joueur.mobile.look_at(p+Vector3(9,-7,-13))
		await controle._images(1)
		if plate.ancre!=ancre or not plate.sols.has(ancre): absence+=1
	await controle._images(8)
	var loin:Dictionary=plate.bilan()
	controle._ok(absence==0 and joueur.libre and loin.sorties>avant.sorties and loin.entrees>avant.entrees,"ancre_"+nom)
	controle._touche(KEY_F)
	await controle._images(20)
	controle._ok(not joueur.libre and joueur.position.distance_to(base)<.1 and joueur.is_on_floor(),"retour_vol_"+nom)
	controle._touche(KEY_F)
	joueur.mobile.global_position=base+Vector3.UP*33.
	controle._touche(KEY_G)
	await controle._images(8)
	controle._ok(not joueur.libre and joueur.position.distance_to(base)<.1 and joueur.is_on_floor(),"atterrissage_"+nom)
	controle.mesures["vol_"+nom]=[avant,loin,plate.bilan()]


func _survol(nom: String) -> void:
	# La vue change de carreau, le marcheur reste au départ. Au premier
	# retour laisser F restaurer le point initial, puis viser l'autre bout.
	var points:Array=reseau.routes[nom]
	var debut:=_point(points[0])
	var fin:=_point(points[-1])
	_regard(_point(points[1])-debut)
	await _placer(debut)
	var base:=joueur.position
	var ancre:Vector2i=plate.ancre
	var absents:=0
	var pertes:=0
	var echantillons:=0
	var secteur_precedent:=Vector2i(-1,-1)
	var changements:=0
	var distance:=.0
	var cout:=PackedFloat32Array()
	controle._touche(KEY_F)
	var precedent:=debut
	var reste:=.0
	for i in range(1,points.size()):
		var p:=_point(points[i-1])
		var q:=_point(points[i])
		var longueur:float=p.distance_to(q)
		distance+=longueur
		reste+=longueur
		if reste<11. and i<points.size()-1: continue
		reste=.0
		var oeil:=Vector3(q.x,64.+10.*sin(distance*.007),q.z)
		var visee:=q+(q-precedent).normalized()*23.
		joueur.mobile.global_position=oeil
		joueur.mobile.look_at(visee)
		precedent=q
		await controle._images(1)
		var cle:=Vector2i(((Vector2(q.x,q.z)-plate.ORIGINE)/plate.METRES).floor())
		if cle!=secteur_precedent:
			changements+=1
			secteur_precedent=cle
		if plate.grille.has(cle):
			if not plate.actives.has(cle): absents+=1
		elif monde.hameau.etape!=monde.hameau.COMPLET: absents+=1
		if plate.ancre!=ancre or not joueur.libre or joueur.position.distance_to(base)>.1: pertes+=1
		if plate.grille.has(ancre) and not plate.sols.has(ancre): pertes+=1
		if not plate.grille.has(ancre) and monde.hameau.physique!=monde.hameau.SOLIDE: pertes+=1
		echantillons+=1
		cout.append(plate.cout_us*.001)
	controle._ok(echantillons>0 and absents==0 and pertes==0,"survol_"+nom)
	controle._touche(KEY_F)
	for j in 8: await arbre.physics_frame
	var revenu:bool=not joueur.libre and joueur.position.distance_to(base)<.1 and joueur.is_on_floor()
	controle._ok(revenu,"ancrage_"+nom)
	controle._touche(KEY_F)
	joueur.mobile.global_position=fin+Vector3.UP*21.
	controle._touche(KEY_G)
	for j in 8: await arbre.physics_frame
	var ecart:=fin.distance_to(joueur.position)
	var pose:bool=not joueur.libre and ecart<.15 and joueur.is_on_floor() and joueur.accessible(joueur.position,false)
	controle._ok(pose,"pose_distante_"+nom)
	if joueur.libre: controle._touche(KEY_F)
	cout.sort()
	var bilan:={"distance_m":distance,"images":echantillons,"secteurs":changements,"absences":absents,
		"pertes":pertes,"retour":revenu,"atterrissage":pose,"ecart_m":ecart,"cible":joueur.coordonnees(fin),
		"p95_plateau_ms":cout[floori(.95*(cout.size()-1))],"pic_plateau_ms":cout[-1]}
	controle.mesures["survol_"+nom]=bilan
	print("SURVOL ",nom," ",JSON.stringify(bilan))
	jeu.journal.ecrire("survol_"+nom,bilan,true)

func _faille() -> void:
	var d:Dictionary=plate.ouvrages.arche
	var travers:=Vector2(-d.sens.y,d.sens.x)
	var ligne: Array=[]
	for v in range(-10,18,2):
		var q:Vector2=d.centre+float(v)*travers
		ligne.append([q.x,q.y])
	await _placer(_point(ligne[0]))
	if await _suivre(ligne,"sous_arche_aller",true):
		ligne.reverse()
		await _suivre(ligne,"sous_arche_retour",true)
	# Le passage dans la faille est sec. La dépose au fond ne doit pas
	# traverser une culée ni propulser le marcheur sur le tablier.
	var milieu:=Vector3(d.x,-16.,d.z)
	milieu.y=monde.altitude(milieu,true)
	var haut:float=monde.altitude(milieu)
	var rayon:=PhysicsRayQueryParameters3D.create(milieu+Vector3.UP,milieu+Vector3.UP*7.,2)
	var impact:=joueur.get_world_3d().direct_space_state.intersect_ray(rayon)
	var marge:float=impact.position.y-milieu.y if not impact.is_empty() else 0.
	controle.mesures["ouverture_arche_m"]=marge
	controle._ok(marge>4.5 and marge<haut-milieu.y-.61,"intrados_rezeru")
	controle._ok(monde.semelle(milieu)=="terre" and monde.semelle(Vector3(d.x,haut,d.z))=="pierre","terre_sous_arche")
	controle._touche(KEY_F)
	joueur.mobile.global_position=milieu+Vector3.UP*2.35
	controle._touche(KEY_G)
	for j in 7: await arbre.physics_frame
	var ok:bool=not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(milieu)<.035
	controle._ok(ok,"pose_sous_arche")
	if joueur.libre: controle._touche(KEY_F)
	var refuses:=0
	for signe in [-1.,1.]:
		var cote:Vector2=d.centre+signe*5.42*d.sens
		var p:=Vector3(cote.x,-16.,cote.y)
		p.y=monde.altitude(p,true)+.037
		if not joueur.accessible(p): refuses+=1
	controle._ok(refuses==2,"piles_inaccessibles")

func _portes() -> void:
	# Franchir les trois portes le long de la normale au rempart. La
	# route d'est part à angle droit sous une seconde voûte, dans la pile.
	var passages:={
		"porte_ouest":[727.888,2058.855,-47.6,35.],
		"porte_nord":[2834.,1129.949,0.,47.],
		"porte_est":[4644.284,1778.124,39.4,38.],
	}
	for nom:String in passages:
		var d:Array=passages[nom]
		var axe:=Vector2.DOWN.rotated(deg_to_rad(d[2]))
		var pts: Array=[]
		for i in range(-10,11):
			var q:Vector2=Vector2(d[0],d[1])+axe*(float(i)*.1*float(d[3]))
			pts.append([q.x,q.y])
		await _placer(_point(pts[0]))
		if await _suivre(pts,nom+"_entree"):
			pts.reverse()
			await _suivre(pts,nom+"_sortie")
	var rue:Array=reseau.routes.est.slice(0,14)
	await _placer(_point(rue[0]))
	var pave:=true
	for i in range(3,9):
		pave=pave and monde.semelle(_point(rue[i]))=="pierre"
	controle._ok(pave,"paves_galerie_est")
	if await _suivre(rue,"galerie_est_aller"):
		rue.reverse()
		await _suivre(rue,"galerie_est_retour")

func _abris() -> void:
	for id in ["Grotte","Belvedere"]:
		var haut:bool=id=="Belvedere"
		var centre:=Vector2(-283.,-1701.) if haut else Vector2(-441.,-1360.)
		var v:=Vector2.UP if haut else Vector2.DOWN
		var espace:=joueur.get_world_3d().direct_space_state
		for i in 3:
			var trajet:=[]
			for z:float in [16.95,12.,7.,3.,.5,-2.86]:
				var q:=centre+v*z+Vector2.RIGHT*((i-1)*1.084)
				trajet.append([q.x,q.y])
			await _placer(_point(trajet[0]))
			var cle:="%s_%d"%[id,i]
			if await _suivre(trajet,cle+"_entree"):
				trajet.reverse()
				await _suivre(trajet,cle+"_sortie")
		var arret:=0
		for i in range(-4,5):
			var q:=centre-v*1.012+Vector2.RIGHT*(.551*i)
			var m:=_point([q.x,q.y])+Vector3.UP*1.55
			var mur:=PhysicsRayQueryParameters3D.create(m,m-Vector3(0.,0.,v.y*8.46),2)
			if not espace.intersect_ray(mur).is_empty(): arret+=1
		controle._ok(arret==9,"fond_ferme_"+id)
		for z:float in [3.51,-1.785]:
			var q:=centre+v*z
			var p:=_point([q.x,q.y])
			controle._touche(KEY_F)
			joueur.mobile.global_position=p+Vector3.UP*2.143
			controle._touche(KEY_G)
			for j in 7: await arbre.physics_frame
			var ok:bool=not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(p)<.015
			controle._ok(ok and monde.semelle(joueur.position)!="herbe","retour_au_sol_%s_%.2f"%[id,z])
			if joueur.libre: controle._touche(KEY_F)

func _vestiges() -> void:
	var entrees:Dictionary=plate.dalhari.assises
	controle._ok(entrees.size()==2,"deux_seuils_de_dalhari")
	for id:String in entrees:
		var d:Dictionary=entrees[id]
		var pivot:=Vector2(d.pivot[0],d.pivot[1])
		var u:=Vector2(d.axe[0],d.axe[1])
		var v:=Vector2(-u.y,u.x)
		var approche:float=d.rangs[0][1]+3.12
		var point:=pivot+v*approche
		await _placer(_point([point.x,point.y]))
		var espace:=joueur.get_world_3d().direct_space_state
		var touches:=0
		var marge:=.0
		for i in d.rangs.size():
			var rang:Array=d.rangs[i]
			for ecart:float in [-2.17,0.,2.17]:
				var q:=pivot+v*((float(rang[0])+float(rang[1]))*.5)+u*ecart
				var m:=Vector3(q.x,rang[2],q.y)
				var rayon:=PhysicsRayQueryParameters3D.create(m+Vector3.UP*.43,m-Vector3.UP*.4,4)
				var choc:=espace.intersect_ray(rayon)
				if choc.is_empty() or monde.semelle(m)!="pierre": continue
				marge=maxf(marge,maxf(absf(choc.position.y-m.y),absf(monde.altitude(m)-m.y)))
				touches+=1
		controle.mesures["rangs_"+id]={"touches":touches,"erreur_mm":marge*1000.}
		controle._ok(touches==3*d.rangs.size() and marge<.003,"rangs_de_pierre_"+id)
		for j in 3:
			var trajet:=[]
			for z:float in [approche,1.3,-1.14,-3.04]:
				var q:=pivot+v*z+u*(1.096*(j-1))
				trajet.append([q.x,q.y])
			await _placer(_point(trajet[0]))
			var cle:="%s_%d"%[id,j]
			if await _suivre(trajet,cle+"_descente"):
				trajet.reverse()
				await _suivre(trajet,cle+"_montee")
		for i in [0,int(d.avant),int(d.avant)+2,d.rangs.size()-3]:
			var rang:Array=d.rangs[i]
			var q:=pivot+v*((float(rang[0])+float(rang[1]))*.5)
			var m:=Vector3(q.x,rang[2],q.y)
			controle._touche(KEY_F)
			joueur.mobile.global_position=m+Vector3.UP*18.
			controle._touche(KEY_G)
			for j in 7: await arbre.physics_frame
			var ok:bool=not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(m)<.015
			controle._ok(ok and monde.semelle(joueur.position)=="pierre","pose_%s_%d"%[id,i])
			if joueur.libre: controle._touche(KEY_F)
		var arret:=0
		for n in range(-4,5):
			var q:=pivot+u*(.654*n)-v*2.52
			var m:=Vector3(q.x,d.rangs[-1][2]+1.29,q.y)
			var mur:=PhysicsRayQueryParameters3D.create(m,m-Vector3(v.x,0.,v.y)*5.,2)
			if not espace.intersect_ray(mur).is_empty(): arret+=1
		controle._ok(arret==9,"fond_ferme_"+id)

func _corniches() -> void:
	var observations:={}
	var centre:=Vector3(plate.CENTRE.x,0.,plate.CENTRE.y)
	var vers:=Vector3(-4145.,0.,2775.).normalized()
	var travers:=Vector3(-vers.z,0.,vers.x)
	var plateau:=plate.get_node("Dalle")
	var cailloux:=plate.get_node("Rocailles")
	joueur.repartir(15)
	for j in 8: await arbre.physics_frame
	var sol_pierre:=joueur.get_world_3d().direct_space_state
	var blocs:=0
	# Dos de la première arête, lamelle rousse à gauche du portail et
	# ardoise du revers. Les fragments au ras du sol n'ont pas d'appui.
	for q:Vector2 in [Vector2(-1154.5,2467.185),Vector2(-1179.021,2486.313),Vector2(-1206.781,2447.845)]:
		var haut:=Vector3(q.x,10.,q.y)
		var rayon:=PhysicsRayQueryParameters3D.create(haut,haut-Vector3.UP*9.,2)
		var impact:=sol_pierre.intersect_ray(rayon)
		if impact.is_empty() or impact.collider.get_parent()!=cailloux.corps.get("Rezeru"): continue
		if impact.position.y>monde.altitude(haut,true)+.85: blocs+=1
	controle._ok(blocs==3 and joueur.is_on_floor(),"toucher_rocailles")
	observations["rocailles"]=blocs
	var portes:Array=monde._json("rocailles").portes
	var matieres:=0
	controle._ok(portes.size()==8,"huit_perrons")
	for i in portes.size():
		var passage:Array=portes[i].duplicate()
		var sec:=true
		for jalon in passage:
			if monde.semelle(_point(jalon))=="herbe": sec=false
		if sec and monde.semelle(_point(passage[-1]))=="pierre": matieres+=1
		await _placer(_point(passage[0]))
		if await _suivre(passage,"perron_%d_aller"%i):
			passage.reverse()
			await _suivre(passage,"perron_%d_retour"%i)
	controle._ok(matieres==portes.size(),"semelle_huit_perrons")
	var essais:=["promenade","parvis","saut","biais"]
	for essai in essais:
		var ferme:bool=essai=="promenade"
		var depart:=Vector3.BACK if ferme else vers
		var rayon:=4991. if ferme else (4999.01 if essai in ["saut","biais"] else 4995.)
		var p:=centre+depart*rayon
		var direction:Vector3=depart if essai!="biais" else (depart+travers).normalized()
		joueur.placer(p,atan2(-direction.x,-direction.z),-.36)
		for j in 6: await arbre.physics_frame
		var pied:=joueur.position
		var chocs:int=joueur.nbr_collisions
		var sommet:=pied.y
		var distance:=INF
		if essai=="saut": controle._touche(KEY_SPACE)
		jeu.commande_test=Vector3.FORWARD
		for j in Engine.physics_ticks_per_second*2:
			await arbre.physics_frame
			distance=minf(distance,plate.distance_bord(joueur.position))
			sommet=maxf(sommet,joueur.position.y)
		jeu.commande_test=Vector3.ZERO
		var ecart:=joueur.position-pied
		var hauteur:float=joueur.position.y-monde.altitude(joueur.position,true)
		var atteint:bool=joueur.arrivee
		var sol:=joueur.is_on_floor()
		var chocs_ici: int=joueur.nbr_collisions-chocs
		var etat:={"marge_m":distance,"en_sol":sol,"avance_m":ecart.dot(depart),"lateral_m":ecart.dot(travers),
			"hauteur_m":hauteur,"envol_m":sommet-pied.y,"limite":atteint,"obstacles":chocs_ici}
		observations[essai]=etat
		var sur_sol:=sol and absf(hauteur)<.05
		controle._ok(sur_sol and distance>=.439,"appui_rebord_"+essai)
		if ferme:
			controle._ok(distance>4. and distance<4.7 and chocs_ici>0 and not atteint,"rambarde_sud")
		else:
			controle._ok(distance<.49 and chocs_ici==0 and atteint,"limite_"+essai)
		if essai=="saut": controle._ok(sommet-pied.y>.45,"saut_au_bord")
		if essai=="biais": controle._ok(ecart.dot(travers)>3.,"longer_la_corniche")
		# La marche arrière doit être possible dès que la direction change.
		jeu.commande_test=Vector3.BACK
		for j in Engine.physics_ticks_per_second: await arbre.physics_frame
		jeu.commande_test=Vector3.ZERO
		controle._ok(plate.distance_bord(joueur.position)>distance+1.6 and not joueur.arrivee,"retour_rebord_"+essai)
	# Berge sud du bassin des Sources. Le fond passe ici sous 31 cm d'eau.
	for essai in ["rive_saut","rive_biais"]:
		var biais:bool=essai=="rive_biais"
		joueur.placer(Vector3(-847.97,0.,1717.8),.76 if biais else 0.,-.29)
		for j in 6: await arbre.physics_frame
		var point:=joueur.position
		var sommet:=point.y
		var prof:=.0
		var touche:=false
		if not biais: controle._touche(KEY_SPACE)
		jeu.commande_test=Vector3.FORWARD
		for j in Engine.physics_ticks_per_second*2:
			await arbre.physics_frame
			touche=touche or joueur.arrivee
			prof=maxf(prof,plate._profondeur(joueur.position))
			sommet=maxf(sommet,joueur.position.y)
		jeu.commande_test=Vector3.ZERO
		var trajet:=joueur.position-point
		var hauteur:float=joueur.position.y-monde.altitude(joueur.position,true)
		var horizontal:=absf(trajet.x)
		observations[essai]={"profondeur":prof,"en_sol":joueur.is_on_floor(),"hauteur_m":hauteur,
			"avance_m":-trajet.z,"lateral_m":horizontal,"envol_m":sommet-point.y,"limite":touche}
		controle._ok(touche and prof<=.311 and prof>.281 and joueur.is_on_floor() and absf(hauteur)<.05,"appui_"+essai)
		controle._ok(horizontal>2.8 if biais else sommet-point.y>.45,"deplacement_"+essai)
	joueur.placer(centre+vers*4995.,0.,-.36)
	for j in 6: await arbre.physics_frame
	var ancre:=joueur.position
	controle._touche(KEY_F)
	var cibles:={"vide":centre+vers*5237.+Vector3.UP*26.,"dessous":centre+vers*5172.-Vector3.UP*77.,
		"sous_parvis":centre+vers*4995.-Vector3.UP*77.,"sous_place":Vector3(0.,-620.,0.),
		"sous_appui":ancre-Vector3.UP*.13,"bassin":Vector3(-848.,38.,1694.61),"loin":Vector3(2834.,18.,9887.)}
	for nom:String in cibles:
		joueur.mobile.global_position=cibles[nom]
		await controle._images(6)
		controle._touche(KEY_G)
		for j in 8: await arbre.physics_frame
		controle._ok(joueur.libre and joueur.position.distance_to(ancre)<.05 and joueur.is_on_floor(),"refus_"+nom)
		if not joueur.libre: controle._touche(KEY_F)
	# Une demande de pose peut être annulée dans la même image. Elle ne
	# doit plus se déclencher à l'entrée dans le vol suivant.
	joueur.mobile.global_position=ancre+Vector3.UP*9.
	controle._touche(KEY_G)
	controle._touche(KEY_F)
	controle._ok(not joueur.libre and not joueur.attente_pose,"pose_annulee")
	controle._touche(KEY_F)
	for j in 4: await arbre.physics_frame
	controle._ok(joueur.libre and not joueur.attente_pose,"nouveau_vol")
	if joueur.libre: controle._touche(KEY_F)
	for j in 10: await arbre.physics_frame
	controle._ok(not joueur.libre and joueur.position.distance_to(ancre)<.05 and joueur.is_on_floor(),"ancre_corniche")
	var bras:Dictionary=plateau.bilan()
	joueur.repartir(0)
	for j in 10: await arbre.physics_frame
	var fin:Dictionary=plateau.bilan()
	controle._ok(bras.pans>0 and (plate.horizon>960. or bras.pans<=12) and fin.pans==0 and fin.entrees==fin.sorties,"restitution_couronne")
	var liberes:Dictionary=cailloux.bilan()
	controle._ok(liberes.appuis==0 and liberes.apports==liberes.restitutions and liberes.erreurs==0,"restitution_rocailles")
	observations["au_rebord"]=bras
	observations["au_village"]=fin
	controle.mesures.corniches=observations
	print("CORNICHES ",JSON.stringify(observations))

func _cour() -> void:
	var essais:={
		"passages":[[3962.,3332.],[3962.,3347.],[3962.,3376.],[3962.,3406.],
				[3959.,3418.],[3955.15,3434.],[3952.,3447.],[3952.,3452.]],
		"derriere":[[3940.,3395.],[3950.,3395.],[3958.,3405.],[3956.45,3417.]],
		"puits":[]}
	for i in range(25):
		var cap:=i*TAU/24.
		essais.puits.append([3951.+5.45*cos(cap),3417.+5.45*sin(cap)])
	for nom:String in essais:
		var chemin:Array=essais[nom]
		await _placer(_point(chemin[0]))
		if await _suivre(chemin,"est5_"+nom+"_aller"):
			chemin.reverse()
			await _suivre(chemin,"est5_"+nom+"_retour")
	var centre:=_point([3951.,3417.])
	var terrain:=_point([3962.,3406.])
	var pierre:=_point([3962.,3347.])
	controle._ok(monde.semelle(terrain)=="terre" and monde.semelle(pierre)=="pierre","sol_est5")
	var pied:=joueur.position
	var refus:=0
	# Viser le centre des volumes en revenant du vol, y compris dans
	# une caisse assez haute pour contenir entièrement la capsule.
	for q in [centre,_point([3943.,3373.]),_point([3946.,3376.]),_point([3949.,3373.]),
			_point([3957.82,3347.]),_point([3966.18,3356.]),_point([3970.18,3397.])]:
		controle._touche(KEY_F)
		joueur.mobile.global_position=q+Vector3.UP*18.
		controle._touche(KEY_G)
		for j in 6: await arbre.physics_frame
		if joueur.libre and joueur.position.distance_to(pied)<.12: refus+=1
		if joueur.libre: controle._touche(KEY_F)
	controle._ok(refus==7,"interieurs_est5")
	controle.mesures.cour={"refus":refus,"puits":joueur.coordonnees(centre)}

func _promenade_sud() -> void:
	# La rangée de six arbres, les deux couloirs entre le banc et les
	# jardinières, puis le tour de la grande margelle du quartier central.
	var boucles:={
		"promenade_sud":[[2580.9,4489.],[2580.9,4501.],[2584.,4506.18],
			[2584.,4508.18],[2580.98,4508.18],[2580.98,4512.43],[2587.12,4512.43],
			[2587.12,4508.15],[2584.,4508.18],[2584.,4506.18]],
		"grande_margelle":[]}
	for i in range(33):
		var cap:=i*TAU/32.
		boucles.grande_margelle.append([3179.+6.535*cos(cap),2803.+6.535*sin(cap)])
	for nom:String in boucles:
		var chemin:Array=boucles[nom]
		await _placer(_point(chemin[0]))
		if await _suivre(chemin,nom+"_aller"):
			chemin.reverse()
			await _suivre(chemin,nom+"_retour")
		if nom=="promenade_sud":
			var tests:=0
			for i in 6:
				var p:=_point([2544.+21.*i,4500.36])
				if monde.semelle(p)=="terre" and monde.semelle(p+Vector3.BACK*2.)=="pierre": tests+=1
			controle._ok(tests==6,"six_fosses")
			var libre:bool=joueur.accessible(_point([2584.,4508.18]))
			var ferme:bool=not joueur.accessible(_point([2584.,4510.]))
			ferme=ferme and not joueur.accessible(_point([2578.49,4510.17]))
			ferme=ferme and not joueur.accessible(_point([2590.12,4510.04]))
			controle._ok(libre and ferme,"banc_et_bacs")
		else:
			var assise:bool=monde.semelle(_point([3179.,2809.6]))=="pierre"
			controle._ok(assise and not joueur.accessible(_point([3179.,2803.])),"bord_de_margelle")

func _jardins() -> void:
	var jardins:=0
	var nappes:=0
	var retraits:=0
	controle._ok(jeu.son.jardins.size()==5 and plate.parcs.vasques.size()==5,"fontaines_publiques")
	for d:Dictionary in plate.parcs.vasques:
		var centre:Vector3=d.position
		var rayon:float=d.bassin+3.45
		var p:=centre+Vector3(cos(d.cap),0.,sin(d.cap))*rayon
		p.y=monde.altitude(p)
		await _placer(p)
		if joueur.is_on_floor() and joueur.accessible(joueur.position) and monde.semelle(p)=="pierre": jardins+=1
		var bassin:Node3D=plate.parcs.eaux.get(d.id)
		if bassin and bassin.get_child_count()==2 and bassin.visible: nappes+=1
		# La dépose au milieu du bassin doit être refusée et garder le
		# marcheur sur son dernier point d'appui, même en quittant le vol.
		controle._touche(KEY_F)
		joueur.mobile.global_position=centre+Vector3.UP*19.
		controle._touche(KEY_G)
		for j in 6: await arbre.physics_frame
		if joueur.libre and joueur.position.distance_to(p)<.12: retraits+=1
		if joueur.libre: controle._touche(KEY_F)
	controle._ok(jardins==5,"margelles")
	controle._ok(nappes==5,"vasques_et_jets")
	controle._ok(retraits==5,"refus_des_vasques")
	await _cour()
	await _promenade_sud()
	joueur.repartir(0)
	for i in 12: await arbre.physics_frame
	var b:Dictionary=plate.parcs.bilan()
	controle._ok(b.vasques==0 and b.appuis==0 and b.apports==b.restitutions and b.erreurs==0,"liberation_parcs")
	controle.mesures.fontaines={"passages":jardins,"jets":nappes,"refus":retraits,"retour":b}

func _ressaut(nom: String) -> void:
	var tables:Node3D=plate.tables
	var d:Dictionary={}
	for lieu:Dictionary in tables.liste:
		if lieu.id==nom: d=lieu
	var chute=tables.effets.get(nom)
	var present:bool=not d.is_empty() and tables.corps.has(nom) and chute!=null
	controle._ok(present,"chargement_ressaut_"+nom)
	if not present: return
	var cours:Dictionary=tables.cours[nom]
	var cible:=Vector3(cours.contact[0],cours.bas,cours.contact[1])
	var contact:Vector3=chute.to_global(Vector3(.0,-chute.hauteur,chute.avance))
	var eau:Vector3=plate.eau.get_shader_parameter("saut_"+nom.to_lower())
	var seuil:Vector4=plate.eau.get_shader_parameter("seuil_"+nom.to_lower())
	var lit:float=tables.strates.get_shader_parameter("pied_"+nom.to_lower())
	var erreur:=contact.distance_to(cible)
	var type:=1 if nom=="Lac" else 2
	var conforme:bool=chute.site==type and chute.gerbes.size()==2
	conforme=conforme and Vector3(seuil.x,seuil.y,seuil.z).distance_to(chute.origine)<.001 and absf(seuil.w-chute.largeur)<.001
	for m:ShaderMaterial in chute.matieres:
		if m.get_shader_parameter("site")!=type: conforme=false
	controle._ok(conforme and erreur<.004 and eau.distance_to(cible)<.004 and absf(lit-cible.y)<.001,"contact_ressaut_"+nom)
	var espace:=joueur.get_world_3d().direct_space_state
	var affleurements:=0
	var relief:=[]
	# Deux bancs de chaque côté, au départ du rideau et près du bassin.
	for i in [3,8,23,28]:
		var a:Array=d.pieces[i]
		var haut:Vector3=d.position+Vector3(a[1],a[3]+a[5]+9.,a[2])
		var rayon:=PhysicsRayQueryParameters3D.create(haut,Vector3(haut.x,cible.y-.49,haut.z),2)
		var impact:=espace.intersect_ray(rayon)
		if impact.is_empty() or impact.collider.get_parent()!=tables.corps[nom]: continue
		var marche:float=impact.position.y-maxf(cible.y,monde.altitude(haut,true))
		relief.append(marche)
		if marche>.224: affleurements+=1
	controle.mesures["ressaut_"+nom]={"rive_m":relief,"ecart_m":erreur}
	controle._ok(affleurements==4,"appuis_ressaut_"+nom)

func _escales() -> void:
	_ambiances()
	await _jardins()
	await _pose_en_descente()
	await _belvedere()
	var album:bool=controle.rendu and "--album-plateau" in controle.args
	var interface_visible:bool=jeu.interface.visible
	if album: jeu.interface.hide()
	var departs:={}
	for id in joueur.POINTS.size():
		joueur.repartir(id)
		for j in 8: await arbre.physics_frame
		var point:=joueur.position
		var dest:Array=joueur.POINTS[id]
		var attendu:=Vector3(dest[1],0.,dest[2])
		var haut:float=float(dest[5]) if dest.size()>5 else monde.altitude(attendu)
		var valide:bool=joueur.is_on_floor() and joueur.accessible(point,false)
		valide=valide and Vector2(point.x,point.z).distance_to(Vector2(dest[1],dest[2]))<.16 and absf(point.y-haut)<.235
		controle._ok(valide,"escale_"+str(id))
		if id==55 or id==56: _ressaut("Lac" if id==55 else "Ravin")
		departs[dest[0]]=[joueur.coordonnees(point),snappedf(haut,.001),valide]
		if not valide: print("ESCALE ",dest[0]," ",departs[dest[0]])
		if album:
			await controle._images(25)
			await controle._photo("depart_%02d"%id)
	if album: jeu.interface.visible=interface_visible
	controle.mesures.escales=departs
	for test in [[52,Vector3.RIGHT,13.],[53,Vector3.RIGHT,8.],[54,Vector3.FORWARD,28.]]:
		var id:int=test[0]
		joueur.repartir(id)
		for i in 7: await arbre.physics_frame
		# Tester les allées centrales même lorsque la première vue est décalée.
		controle._ok(plate.tables.bilan().touffes>0,"pelouse_perchee_"+str(id))
		if id==52: await _placer(Vector3(-848.,61.72,1617.))
		if id==54: await _placer(Vector3(-1078.,64.15,1883.))
		if id==53: await _placer(Vector3(-366.,55.36,1487.))
		var pied:=joueur.position
		var p:=pied
		var fin:Vector3=p+test[1]*float(test[2])
		var chemin:Array=[]
		for j in range(10):
			var q:Vector3=p.lerp(fin,j/9.)
			chemin.append([q.x,q.z,p.y])
		var nom:="terrasse_"+str(id)
		if await _suivre(chemin,nom+"_aller"):
			chemin.reverse()
			await _suivre(chemin,nom+"_retour")
		controle._touche(KEY_F)
		joueur.mobile.global_position=Vector3(5353.,33.,915.)
		await controle._images(7)
		controle._ok(joueur.libre and not plate.tables.corps.is_empty() and joueur.is_on_floor(),"pied_perche_"+str(id))
		controle._ok(plate.tables.bilan().touffes==0,"retrait_pelouse_"+str(id))
		joueur.mobile.global_position=pied+Vector3.UP*18.
		controle._touche(KEY_G)
		for i in 6: await arbre.physics_frame
		controle._ok(not joueur.libre and joueur.position.distance_to(pied)<.15 and joueur.is_on_floor(),"repos_haut_"+str(id))
		if joueur.libre: controle._touche(KEY_F)
		controle._touche(KEY_F)
		joueur.mobile.global_position=Vector3(pied.x,16.,pied.z)
		controle._touche(KEY_G)
		for i in 6: await arbre.physics_frame
		controle._ok(not joueur.libre and joueur.position.y<16. and joueur.is_on_floor(),"repos_bas_"+str(id))
		if joueur.libre: controle._touche(KEY_F)
	joueur.repartir(0)
	for i in 18: await arbre.physics_frame
	var b:Dictionary=plate.tables.bilan()
	controle._ok(b.appuis==0 and b.apports==b.restitutions and b.erreurs==0,"liberation_terrasses")
	controle._ok(b.chutes==0 and b.entrees==b.sorties and b.banques==0 and b.touffes==0,"retour_sans_terrasse")
	controle.mesures.jardins=b

func _portail(d:Dictionary) -> void:
	var chemin:Array=d.chemin
	var entree:=Vector2(d.bretelle[0][0],d.bretelle[0][1])+Vector2(d.centre)
	var i:=0
	var distance:=INF
	for k in chemin.size():
		var dist:=Vector2(chemin[k][0],chemin[k][1]).distance_squared_to(entree)
		if dist>=distance: continue
		distance=dist
		i=k
	var points:=chemin.slice(maxi(i-6,0),i+1)
	var q:Array=d.bretelle[1]
	var a:Vector3=d.position+Vector3(q[0],14.,q[1])
	var b:Vector3=d.position+Vector3(d.porte[0],14.,d.porte[2])+Vector3(cos(d.porte[3]),0.,sin(d.porte[3]))*1.04
	points.append([a.x,a.z,a.y])
	points.append([b.x,b.z,b.y])
	await _placer(_point(points[0]))
	if await _suivre(points,"seuil_"+str(d.id)):
		controle._ok(monde.semelle(joueur.position)=="pierre","pas_sur_paves_"+str(d.id))
	var herbe:=false
	for f in d.fleurs:
		var p:Vector3=d.position+Vector3(f[1],f[7],f[2])
		if monde.semelle(p)=="herbe":
			herbe=true
			break
	controle._ok(herbe,"pas_sur_herbe_"+str(d.id))
	await _placer(_point(chemin[0]))

func _raccord_canopes() -> void:
	# La relecture des instances impose un vrai serveur de rendu.
	var poses:=[{},{},{}]
	var marge:=INF
	var correct:=true
	for lot:MultiMeshInstance3D in monde.ambiance.bosquets:
		var niv:int=lot.get_meta("niveau")
		var pivot:=lot.global_transform*lot.custom_aabb.get_center()
		var deport:float=lot.get_meta("deport")
		for j in lot.multimesh.instance_count:
			var pose:=lot.global_transform*lot.multimesh.get_instance_transform(j)
			var centre:=pose*Vector3(0.,2.,0.)
			var cle:=centre.snapped(.01*Vector3.ONE)
			marge=minf(marge,deport-pivot.distance_to(centre))
			poses[niv][cle]=poses[niv].get(cle,0)+1
			var ton:=lot.multimesh.get_instance_custom_data(j)
			if not is_equal_approx(ton.a,float(niv)) or minf(ton.r,minf(ton.g,ton.b))<=.0: correct=false
	controle.mesures["marges_canopes"]={"pieds":poses[0].size(),"marge_m":marge}
	controle._ok(correct and poses[0].size()==plate.hauts.arbres and poses[0]==poses[1] and poses[0]==poses[2] and marge>=.05,"raccord_canopes")

func _balcons() -> void:
	var hauts:Node3D=plate.hauts
	if controle.rendu: _raccord_canopes()
	controle._ok(hauts.liste.size()==4 and hauts.arbres>1000 and hauts.massifs>3000,"quatre_bois_perches")
	for d: Dictionary in hauts.liste:
		var id:String=d.id
		var chemin:Array=d.chemin.duplicate()
		var pied:=_point(chemin[0])
		await _placer(pied)
		var decalage:=.0
		var essences:Dictionary={}
		for a in d.arbres:
			essences[a[6]]=true
			var q:Vector3=d.position+d.ile.basis*Vector3(a[0],a[1],a[2])
			var r:float=d.ile.scale.y*minf(1.62,d.ile.scale.x/d.ile.scale.y)*a[3]*a[5]
			decalage=maxf(decalage,absf(hauts.palier(q)-q.y-.028*r))
		for f in d.fleurs:
			var q:Vector3=d.position+Vector3(f[1],f[7],f[2])
			decalage=maxf(decalage,absf(hauts.palier(q)-q.y-.011))
		controle.mesures["bois_"+id]={"essences":essences.keys(),"arbres":d.arbres.size(),"fleurs":d.fleurs.size(),"ecart_m":decalage}
		controle._ok(essences.size()>=2 and decalage<.012,"pieds_"+id)
		controle._ok(joueur.is_on_floor() and hauts.nom(pied)==d.titre and monde.semelle(pied)=="terre","depart_"+id)
		controle._ok(hauts.bilan().touffes>0,"graminees_"+id)
		if await _suivre(chemin,id+"_aller"):
			chemin.reverse()
			await _suivre(chemin,id+"_retour")
		await _portail(d)
		controle._touche(KEY_F)
		joueur.mobile.global_position=Vector3(5353.,33.,915.)
		await controle._images(8)
		controle._ok(joueur.libre and joueur.is_on_floor() and hauts.corps.has(id),"ancre_"+id)
		controle._ok(hauts.bilan().touffes==0,"retrait_graminees_"+id)
		var tour:Array=d.cloches[0]
		joueur.mobile.global_position=d.position+Vector3(tour[0],32.,tour[2])
		controle._touche(KEY_G)
		for j in 6: await arbre.physics_frame
		controle._ok(joueur.libre,"cloche_fermee_"+id)
		if not joueur.libre: controle._touche(KEY_F)
		joueur.mobile.global_position=pied+Vector3.UP*18.
		controle._touche(KEY_G)
		for j in 7: await arbre.physics_frame
		controle._ok(not joueur.libre and joueur.position.distance_to(pied)<.15 and joueur.is_on_floor(),"pose_bois_"+id)
		if joueur.libre: controle._touche(KEY_F)
		var bas:=Vector3.ZERO
		for point in d.chemin:
			var sol:=_point([point[0],point[1]])
			monde.preparer_visite(sol)
			if sol.y<35. and joueur.accessible(sol+.052*Vector3.UP):
				bas=sol
				break
		controle._touche(KEY_F)
		joueur.mobile.global_position=bas+Vector3.UP*15.
		controle._touche(KEY_G)
		for j in 8: await arbre.physics_frame
		controle._ok(not bas.is_zero_approx() and not joueur.libre and joueur.position.distance_to(bas)<.22 and joueur.is_on_floor(),"sous_bois_"+id)
		if joueur.libre: controle._touche(KEY_F)
	joueur.repartir(0)
	for j in 15: await arbre.physics_frame
	var chiffres:Dictionary=hauts.bilan()
	controle.mesures["balcons"]=chiffres
	controle._ok(chiffres.erreurs==0 and chiffres.appuis==0 and chiffres.touffes==0 and chiffres.apports==chiffres.restitutions,"restitution_sommets")

func _belvedere() -> void:
	var trajet:=[[-283.6,-1713.],[-279.,-1713.],[-275.,-1713.],[-272.105,-1712.912],[-269.,-1713.]]
	await _placer(_point(trajet[0]))
	if await _suivre(trajet,"rose_aller"):
		trajet.reverse()
		await _suivre(trajet,"rose_retour")
	for q in [Vector3(-283.,.084,-1707.54),Vector3(-283.,.02,-1715.62),Vector3(-272.105,.061,-1712.912)]:
		q.y+=plate.seuil_haut
		controle._touche(KEY_F)
		joueur.mobile.global_position=q+Vector3.UP*18.
		controle._touche(KEY_G)
		for j in 6: await arbre.physics_frame
		var ok:bool=not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(q)<.015
		controle._ok(ok and monde.semelle(joueur.position)=="pierre","pose_rose_"+str(q.z))

func _pose_en_descente() -> void:
	var arche:Dictionary=plate.ouvrages.arche
	joueur.repartir(0)
	for id in [0,4,8,16,18]:
		var a:Array=arche.marches[id]
		var m:Vector2=arche.centre+arche.sens*(a[0]+a[1]*.5)
		controle._touche(KEY_F)
		joueur.mobile.global_position=Vector3(m.x,a[3]+6.,m.y)
		controle._touche(KEY_G)
		for j in 6: await arbre.physics_frame
		var p:=joueur.position
		var ok:bool=not joueur.libre and joueur.is_on_floor() and p.distance_to(Vector3(m.x,a[3],m.y))<.015
		controle._ok(ok and monde.semelle(p)=="pierre","pose_marche_"+str(id))
		if joueur.libre: controle._touche(KEY_F)

func _sons_de_tolbana() -> void:
	var son:Node3D=jeu.son
	var p:=Vector3(3038.,15.07,-3291.)
	var cloche:AudioStreamPlayer3D=son.cloche
	var v:float=plate.bati.options.vent
	var actif:bool=son.actif
	var volume:float=son.volume
	son.regler(.62,true)
	plate.bati.options.vent=1.
	son._moulin(Vector3.ZERO,.21)
	son._moulin(p,.21)
	var valides:=0
	var duree:float=TAU/plate.bati.VITESSE_AILES
	for i in son.meules.size():
		var s:AudioStreamPlayer3D=son.meules[i]
		var point:float=son._attaque_meule(s,i)
		if absf(s.stream.get_length()-duree)<.0001 and point>=0. and point<duree and s.stream.loop_end>0: valides+=1
	controle._ok(valides==3 and son.meules[0].playing and not son.meules[1].playing,"meules_calees_sur_les_ailes")
	controle._ok(son.place.size()==2 and son.place[0].playing and not son.place[1].playing,"fontaine_du_moulin")
	son._moulin(Vector3(2983.,15.07,-3320.),.21)
	controle._ok(not son.place[0].playing and son.place[1].playing,"fontaine_du_theatre")
	controle._ok(cloche.position.distance_to(Vector3(3014.911,31.7,-3319.901))<.003 and
		cloche.stream.loop_mode==AudioStreamWAV.LOOP_DISABLED,"cloche_du_pignon")
	controle._ok(son._a_heure(3599,0,1.) and son._a_heure(3598,1,.65)
		and not son._a_heure(0,0,1.) and not son._a_heure(-1,0,1.)
		and not son._a_heure(3599,0,0.) and not son._a_heure(3521,1,1.),"sonnerie_horaire")
	plate.bati.options.vent=1.5
	son._moulin(p,.21)
	controle._ok(son.meules[0].pitch_scale==1.5,"acceleration_du_moulin")
	plate.bati.options.vent=0.
	son._moulin(p,2.)
	controle._ok(not son.meules[0].playing and son.place[0].playing,"arret_des_ailes")
	son.regler(.38,false)
	controle._ok(not son._a_heure(3599,0,1.),"sonnerie_coupee")
	son._moulin(Vector3.ZERO,.22)
	controle._ok(not son.place[0].playing and not cloche.playing and son.seconde_locale==-1,"sortie_de_tolbana")
	plate.bati.options.vent=v
	son.regler(volume,actif)

func _ambiances() -> void:
	_sons_de_tolbana()
	var son:Node3D=jeu.son
	controle._ok(son.chutes.size()==3 and son.feuilles.stream.loop_end>0 and son.rives.stream.loop_end>0,"trois_cascades")
	controle._ok(monde.semelle(Vector3(2986.,13.4,-3347.))=="pierre" and monde.semelle(Vector3(2694.,0.,3843.))=="pierre"
			and monde.semelle(Vector3(3683.,.0,-671.))=="pierre" and monde.semelle(Vector3(3255.,12.3,-3322.))=="pierre","pas_des_bourgs")
	var jeux:=0
	var valides:=0
	for d:Dictionary in plate.ouvrages.liste:
		var q:=Vector3(d.x,0.,d.z)
		q.y=monde.altitude(q)
		var attendu:="pierre" if d.genre in ["ville","arche","jardin"] else "bois"
		if monde.semelle(q)==attendu: valides+=1
		if attendu=="bois": jeux+=1
	controle._ok(valides==plate.ouvrages.liste.size() and jeux>7,"materiaux_ouvrages")
	for d:Dictionary in plate.ouvrages.liste:
		if d.genre!="jetee": continue
		var origine:Vector2=d.centre-d.sens*d.longueur*.5
		var n:=0
		for i in range(-9,6):
			var q:Vector2=origine+(i+.5)*d.sens
			var pied:=Vector3(q.x,0.,q.y)
			pied.y=monde.altitude(pied)
			if monde.semelle(pied)==("terre" if i<0 else "bois"): n+=1
		controle._ok(n==15,"terre_et_planches_"+d.nom)
	var p:=Vector3(3074.,0.,-3301.)
	var haut:float=monde.altitude(p)
	var bas:float=monde.altitude(p,true)
	controle._ok(haut-bas>2.2 and monde.semelle(Vector3(p.x,bas,p.z))!="bois","ravin_sous_le_tablier")
	controle._ok(monde.semelle(Vector3(3962.,0.,3406.))=="terre" and monde.semelle(Vector3(-1309.,0.,2557.))=="pierre","terre_et_parvis")
	controle._ok(monde.semelle(Vector3(-441.,3.45,-1360.))=="terre" and monde.semelle(Vector3(5126.,8.5,-1804.))=="terre","abrasion_des_seuils")
	controle._ok(monde.semelle(Vector3(5126.,8.595,-1810.))=="pierre" and monde.semelle(Vector3(4964.,0.,-2009.))=="pierre","assises_ruines")
	controle._ok(monde.semelle(Vector3(-283.,21.84,-1713.))=="pierre" and monde.semelle(Vector3(-272.,21.86,-1713.))=="pierre"
			and monde.semelle(Vector3(-283.,21.8,-1701.))=="terre","assises_et_rose")
	son._ecouter(Vector3(-848.,4.,1694.61))
	controle._ok(son.cible.is_finite() and absf(son.cible.y-1.85)<.05,"rive_iris")
	son._ecouter(Vector3(-848.,63.4,1662.))
	controle._ok(son.cible.is_finite() and son.cible.y>61.,"bief_suspendu")
	son._ecouter(Vector3(-848.,83.,1694.61))
	controle._ok(not son.cible.is_finite(),"clapot_lointain")
	var vert:=0.
	for point in reseau.routes["nord-bois"]:
		son._ecouter(_point(point)+Vector3.UP*1.67)
		vert=maxf(vert,son.couvert)
	controle._ok(vert>.7,"souffle_des_bois")
	son._ecouter(Vector3(0.,3.7,0.))
	controle._ok(not son.cible.is_finite() and son.couvert==0.,"ambiance_village")
	var volume:float=son.volume
	var actif:bool=son.actif
	son.regler(.37,false)
	var i:int=son.numero
	son.marcher(joueur.position,"bois",false)
	controle._ok(AudioServer.is_bus_mute(0) and son.numero==i,"silence")
	son.regler(volume,actif)
	var j:=-1
	var double:=false
	for k in 6:
		son.marcher(joueur.position,"bois",false)
		if son.dernier.bois==j: double=true
		j=son.dernier.bois
	controle._ok(not double and j>=0 and son.pas.bois.size()==3,"pas_sur_planches")
	controle.mesures.ambiances={"ponts":valides,"bois":jeux,"chutes":son.chutes.size(),"souffle_max":vert}
