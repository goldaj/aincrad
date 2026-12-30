extends "res://rendu/visite_ascension.gd"
## Rejoue l'entrée depuis le menu avec les commandes de la promenade.
func verifier(c:Node) -> void:
	controle=c
	jeu=c.jeu
	joueur=jeu.joueur
	passages=jeu.passages
	arbre=jeu.get_tree()
	joueur.fait.connect(_fait)
	album="--album" in c.args
	ident="bois"
	controle._touche(KEY_M)
	var ui:Control=jeu.interface
	ui.bouton_passages.pressed.emit()
	ui.choisir_passage("Zumfut")
	_ok(ui.reperes.size()==41 and ui.reperes.has(401) and ui.reperes.has(441),"menu")
	if ui.reperes.has(401): ui.reperes[401].pressed.emit()
	Engine.max_fps=0
	await _attendre(17)
	_ok(passages.foret!=null and _memoire_001() and joueur.is_on_floor(),"depart")
	_ok(passages.foret!=null and passages.foret.habitations==122,"maisons")
	if passages.foret:
		if "--route" in c.args: await _itineraires()
		elif "--atelier" in c.args: await _escalier()
		elif "--camp" in c.args: await _camp()
		elif "--grottes" in c.args: await _grottes()
		elif "--cretes" in c.args: await _cretes()
		elif "--anse" in c.args: await _anse()
		elif album: await _vues_foret()
		else: await _stations()
	var ancien:Node3D=passages.salle
	controle._touche(KEY_R)
	await _attendre(13)
	_ok(not passages.actif() and not is_instance_valid(ancien) and not passages.foret and passages.banques.is_empty() and not jeu.village.plateau.en_veille and joueur.collision_mask==7 and joueur.is_on_floor(),"retour_cite")
	joueur.fait.disconnect(_fait)
	if FileAccess.file_exists(passages.halte.chemin):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(passages.halte.chemin))

func _stations() -> void:
	var precedent:Node3D=passages.salle
	for i in 41:
		ident="bois_%d"%(401+i)
		var attendu:Vector3=passages.Zumfut.position(passages.plan,401+i)
		var avant:=Time.get_ticks_msec()
		jeu._repere(401+i)
		await _attendre(15)
		if joueur.position.distance_to(attendu)>.13 or not joueur.is_on_floor():
			print(ident," appui ",joueur.position," cible ",attendu)
		_ok(joueur.position.distance_to(attendu)<.13 and joueur.is_on_floor() and joueur.accessible(joueur.position+Vector3.UP*.06),"appui")
		_ok(passages.salle==precedent and passages.foret.nb_appuis>0 and passages.foret.actifs.size()<30 and _memoire_001(),"charge")
		if i in [0,6,15,34,40]:
			controle._touche(KEY_M)
			_ok(jeu.interface.carte.plan==passages.plan and jeu.interface.carte.accent==i and jeu.interface.reperes.has(i+401),"plan")
			jeu.interface.vue_urbus.pressed.emit()
			_ok(jeu.interface.carte.pas<5.,"zoom")
			controle._touche(KEY_M)
			Engine.max_fps=0
			controle._touche(KEY_TAB)
			await _attendre(6)
			_ok(jeu.interface.mini.galerie.plan==passages.plan,"mini")
			controle._touche(KEY_TAB)
			controle._touche(KEY_F)
			await _attendre(6)
			joueur.mobile.global_position=joueur.position+Vector3.UP*18.
			controle._touche(KEY_G)
			await _attendre(12)
			_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(attendu)<.15,"vol_pose")
			if joueur.libre: controle._touche(KEY_F)
		if i==6 or i==34:
			await _verifier_halte()
			_ok(passages.foret!=null and passages.halte.lire().lieu=="003.zumfut","halte")
			precedent=passages.salle
		print(ident," ",Time.get_ticks_msec()-avant," ms avec attente")

