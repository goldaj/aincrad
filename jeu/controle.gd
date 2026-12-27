extends Node

## Exerce les commandes du jeu sans capturer le pointeur ni envoyer d'entrée au bureau.
var jeu: Node3D
var dossier := ""
var echecs := []
var mesures := {}
var args: PackedStringArray
var rendu := true
var numero := 0

func verifier(app: Node3D, arguments: PackedStringArray) -> void:
	jeu = app
	args = arguments
	dossier = "user://controle/"+jeu.journal.id+"/"
	rendu = DisplayServer.get_name()!="headless"
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(dossier))
	print("CONTROLE ",ProjectSettings.globalize_path(dossier))
	jeu.commande_test = Vector3.ZERO
	_preferences()
	await _images(6)
	_ok(jeu.village.statistiques.maisons==10,"dix_batiments")
	_ok(jeu.village.statistiques.modeles>=18 and jeu.village.modeles.has_all(["Chene","Hetre","Charme","Erable","Pommier","Loin","Bois","Herbe","Ble","BotaFleurDesChamps","Culture","BotaFourre","BotaBrinChene","BotaFougere","BotaGlycine","Galets","Rosette","Humus","Pousse","Prairie","Drue","Seigle","Froment"]),"modeles_blender")
	_ok(jeu.village.modeles.has_all(["FromentMur","SeigleMur"]),"epis_en_volume")
	var arbres_iles: Array[int]=[0,0,0]
	for bosquet in jeu.village.ambiance.bosquets:
		arbres_iles[bosquet.get_meta("niveau")]+=bosquet.multimesh.instance_count
	_ok(jeu.village.ambiance.balcons.size()==4 and arbres_iles[0]>1000 and arbres_iles[0]==arbres_iles[1] and arbres_iles[1]==arbres_iles[2],"sommets")
	_ok(jeu.village.statistiques.pieces.toit>=25000 and jeu.village.statistiques.pieces.crete>=500 and jeu.village.modeles.has_all(["Losange","Ecaille","Botte","Franges","Faitiere"]),"toits_en_relief")
	var lots: Dictionary=jeu.village.statistiques.pieces
	var foyer=jeu.village.foyer
	_ok(foyer.is_inside_tree() and foyer.feu.multimesh.visible_instance_count>=7 and foyer.lumiere.light_energy>0. and foyer.volutes.multimesh.visible_instance_count>=5,"feu_du_four")
	_ok(lots.bucher>600 and jeu.village.modeles.has_all(["Rondin","BoisFendu"]),"bois_de_chauffe")
	_ok(lots.pierres>250 and lots.fleurs>100 and jeu.village.modeles.has_all(["Moellon","Boutisse","Eglantine","Tremiere","Bouton","Feuillu"]),"jardins")
	_ok(lots.fenetre >= 500 and jeu.village.modeles.has_all(["Persienne","Vantail","Vitrail","Embrasure","PetitsBois"]),"menuiseries")
	_ok(lots.vaisselle>=27 and lots.pommes>=750 and lots.recolte>=18 and jeu.village.modeles.has_all(["Barrique","Banne","Reinette","Assiette","Tasse","Croissant","Tartelette"]),"tables_verger")
	_ok(lots.fanal==jeu.village.statistiques.lanternes and jeu.village.modeles.has("Fanal"),"suspensions")
	_ok(lots.arbre==2 and lots.rue>10000 and lots.floraison>1000 and lots.chute>100 and lots.jonchee>500,"pavage_ombrage_floraison")
	_ok(jeu.village.statistiques.pieces.marche>=30 and jeu.village.statistiques.pieces.paille>=200 and jeu.village.modeles.has_all(["Cruche","Pot","Bol","Verre","Ampoule"]),"details_rue")
	_ok(jeu.village.statistiques.herbier==44 and jeu.village.statistiques.talus==jeu.village.donnees.details,"sous_bois")
	_ok(jeu.village.statistiques.troncs>=1000,"troncs")
	if "--vr" in args and not jeu.vr:
		_ok(not jeu.alerte_xr.is_empty() and jeu.attente,"repli_ecran_vr")
	if "--stereo" in args:
		_ok(jeu.vr and jeu.stereo_test,"simulateur_stereo")
	if jeu.vr:
		_ok(jeu.immersion!=null and get_viewport().use_xr,"vue_xr")
		await _images(12)
		if jeu.stereo_test:
			await _stereo()
	else:
		await _menus()
		await _commandes()
		if "--court" not in args:
			_herbier()
			await _parcours()
			await _simulation()
	if rendu and "--court" not in args and not jeu.vr:
		await _album()
	_fin()

func _images(n: int) -> void:
	for i in n:
		await get_tree().process_frame

func _ok(verifie: bool, nom: String) -> void:
	numero += 1
	mesures[nom] = verifie
	if not verifie:
		echecs.append(nom)
		print("ECHEC ",nom)
	jeu.journal.ecrire("controle",{"nom":nom,"ok":verifie})

func _photo(nom: String) -> void:
	if not rendu:
		return
	await _images(3)
	await RenderingServer.frame_post_draw
	var im := get_viewport().get_texture().get_image()
	var code := im.save_png(dossier+nom+".png")
	_ok(code==OK and im.get_width()>=640,"capture_"+nom)
	jeu.journal.ecrire("illustration",{"nom":nom,"vue":jeu._etat()})

func _touche(c: Key) -> void:
	var e := InputEventKey.new()
	e.pressed = true
	e.physical_keycode = c
	e.keycode = c
	jeu.commande_forcee = true
	jeu._input(e)
	jeu.commande_forcee = false

func _preferences() -> void:
	var p = preload("res://preferences.gd").new(true)
	p.qualite(4)
	p.donnees.fov = 55
	p.donnees.son = .315
	p.sauver()
	p.charger("quest")
	p.donnees.angle = 45
	p.sauver()
	p._reprendre_commandes()
	p.charger("pc")
	_ok(p.migre and p.donnees.fov==55 and p.donnees.son==.315 and p.donnees.qualite==2 and p.donnees.auto_echelle,"reprise_sans_ancien_ultra")
	var uhd := Vector2i(3840,2160)
	_ok(p.echelle_pour(Vector2i(1280,720))==100 and p.echelle_pour(Vector2i(1920,1080))==100 and p.echelle_pour(Vector2i(2560,1440))==80 and p.echelle_pour(uhd)==55,"echelle_selon_fenetre")
	p.qualite(4)
	_ok(not p.donnees.auto_echelle and p.echelle_pour(uhd)==120,"ultra_libre")
	p.charger("quest")
	_ok(p.donnees.angle==45 and p.echelle_pour(uhd)==85 and p.cible()==72,"profil_quest_independant")
	p.charger("cv1")
	_ok(p.echelle_pour(uhd)==90 and p.cible()==90,"profil_cv1_independant")

func _menus() -> void:
	_ok(jeu.attente,"entree_menu")
	await _photo("accueil")
	jeu._action("options")
	for i in 4:
		jeu.interface._onglet(i)
		await _images(2)
		_ok(jeu.interface.onglet==i,"onglet_%d"%i)
		if i==0 or "--court" not in args: await _photo("reglages_%d"%i)
	var initiale: int = jeu.profil.donnees.echelle
	jeu._modifier("echelle",160)
	jeu._adapter_resolution()
	_ok(not jeu.profil.donnees.auto_echelle and is_equal_approx(get_viewport().scaling_3d_scale,1.60),"curseur_verrouille")
	jeu._modifier("auto_echelle",true)
	_ok(jeu.profil.donnees.echelle==initiale and jeu.profil.donnees.auto_echelle,"curseur_reinitialise")
	await _images(1)
	jeu._action("retour")
	_touche(KEY_M)
	await _photo("plan")
	_touche(KEY_ESCAPE)
	jeu._action("jouer")
	await _images(10)
	_ok(not jeu.attente and jeu.joueur.camera.current,"entree_marche")
	await _photo("place")

func _commandes() -> void:
	var j: CharacterBody3D = jeu.joueur
	var p := j.position
	jeu.commande_test = Vector3.FORWARD
	await _images(15)
	jeu.commande_test = Vector3.ZERO
	await _images(7)
	_ok(p.distance_to(j.position)>.23,"mouvement")
	_touche(KEY_SPACE)
	await _images(4)
	_ok(j.position.y > p.y+.09,"saut")
	await _images(23)
	_ok(absf(j.position.y-2.1)<.05,"atterrissage")
	_touche(KEY_F)
	_ok(j.libre and j.mobile.current,"camera_libre")
	var sol := j.position
	jeu.commande_test = Vector3.UP
	await _images(11)
	jeu.commande_test = Vector3.ZERO
	_ok(j.mobile.global_position.y>sol.y+2.03,"elevation")
	_touche(KEY_F)
	_ok(not j.libre and j.position.distance_to(sol)<.032,"retour_marche")
	_touche(KEY_R)
	_touche(KEY_F3)
	await _images(10)
	await _photo("diagnostic")
	_touche(KEY_F3)
	_touche(KEY_ESCAPE)
	_ok(jeu.attente,"pause")
	_touche(KEY_ESCAPE)
	_ok(not jeu.attente,"reprise")
	jeu.interface.hud.temps = 0.
	jeu.interface.hud.depuis = 0.