func _itineraires() -> void:
	var debut:=0
	var fin:int=passages.plan.departs.size()
	if "--rues" in controle.args:
		debut=14
	else: fin=14
	for arg in controle.args:
		if arg.begins_with("--voie="):
			debut=clampi(arg.get_slice("=",1).to_int(),0,passages.plan.departs.size()-1)
			fin=debut+1
	for i in range(debut,fin):
		var trajet:Array=passages.plan.axe if i==0 else passages.plan.annexes[i-1]
		var premier:Array=trajet[0]
		var sonde:=Vector3(premier[0],passages.plan.departs[i]+1.4,premier[1])
		passages.foret.suivre(sonde,sonde,true)
		await _attendre(3)
		var cible:Vector3=passages.appui(sonde)
		ident="voie_%02d"%i
		_ok(cible.is_finite(),"depart")
		if not cible.is_finite(): continue
		joueur.placer(cible,.0,-.08,true)
		await _attendre(9)
		for sens in 2:
			ident="voie_%02d_%d"%[i,sens]
			var initial:float=joueur.distance
			var chocs:int=joueur.nbr_collisions
			perdus=0
			rattrapages=0
			max_pas=0.
			var fait:=true
			var indice:=0
			for j in range(1,trajet.size()):
				indice=j if sens==0 else trajet.size()-j-1
				var t:Array=trajet[indice]
				if not await _suivre(Vector3(t[0],0.,t[1])):
					fait=false
					break
			var m:={"distance":joueur.distance-initial,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages,"dernier":indice}
			controle.mesures[ident]=m
			print(ident," ",m)
			_ok(fait and m.chocs==0 and rattrapages==0 and max_pas<.111 and perdus<10,"marche")
			if not fait: break

func _vues_foret() -> void:
	var liste:=[401,402,404,407,409,416,423,424,426,431,433,435,437]
	for arg in controle.args:
		if arg.begins_with("--vues="):
			liste.clear()
			for code in arg.get_slice("=",1).split(","): liste.append(code.to_int())
	jeu.interface.hud.hide()
	for id in liste:
		jeu._repere(id)
		jeu.interface.hud.hide()
		await controle._images(17)
		await controle._photo("bois_%d"%id)
		if id==401:
			_regard(Vector3.BACK,.29)
			await controle._photo("retour_racines")
		if id==407:
			controle._touche(KEY_M)
			await controle._photo("carte_foret")
			jeu.interface.vue_urbus.pressed.emit()
			await controle._photo("plan_zumfut")
			controle._touche(KEY_M)
	jeu.interface.hud.show()

func _escalier() -> void:
	ident="volée_atelier"
	jeu._repere(410)
	await _attendre(13)
	var centre:=Vector3(821.,12.,1866.)
	var v:=Vector3(-41.,0.,-26.).normalized()
	var u:=v.cross(Vector3.UP)
	var initial:Vector3=joueur.position
	var trajet:Array[Vector3]=[initial,centre+v*8.,centre+v*5.31+u*2.841]
	for j in 57:
		var a:=TAU*j/28.
		trajet.append(centre+2.86*(u*cos(a)-v*sin(a))+Vector3.UP*j*.15)
	trajet.append(centre+u*6.53+Vector3.UP*8.4)
	trajet.append(centre+u*9.51+Vector3.UP*8.4)
	jeu.interface.hud.hide()
	if album: await controle._photo("escalier_seuil")
	for sens in 2:
		var chocs:int=joueur.nbr_collisions
		var distance:float=joueur.distance
		max_pas=0.
		perdus=0
		rattrapages=0
		for j in range(1,trajet.size()):
			var i:=j if sens==0 else trajet.size()-1-j
			var arrive:=await _suivre(trajet[i])
			if not arrive or not joueur.is_on_floor() or absf(joueur.position.y-trajet[i].y)>.16:
				_ok(false,"marche_%d_%d"%[sens,i])
				print(ident," interruption ",joueur.position," cible ",trajet[i])
				return
			if album and not sens and i in [1,11,31,53]:
				_regard(trajet[i+4]-joueur.position,.05)
				await controle._photo("escalier_%02d"%i)
		var m:={"distance":joueur.distance-distance,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages}
		print(ident," ",m)
		controle.mesures[ident+str(sens)]=m
		_ok(m.chocs==0 and max_pas<.111 and rattrapages==0 and perdus==0,"montee" if sens==0 else "descente")
		if sens==0:
			_regard(u,.08)
			_ok(passages.lieu(joueur.position)=="Galerie de l’atelier" and passages.niveau==0,"galerie")
			if album:
				await controle._photo("enseigne")
				_regard(-u,-.28)
				await controle._photo("escalier_haut")
			await _verifier_halte()
			_ok(passages.halte.titre()=="Galerie de l’atelier","titre")
			jeu.interface.hud.hide()
			# Faire tout le tour de la galerie avant de redescendre.
			for i in range(1,37):
				var t:=TAU*i/36.
				var q:=centre+9.51*(u*cos(t)-v*sin(t))
				if not await _suivre(q) or absf(joueur.position.y-20.4)>.117:
					_ok(false,"coursive_%d"%i)
					return
			_ok(joueur.is_on_floor(),"cercle_complet")
	_ok(joueur.position.distance_to(initial)<.16 and _memoire_001(),"retour_place")
	jeu.interface.hud.show()