func _herbier() -> void:
	var f=jeu.village.frondaison
	_ok(f.dessins.size()==8 and f.groupes.size()==8 and f.pres.size()==7,"essences_rameaux")
	var lots:Dictionary=jeu.village.statistiques.pieces
	_ok(lots.ramure==816 and lots.plantation==6780,"plantations")
	for cas in [
		["buisson",Vector3(75.2,4.574,78.247),false],
		["canopée",Vector3(29.383,23.869,180.324),true],
		["îlot",Vector3(294.952,302.566,-945.454),true],
	]:
		f.ajuster(cas[1])
		var n: int=f.nombre if cas[2] else f.semis
		mesures[cas[0]+"_instances"]=n
		_ok(n>0,"volume_"+cas[0])
	f.ajuster(Vector3(820.,871.,1310.))
	var vide:bool=f.nombre==0 and f.semis==0
	for m in f.pres+f.groupes:
		vide=vide and not m.visible
	_ok(vide,"loin_des_rameaux")
	f.ajuster(get_viewport().get_camera_3d().global_position)

func _parcours() -> void:
	var j: CharacterBody3D = jeu.joueur
	var espace := get_viewport().world_3d.direct_space_state
	for i in j.POINTS.size():
		j.repartir(i)
		_ok(j.accessible(j.position),"point_%d"%i)
	# La capsule doit entrer entre les piliers et franchir les marches, même après
	# une modification de la devanture. Les portes restent closes dans cette visite.
	for b in jeu.village.donnees.batis:
		var plan:Array=b.plan
		var avant:=Vector3(-sin(plan[4]),0.,cos(plan[4]))*float(b.facade)
		var entree:=Vector3(plan[0],b.sol,plan[1])+avant*(float(plan[3])*.5-float(b.get("retrait",.68)))
		var passage:bool=not j.accessible(entree+avant*.31,false)
		for dz in [.819,1.15,1.75,2.4,2.91]:
			var position_pied:=entree+avant*float(dz)
			position_pied.y+=.466 if dz<1.6 else .012
			passage=passage and j.accessible(position_pied,dz>1.6)
		_ok(passage,"acces_"+str(b.id))
	# Vérifier le centre et les deux côtés d'une bande pour deux marcheurs, même en courbe.
	var sondes := 0
	var numero := 0
	for chemin in jeu.village.donnees.chemins:
		var points: Array = chemin.points
		var libre := true
		for k in range(1, points.size()):
			var a := Vector3(points[k-1][0],0.,points[k-1][1])
			var b := Vector3(points[k][0],0.,points[k][1])
			var cote := Vector3.UP.cross((b-a).normalized())*.438
			var pas := maxi(1,ceili(a.distance_to(b)/.227))
			for i in range(pas+1):
				for rang in [-1,0,1]:
					var pied := a.lerp(b,float(i)/pas)+cote*float(rang)
					pied.y=jeu.village.altitude(pied)
					sondes+=1
					if not j.accessible(pied):
						if libre: mesures["obstruction_%d"%numero]=[pied.x,pied.y,pied.z]
						libre=false
		_ok(libre,"chemin_%d"%numero)
		numero+=1
	mesures["sondes_chemins"]=sondes
	var jardin_libre := true
	for i in range(73):
		var p:=Vector3(21.33,0.,1.33+i*.212)
		p.y=jeu.village.altitude(p)
		if not j.accessible(p): jardin_libre=false
	_ok(jardin_libre,"passage_treille")
	var erreur := .0
	for x in range(-225,229,37):
		for z in range(-187,192,42):
			var p := Vector3(x+.274,0.,z+.589)
			var requete := PhysicsRayQueryParameters3D.create(p+Vector3.UP*18,p+Vector3.DOWN*18,1)
			var touche := espace.intersect_ray(requete)
			if touche.is_empty(): erreur = 999.
			else: erreur = maxf(erreur,absf(touche.position.y-jeu.village.altitude(p)))
	# Les quatre raccords avec le relief de l'atlas et les traces du chemin.
	var grille=jeu.village.terroir
	var ecart_joint:=.0
	for i in range(-159,160,2):
		for h in [-160.017,-160.,-159.983,159.983,160.,160.017]:
			for p in [Vector3(i+.378,0.,h),Vector3(h,0.,i-.184)]:
				var scan:=PhysicsRayQueryParameters3D.create(p+Vector3.UP*35,p+Vector3.DOWN*35,1)
				var result:=espace.intersect_ray(scan)
				ecart_joint=maxf(ecart_joint,999. if result.is_empty() else absf(result.position.y-jeu.village.altitude(p)))
	mesures["ecart_joint_m"]=ecart_joint
	_ok(ecart_joint<=.002,"raccord_terroir")
	var ecart_voie:=.0
	var creux:=.0
	for i in range(500):
		var p:=Vector3(sin(.1341*i)*1.291,0.,51.+.09271*i)
		var scan:=PhysicsRayQueryParameters3D.create(p+Vector3.UP*19,p+Vector3.DOWN*19,1)
		var sol:=espace.intersect_ray(scan)
		var calc:float=jeu.village.altitude(p)
		ecart_voie=maxf(ecart_voie,999. if sol.is_empty() else absf(sol.position.y-calc))
		var lointain:float=jeu.village.Terroir.hauteur(p,jeu.village.niveaux,jeu.village.grille,jeu.village.demi,jeu.village.pas)
		creux=maxf(creux,lointain-calc)
	mesures["ecart_voie_m"]=ecart_voie
	mesures["orniere_m"]=creux
	_ok(ecart_voie<=.002 and creux>.028 and grille.pas<.32,"orniere_physique")
	mesures["ecart_sol_m"] = erreur
	_ok(erreur<=.002,"relief_physique")
	j.position = Vector3(-.69,2.14,-1.)
	j.velocity = Vector3.ZERO
	jeu.commande_test = Vector3.FORWARD
	j.cap = 0.
	await _images(83)
	jeu.commande_test = Vector3.ZERO
	_ok(j.position.y>2.495 and j.position.z>-7.61 and j.position.z<-7.32,"marches_et_porte")
	j.repartir(0)
	j.position = Vector3(-8.,2.14,13.)
	j.cap = 0.
	jeu.commande_test = Vector3.FORWARD
	await _images(49)
	jeu.commande_test = Vector3.ZERO
	_ok(j.position.z>=10.10 and j.position.z<10.35,"blocage_bassin")
	j.position=Vector3(-49.,0.,75.)
	j.position.y=jeu.village.altitude(j.position)+.041
	j.velocity=Vector3.ZERO
	j.tangage=-.91
	j.camera.rotation.x=j.tangage
	jeu.commande_test=Vector3.FORWARD
	await _images(16)
	jeu.commande_test=Vector3.ZERO
	var champ=jeu.village.prairie
	var grains := 0
	for touffe in champ.cultures.get_children():
		if touffe.is_visible_in_tree() and touffe.multimesh==champ.minutieux:
			grains+=1
	_ok(champ.cultures.visible and (grains>0)==(champ.qualite>=2),"grains_a_portee")
	if rendu:
		var position_brins: Vector4=champ.tapis.get_shader_parameter("pas_joueur")
		var sillage: Vector2=champ.tapis.get_shader_parameter("sillage")
		_ok(j.position.z<74.8 and absf(position_brins.z-j.position.z)<.061 and sillage.y<-.01,"brins_en_marche")
		await _photo("champ_en_marche")
	j.tangage=.0
	j.camera.rotation.x=j.tangage
	j.position = Vector3(0.,jeu.village.altitude(Vector3(0,0,299))+.041,299.)
	j.velocity = Vector3.ZERO
	jeu.commande_test = Vector3.BACK
	await _images(21)
	jeu.commande_test = Vector3.ZERO
	_ok(j.position.z>299.9 and j.position.z<=300.01,"limite_marche")
	_touche(KEY_F)
	j.mobile.global_position = Vector3(444.,28.,14.)
	_touche(KEY_G)
	await _images(2)
	_ok(j.libre,"hors_zone_libre")
	j.mobile.global_position = Vector3(-1.,8.,12.)
	_touche(KEY_G)
	await _images(4)
	_ok(not j.libre and absf(j.position.y-2.1)<.05,"pose_valide")
	j.repartir(0)

func _simulation() -> void:
	var j: CharacterBody3D = jeu.joueur
	var xr = jeu.Immersion.new()
	jeu.add_child(xr)
	jeu.attente = true
	xr.creer(j,jeu.profil.donnees,null,true)
	await _images(2)
	xr.physique(1./90.)
	var tete: Vector3 = xr.casque.global_position
	xr.tourner(PI/6.)
	_ok(tete.distance_to(xr.casque.global_position)<.001,"pivot_sous_casque")
	xr.casque.position += Vector3(.121,0.,-.32)
	tete = xr.casque.global_position
	xr.suivre()
	_ok(tete.distance_to(xr.casque.global_position)<.002,"suivi_physique")
	xr.valable = xr.trajectoire(xr.casque.global_position-Vector3.UP*.343,Vector3.FORWARD)
	xr._dessiner()
	var atterrissage: Vector3 = xr.destination
	_ok(xr.transporter() and atterrissage.distance_to(j.position)<.03,"teleportation_sol")
	_ok(not xr.trajectoire(Vector3(-.7,3.54,-4.71),Vector3.FORWARD),"teleportation_mur_refusee")
	_ok(not xr.trajectoire(Vector3(-8.,3.84,11.86),Vector3(0,-.8,-1).normalized()),"teleportation_bassin_refusee")
	xr.menu(true)
	xr._naviguer(Vector2.ZERO)
	xr._naviguer(Vector2(0.,-1.))
	_ok(xr.choix==1,"navigation_menu_3d")
	xr.menu(false)
	xr.origine.queue_free()
	xr.queue_free()
	j.repartir(0)
	jeu.attente = false
	await _images(3)