func _promenade(nom:String,id:int,ligne:Array,photos:Dictionary={},revenir:=true) -> bool:
	ident=nom
	jeu._repere(id)
	await _attendre(12)
	jeu.interface.hud.hide()
	var initial:Vector3=joueur.position
	var chocs:int=joueur.nbr_collisions
	var distance:float=joueur.distance
	max_pas=0.
	perdus=0
	rattrapages=0
	var ok:=true
	for j in range((2 if revenir else 1)*ligne.size()):
		var i:=j if j<ligne.size() else 2*ligne.size()-j-2
		var point:=initial
		if i>=0:
			var a:Array=ligne[i]
			point=Vector3(a[0],0.,a[1])
		if not await _suivre(point):
			print(nom," segment ",j," à ",point)
			ok=false
			break
		if album and photos.has(j):
			var t:Array=photos[j]
			_regard(Vector3(t[1],0.,t[2])-joueur.position,t[3])
			await controle._photo(t[0])
		if nom=="belvedere" and j==19:
			_ok(passages.lieu(joueur.position)=="Belvédère du sureau","plateforme")
			await _verifier_halte()
			_ok(passages.halte.titre()=="Belvédère du sureau","halte_belvedere")
			jeu.interface.hud.hide()
		if nom=="deux_sous_sols" and j==12:
			_ok(passages.lieu(joueur.position)=="Le réfectoire" and passages.niveau==0,"lieu")
			await _verifier_halte()
			_ok(passages.halte.titre().ends_with("SS2") and _memoire_001(),"halte_souterraine")
			jeu.interface.hud.hide()
		if i>=0 and ligne[i].size()>2:
			_ok(absf(joueur.position.y-ligne[i][2])<.17,"altitude_%d"%j)
	var m:={"distance":joueur.distance-distance,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages}
	print(nom," ",m)
	controle.mesures[nom]=m
	_ok(ok and m.chocs==0 and max_pas<.111 and rattrapages==0 and perdus==0,"parcours")
	_ok(joueur.is_on_floor() and (not revenir or joueur.position.distance_to(initial)<.16),"arrivee")
	jeu.interface.hud.show()
	return ok

func _camp() -> void:
	await _promenade("tentes_sud",415,[[2060.,2920.],[2071.,2920.],[2087.,2920.],[2096.,2920.],
		[2100.,2915.],[2104.75,2910.46,16.],[2105.46,2909.68,16.],[2104.2,2911.1],
		[2100.,2915.],[2098.9,2910.],[2098.18,2907.66],[2098.63,2905.12,16.],[2098.18,2907.66],
		[2098.9,2910.],[2100.,2915.],[2104.,2920.],[2111.53,2920.,16.]],
		{0:["bannieres",2071.,2920.,.064],3:["foyer",2096.,2926.,-.08],
		6:["bains",2106.42,2907.13,-.17],11:["repas",2099.,2903.,-.261],
		16:["pavillon",2114.,2920.,-.094]})
	await _promenade("demi_lune",422,[[-890.,1757.],[-890.,1744.],[-890.,1721.],[-890.,1710.,17.4],[-890.,1680.]],
		{1:["palissade",-890.,1700.,.069],3:["camp_riviere",-875.,1710.,.0]})

func _grottes() -> void:
	await _promenade("deux_sous_sols",440,[[2999.,-1480.,14.1],[3007.5,-1480.,11.7],[3017.5,-1480.,9.3],
		[3017.5,-1477.5],[3017.5,-1470.,6.9],[3017.5,-1460.,4.5],[3012.,-1460.],[3006.,-1460.],
		[3005.,-1460.],[2996.1,-1460.],[2996.1,-1464.],[2996.1,-1466.],[2996.1,-1470.,4.5],
		[3003.,-1470.,4.5],[3011.,-1470.,4.5]],
		{0:["trappe",3014.,-1480.,-.25],2:["palier_bas",3017.5,-1460.,-.219],
		8:["fenetre",3005.,-1471.,-.006],12:["refectoire",3010.,-1470.,.04]})
	await _promenade("mousses",420,[[-1328.,2939.],[-1332.,2938.],[-1338.,2937.6],
		[-1344.,2936.25],[-1348.3,2934.9,18.]],
		{0:["refuge",-1342.,2936.,.153],3:["mousse",-1353.,2934.,-.047]})
	await _promenade("noeud",418,[[3186.,1912.],[3192.,1907.],[3199.,1901.,23.7],[3204.,1897.,23.7]],
		{0:["tronc_creux",3208.,1893.,.166],2:["gemme",3208.,1893.,.125]})
	await _promenade("couchant",427,[[-4020.,1735.],[-4020.,1743.],[-4020.,1750.,9.3]],
		{2:["resine",-4020.,1758.,.214]})

func _cretes() -> void:
	var sentier:=[]
	for pt:Array in passages.plan.axe:
		if pt[1]<99.99 and pt[1]> -465.: sentier.append(pt)
	await _promenade("faille",430,sentier,{8:["faille",-2090.,0.,.256],
		17:["creux",-2040.,-180.,.106],24:["sortie_de_la_faille",-2070.,-189.,.136]})
	await _promenade("sources",431,[[-2057.,-165.,29.6],[-2057.,-154.],[-2066.,-155.],
		[-2056.,-154.],[-2040.,-170.],[-2026.,-170.],[-2028.,-191.],[-2036.,-195.,29.6]],
		{0:["filets",-2066.,-165.,-.114],2:["vasques",-2064.,-167.,-.058],
		5:["miroir",-2016.,-170.,-.072],7:["roches",-2034.,-204.,.028]})
	await _promenade("embruns",426,[[-3056.,572.],[-3061.,569.],[-3077.,565.],[-3080.,554.]],
		{2:["voile_blanc",-3080.,538.,.263],3:["sous_le_voile",-3080.,539.,.491]})

func _anse() -> void:
	await _promenade("colliers",432,[[-3155.,-2250.],[-3169.,-2250.]],
		{0:["collier_est",-3142.,-2250.,.042],1:["collier_ouest",-3155.,-2250.,.105]})
	var angle:float=passages.foret.rotation
	await _promenade("barques",438,[[645.,-2101.],[645.,-2098.],[629.,-2096.],[629.,-2108.]],
		{0:["vent",645.,-2103.,.247],2:["barques",629.,-2110.,.08],3:["moulin",645.,-2110.,.391]})
	_ok(passages.foret.ailes!=null and (passages.foret.brise==0. or passages.foret.rotation!=angle),"ailes")
	await _promenade("rive_du_lac",425,[[-2744.,1110.],[-2750.,1110.]],
		{0:["avirons",-2751.,1114.,-.215]})
	var voie:=[[3990.,-620.,17.2]]
	for j in 5:
		var x:=4002. if j%2==0 else 3990.
		var z:=-620. if j%2==0 else -623.8
		var m:=5.6*(j+1)+17.2
		var t:=x+2. if j%2==0 else x-2.
		voie.append([x,z,m])
		voie.append([t,z,m])
		if j<4:
			voie.append([t,-1243.8-z,m])
			voie.append([x,-1243.8-z,m])
	voie.append([4004.,-629.,45.2])
	voie.append([3992.,-630.2,45.2])
	await _promenade("belvedere",441,voie,
		{0:["pilots",4002.,-620.,.418],14:["escalier_sureau",4001.,-620.,.317],
		19:["sureau",-1420.,-3020.,-.109],20:["cimes",3644.,-1378.,-.151]})