func _album() -> void:
	jeu.interface.hide()
	var j: CharacterBody3D = jeu.joueur
	for i in [0,1,2,3,4,5,6,7,8]:
		j.repartir(i)
		await _images(4)
		await _photo("lieu_%d"%i)
	j.repartir(0)
	j.basculer()
	j.mobile.global_position = Vector3(8.7,16.3,22.17)
	j.mobile.look_at(Vector3(-3.,4.7,-8))
	await _photo("vol")
	_touche(KEY_F6)
	await _photo("coucher")
	j.basculer()
	_touche(KEY_F6)
	jeu.interface.show()

func _fin() -> void:
	var rapport := {"total":numero,"echecs":echecs,"mesures":mesures,"rendu":rendu}
	var f := FileAccess.open(dossier+"resultat.json",FileAccess.WRITE)
	f.store_string(JSON.stringify(rapport,"\t"))
	f.close()
	jeu.journal.ecrire("rapport",rapport,true)
	print("BILAN ",numero," contrôles, ",echecs.size()," écarts.")
	jeu._fermer(0 if echecs.is_empty() else 9)

var stereo_fini := false
var stereos := {}

func _stereo() -> void:
	_ok(jeu.xr.get_view_count()==2,"deux_vues")
	_ok(absf(jeu.immersion.origine.world_scale-1.0)<.0001,"un_metre")
	await _images(10)
	jeu.immersion.menu(true)
	await _images(6)
	await RenderingServer.frame_post_draw
	var texture := get_viewport().get_texture().get_rid()
	RenderingServer.call_on_render_thread(_lire_yeux.bind(texture,dossier))
	for i in 120:
		await _images(1)
		if stereo_fini: break
	_ok(stereo_fini and stereos.get("couches")==2,"stereo_recue")
	_ok(stereos.get("differentes",false),"parallaxe")
	_ok(stereos.get("sorties",0)==2,"enregistrement_yeux")
	mesures["rendu_stereo"] = stereos
	jeu.immersion.menu(false)
	await _images(3)

func _lire_yeux(texture: RID, nom: String) -> void:
	var rd := RenderingServer.get_rendering_device()
	var tex := RenderingServer.texture_get_rd_texture(texture,false)
	var r := {"couches":0,"sorties":0}
	if rd and tex.is_valid():
		var fmt := rd.texture_get_format(tex)
		r.couches = fmt.array_layers
		r.largeur = fmt.width
		r.hauteur = fmt.height
		var precedente := PackedByteArray()
		for i in fmt.array_layers:
			var pixels := rd.texture_get_data(tex,i)
			if pixels.size()==fmt.width*fmt.height*4:
				if i>0: r.differentes = pixels!=precedente
				precedente = pixels
				var img := Image.create_from_data(fmt.width,fmt.height,false,Image.FORMAT_RGBA8,pixels)
				img.convert(Image.FORMAT_RGB8)
				if img.save_png(nom+"oeil_%d.png"%i)==OK:
					r.sorties += 1
	_stereo_recu.call_deferred(r)

func _stereo_recu(resultat: Dictionary) -> void:
	stereos = resultat
	stereo_fini = true
