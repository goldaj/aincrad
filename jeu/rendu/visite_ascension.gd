extends "res://rendu/visite_passages.gd"
## Contrôles sur la capsule du visiteur. Les vues en pose restent distinctes des marches.
const Portees=preload("res://rendu/portees.gd")

func verifier(c:Node) -> void:
	controle=c
	jeu=c.jeu
	joueur=jeu.joueur
	passages=jeu.passages
	arbre=jeu.get_tree()
	joueur.fait.connect(_fait)
	album="--album" in c.args
	if "--ascension" in c.args:
		if "--labyrinthe" in c.args:
			if album: await _album_labyrinthe()
			elif "--annexes" in c.args: await _essai_branches(false)
			else: await _essai_labyrinthe()
		elif album: await _album_tour()
		elif "--raccords" in c.args: await _raccords()
		elif "--cadence" in c.args and controle.rendu: await _cadence()
		else: await _essai_tour()
	else:
		ident="urbus"
		controle._touche(KEY_M)
		jeu.interface.bouton_passages.pressed.emit()
		jeu.interface.choisir_passage("Urbus")
		_ok(jeu.interface.reperes.has(201) and jeu.interface.reperes.has(202),"carte")
		jeu.interface.reperes[201].pressed.emit()
		Engine.max_fps=0
		await _attendre(14)
		_ok(passages.site=="Urbus" and joueur.is_on_floor() and absf(joueur.position.y-32.)<.08 and cos(joueur.cap)<-.99,"vue_sud")
		if passages.site=="Urbus":
			if album: await _album_urbus()
			elif "--charge" in c.args: await _charge()
			else: await _route()
	var noeud:Node3D=passages.salle
	controle._touche(KEY_R)
	await _attendre(10)
	_ok(not passages.actif() and jeu.village.visible and joueur.position.distance_to(Vector3(2846,joueur.position.y,3148))<.2,"cite")
	_ok(passages.vallee==null and not is_instance_valid(noeud) and passages.banques.is_empty() and joueur.collision_mask==7,"liberation")
	joueur.fait.disconnect(_fait)
	if FileAccess.file_exists(passages.halte.chemin):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(passages.halte.chemin))

func _attendre_seuil() -> void:
	for i in 90:
		await arbre.physics_frame
		if passages.bascule<0 and passages.fondu<=0. and joueur.is_on_floor(): return
	_ok(false,"fin_transition")

func _memoire_001() -> bool:
	var monde:Node3D=jeu.village.plateau
	return monde.en_veille and monde.actives.is_empty() and monde.sols.is_empty() and monde.liquides.is_empty() and monde.flore.actifs.is_empty() and monde.flore.appuis.is_empty() and monde.bati.visibles.is_empty() and monde.bati.contacts.is_empty() and not jeu.village.logis.charge and jeu.village.logis.actifs.is_empty()

func _verifier_halte() -> void:
	var pose:Vector3=joueur.position
	var yaw:float=joueur.cap
	var tangage:float=joueur.tangage
	var etage:int=passages.niveau
	controle._touche(KEY_M)
	var ui:Control=jeu.interface
	if ui.enregistrer_halte.disabled:
		_ok(false,"bouton_halte")
		controle._touche(KEY_M)
		return
	ui.enregistrer_halte.pressed.emit()
	_ok(not ui.retour_halte.disabled and not passages.halte.lire().is_empty(),"ecriture")
	controle._touche(KEY_M)
	controle._touche(KEY_R)
	Engine.max_fps=0
	await _attendre(8)
	var plateau:Node3D=jeu.village.plateau
	_ok(not plateau.en_veille and not plateau.actives.is_empty() and not plateau.sols.is_empty() and joueur.is_on_floor(),"restauration_001")
	controle._touche(KEY_M)
	ui.bouton_passages.pressed.emit()
	ui.choisir_passage("Tour")
	ui.retour_halte.pressed.emit()
	Engine.max_fps=0
	await _attendre(15)
	_ok(passages.actif() and passages.niveau==etage and pose.distance_to(joueur.position)<.095 and absf(angle_difference(yaw,joueur.cap))<.003 and absf(tangage-joueur.tangage)<.003 and joueur.is_on_floor(),"reprise")

func _assises_colonnes() -> void:
	# La capsule parcourt l'axe central. Contrôler aussi les deux files
	# latérales dans les maillages réellement chargés après l'import glTF.
	for nom:String in ["Sanctuaire_tour20","Appuis_tour20"]:
		var mesh:Mesh=passages.banques.tour20[nom]
		var assises:=PackedFloat32Array()
		assises.resize(20)
		assises.fill(INF)
		for surface in mesh.get_surface_count():
			var points:PackedVector3Array=mesh.surface_get_arrays(surface)[Mesh.ARRAY_VERTEX]
			for q:Vector3 in points:
				if absf(absf(q.x)-6.71)>1.02: continue
				var i:=roundi((38.2-q.z)/9.94)
				if i<0 or i>9 or absf(q.z-38.2+9.94*i)>1.02: continue
				var k:=i+(10 if q.x>0. else 0)
				assises[k]=minf(assises[k],q.y)
		var valide:=true
		for k in 20:
			var sol:=1.8 if k%10==9 else 0.
			if absf(assises[k]-sol)>.025: valide=false
		if not valide: print(nom," pieds des colonnes ",assises)
		_ok(valide,"assises_"+nom)

func _parvis_nord() -> void:
	var origine:Vector3=passages.salle.position
	var station:Array=passages.plan.stations[7]
	_ok(Vector2(station[1],station[2]).is_equal_approx(Vector2(6.,-126.)),"repere_colonne")
	var haut:Vector3=passages.appui(origine+Vector3(station[1],12.,station[2]))
	_ok(haut.is_finite() and absf(haut.y-origine.y-9.67)<.3,"appui_colonne")
	var ecarts:=0
	# Axe et bords de la chaussée V1 de cinq mètres, et ligne de l’ancien socle ouest.
	for x in [-2.5,0.,2.5,-8.66]:
		for z in range(-138,-114):
			var pied:Vector3=passages.appui(origine+Vector3(x,12.,z))
			if not pied.is_finite() or absf(pied.y-origine.y-3.)>.14 or not joueur.accessible(pied):
				ecarts+=1
	_ok(ecarts==0,"chaussee_nord")
	_ok(passages.lieu(origine+Vector3(0.,3.,-126.))==station[0],"nom_colonne")

func _charge() -> void:
	# La vallée est déjà passée une fois par le menu. Trois réouvertures
	# sans le fondu, suivies du même déplacement entre la falaise et Urbus.
	for tour in 3:
		var ancien:Node3D=passages.salle
		passages.liberer()
		await _attendre(2)
		_ok(not is_instance_valid(ancien) and passages.banques.is_empty() and passages.sol_urbus==null,"decharge_"+str(tour))
		var debut:=Time.get_ticks_usec()
		passages.vers_urbus(201)
		var attente:=Time.get_ticks_usec()-debut
		var v=passages.vallee
		var prets:=0
		var utiles:=0
		for t:Array in v.couvert:
			for m:MultiMeshInstance3D in [t[2],t[3]]:
				if m and m.multimesh: prets+=1
				if m and m.visible and m.multimesh: utiles+=1
		for champ in v.champs:
			if champ.dessin.multimesh: prets+=1
			if champ.dessin.visible and champ.dessin.multimesh: utiles+=1
		var dt:=PackedFloat32Array()
		var depart:=Vector3(917.,1.7,-367.)
		var fin:=Vector3(0.,1.7,149.)
		for i in 200:
			var q:=depart.lerp(fin,i/199.)
			var instant:=Time.get_ticks_usec()
			v.suivre(q)
			dt.append(.001*(Time.get_ticks_usec()-instant))
		dt.sort()
		v.suivre(joueur.position-passages.salle.position)
		var echantillon:={"ouverture_ms":.001*attente,"lots":v.couvert.size(),"prets":prets,"visibles":utiles,
				"suivi_ms":dt[100],"p95_ms":dt[189],"pic_ms":dt[-1]}
		echantillon["etapes_ms"]=passages.entree_vallee_ms
		_ok(passages.sol_urbus!=null,"contacts_charges_"+str(tour))
		if passages.sol_urbus:
			var sol:Dictionary=passages.sol_urbus.bilan()
			echantillon["sol"]=sol
			_ok(sol.secteurs>0 and sol.triangles<sol.total*.25,"contacts_debut_"+str(tour))
		var cle:="ouverture_002_"+str(tour)
		print(cle," ",echantillon)
		controle.mesures[cle]=echantillon
		_ok(utiles>0 and prets>=utiles and _memoire_001(),cle)
		await _attendre(4)
	_portees_vallee()
	_equivalence()

func _pailles(v:RefCounted,lire_poses:bool) -> int:
	# La liste de référence suit l'ordre d'insertion des petites parcelles.
	# Lire les transformations rendues, y compris les groupes en lisière.
	var essais:=0
	for champ in v.champs:
		var image:MultiMesh=champ.dessin.multimesh
		var n:=0
		for morceau:Array in champ.parcelles:
			if not morceau[2]: continue
			for pose:Transform3D in morceau[1]:
				if not image or n>=image.instance_count: return -1
				if lire_poses and not pose.is_equal_approx(image.get_instance_transform(n)): return -1
				n+=1
		if (n>0)!=champ.dessin.visible: return -1
		if image and (n!=image.instance_count or image.mesh!=champ.modele): return -1
		essais+=n
	return essais

func _equivalence() -> void:
	# Référence indépendante : recalculer tous les seuils à chaque pas
	# et comparer les lots réellement préparés, y compris au demi-tour.
	var v=passages.vallee
	var origine:=Vector3(917.,32.,-403.)
	var derniere:=Vector3.INF
	var actifs:=PackedByteArray()
	actifs.resize(v.couvert.size())
	var erreurs:=0
	var examens:=0
	var brins:=0
	# Le serveur factice renvoie une identité à la lecture des poses.
	# Contrôler alors les effectifs et le modèle. Le rendu relit chaque axe.
	var lire_poses:=DisplayServer.get_name()!="headless"
	var opt:Dictionary=jeu.profil.donnees.duplicate()
	for profil in [350.,750.,1800.,float(Portees.SANS_LIMITE)]:
		opt.horizon=profil
		opt.detail=120 if profil==750. else Portees.SELON_PROFIL
		v.regler(passages,opt)
		derniere=v.vue
		for i in actifs.size(): actifs[i]=int(v.couvert[i][2].visible)
		var seuils:=[v.portee,v.herbes,v.detail,v.lianes]
		for i in 97:
			var u:=float(48-abs(i-48))/48.
			var q:=origine.lerp(Vector3(-376.,4.7,81.),u)
			q+=Vector3(13.*sin(.26*i),42.*sin(.296*i),13.*cos(.28*i))
			if i==11 or i==68: q=derniere+Vector3(1.,0.,.3)
			if i==24: q=Vector3(17.,4.,398.)
			if i==39: q=Vector3(-830.,-2.,1130.)
			if i==81: q=Vector3(-1210.,11.,427.)
			v.suivre(q)
			if derniere.distance_squared_to(q)>=16.: derniere=q
			for j in actifs.size():
				var t:Array=v.couvert[j]
				var d:=derniere.distance_to(derniere.clamp(t[0],t[1]))
				var seuil:float=seuils[t[4]]
				if actifs[j]: seuil+=7.
				var pres:bool=d<=v.portee and d<=seuil
				var loin:bool=d<=v.portee and not pres
				actifs[j]=int(pres)
				var juste:bool=t[2].visible==pres
				if not t[5].is_empty(): juste=juste and (t[2].multimesh!=null)==pres
				if t[3]: juste=juste and t[3].visible==loin and (t[3].multimesh!=null)==loin
				if t[6]: juste=juste and t[7][2]==loin
				if not juste: erreurs+=1
				examens+=1
			if i in [0,11,24,39,40,47,68,81,96]:
				var nb:=_pailles(v,lire_poses)
				if nb<0: erreurs+=1
				else: brins+=nb
	_ok(brins>0,"transformations_paille" if lire_poses else "effectifs_paille")
	controle.mesures["relais_002"]={"examens":examens,"erreurs":erreurs,"pailles":brins,"poses_lues":lire_poses,"champs":v.champs.size()}
	print("relais_002 ",controle.mesures["relais_002"])
	_ok(erreurs==0 and examens>0,"equivalence_relais")
	passages.regler()

func _portees_vallee() -> void:
	# Sondage en lecture seule du profil. Vérifier les deux représentations
	# dans la même image de physique, sans enregistrer le réglage temporaire.
	var opt:Dictionary=jeu.profil.donnees.duplicate()
	var v=passages.vallee
	var origine:=Vector3(0.,4.7,14.)
	var loin:=0
	var proches:=0
	var juste:=true
	opt.horizon=1800
	opt.detail=Portees.SELON_PROFIL
	opt.qualite=2
	v.regler(passages,opt)
	v.suivre(origine)
	for t:Array in v.couvert:
		if not t[3] and not t[6]: continue
		var distant:bool=t[7][2] if t[6] else t[3].visible
		var distance:=origine.distance_to(origine.clamp(t[0],t[1]))
		var seuil:float=[v.portee,v.herbes,v.detail,v.lianes][t[4]]
		if distance<seuil and not t[2].visible: juste=false
		if distance>seuil+7. and t[2].visible: juste=false
		# L'extrémité du vallon peut être au-delà des 1 800 m.
		if distant!=(distance<=v.portee and not t[2].visible): juste=false
		if t[2].visible: proches+=1
		elif distant: loin+=1
	_ok(juste and loin>0 and proches>0,"relais_des_plantations")
	opt.horizon=Portees.SANS_LIMITE
	opt.detail=Portees.JUSQU_AU_BOUT
	opt.qualite=Portees.MAXIMUM
	v.regler(passages,opt)
	var plein:=true
	for t:Array in v.couvert:
		if not t[2].visible or (t[3] and t[3].visible) or (t[6] and t[7][2]): plein=false
	_ok(plein,"portee_max")
	passages.regler()

func _raccords() -> void:
	# Sondages distincts de la marche. Les branches vont jusqu'au bord
	# des volées, dont l'axe est essayé séparément à la montée et au retour.
	jeu._repere(42)
	Engine.max_fps=0
	for n in range(2,21):
		ident="sondes_%02d"%n
		if passages.actif(): passages.liberer(true)
		passages.entrer(42,n)
		await _attendre(9)
		if passages.niveau!=n:
			_ok(false,"niveau")
			return
		var d:Dictionary=passages.plan
		if n==20: _assises_colonnes()
		var nb:=0
		var ecarts:=0
		var fin:Array=d.axe[-3]
		for chemin:Array in d.annexes:
			for i in range(1,chemin.size()):
				var a:=Vector3(chemin[i-1][0],0.,chemin[i-1][1])
				var b:=Vector3(chemin[i][0],0.,chemin[i][1])
				var compte:=ceili(a.distance_to(b)/1.37)
				for k in compte+1:
					var q:=a.lerp(b,float(k)/compte)
					if n<20 and q.distance_to(Vector3(fin[0],0.,fin[1]))<7.5: continue
					nb+=1
					var pied:Vector3=passages.appui(passages.salle.position+q+Vector3.UP*.716)
					if not pied.is_finite() or not joueur.accessible(pied) or absf(pied.y-passages.salle.position.y)>.184:
						if ecarts<2: print(ident," appui ",q," sol ",pied)
						ecarts+=1
		print(ident," ",nb," points, écarts ",ecarts)
		controle.mesures[ident]={"points":nb,"ecarts":ecarts,"branches":d.annexes.size()}
		_ok(ecarts==0 and _memoire_001(),"annexes")
		if n==13:
			var t:Array=d.stations[1]
			joueur.placer(passages.salle.position+Vector3(t[1],.077,t[2]),1.231,-.217,true)
			await _attendre(9)
			await _verifier_halte()
	for i in 2:
		ident="urbus_%d"%i
		jeu._repere(202 if i==0 else 201)
		Engine.max_fps=0
		await _attendre(12)
		_ok(passages.vallee!=null and _memoire_001(),"vallee")
		if i==0:
			_parvis_nord()
			_portees_vallee()
			_regard(Vector3.LEFT,.126)
			await _verifier_halte()
		jeu._repere(201)
		Engine.max_fps=0
		await _attendre(8)
		controle._touche(KEY_E)
		await _attendre_seuil()
		_ok(passages.niveau==20 and not passages.vallee and passages.banques.has("tour20") and not passages.banques.has("vallee"),"retour")
		print(ident," sommet ",joueur.position," contact ",joueur.is_on_floor()," action ",passages.trouver()," fondu ",passages.fondu)
		controle._pad(JOY_BUTTON_B)
		await _attendre_seuil()
		print(ident," retour ",passages.site," terrain 001 au repos ",_memoire_001())
		_ok(passages.vallee!=null and not passages.banques.has("tour20") and _memoire_001(),"aller")

	# Revenir au restaurant avec ses vrais contacts, puis suspendre aussi
	# les maisons si on reprend la visite du 002 depuis le village.
	ident="horunka"
	jeu._repere(2)
	Engine.max_fps=0
	await _attendre(10)
	var logis:RefCounted=jeu.village.logis
	_ok(not passages.actif() and logis.actifs.has("restaurant") and joueur.is_on_floor(),"retour")
	jeu._repere(201)
	Engine.max_fps=0
	await _attendre(10)
	_ok(_memoire_001() and passages.vallee!=null and joueur.is_on_floor(),"suspension")
	jeu._repere(2)
	Engine.max_fps=0
	await _attendre(10)
	_ok(logis.actifs.has("restaurant") and logis.actifs.restaurant.physique and joueur.is_on_floor(),"reouverture")

func _cadence() -> void:
	# Petites sections sans compilation ni temps de chargement dans la mesure.
	# Mesurer sur le temps observé, indépendamment du pas physique.
	jeu._repere(42)
	Engine.max_fps=0
	for d:Array in [
		[4,"jardin",Vector3(0.,0.,5.42),Vector3.FORWARD],
		[20,"nef",Vector3(0.,0.,18.),Vector3.FORWARD],
		[0,"falaise",Vector3(910.,0.,-356.),Vector3.FORWARD],
		[0,"marche",Vector3(0.,0.,94.),Vector3.FORWARD],
		[0,"place",Vector3(-1.,3.,15.),Vector3.FORWARD],
	]:
		if d[0]!=passages.niveau or not passages.actif():
			if passages.actif(): passages.liberer()
			if d[0]==0: passages.vers_urbus(201)
			else: passages.entrer(42,d[0])
		ident="cadence_"+d[1]
		var p:Vector3=d[2]
		if d[0]==4:
			var station:Array=passages.plan.stations[1]
			p+=Vector3(station[1],0.,station[2])
		joueur.placer(passages.salle.position+p+Vector3.UP*.067,0.,.252 if d[1]=="falaise" else .049,true)
		await _chronometrer(d[3])

func _chronometrer(dir:Vector3) -> void:
	await controle._images(22)
	var a:=Time.get_ticks_usec()
	var dt:=PackedFloat32Array()
	var appels:=0
	var triangles:=0
	var depart:float=joueur.distance
	var collisions:int=joueur.nbr_collisions
	jeu.commande_test=dir*.472
	while dt.size()<144 and joueur.distance-depart<5.24:
		await arbre.process_frame
		var b:=Time.get_ticks_usec()
		dt.append((b-a)*.001)
		a=b
		appels+=int(Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))
		triangles+=int(Performance.get_monitor(Performance.RENDER_TOTAL_PRIMITIVES_IN_FRAME))
	jeu.commande_test=Vector3.ZERO
	dt.sort()
	var n:=dt.size()
	var echantillon:={"images":n,"distance":joueur.distance-depart,"appels":roundi(float(appels)/n),
		"primitives":roundi(float(triangles)/n),"mediane_ms":dt[n/2],"p95_ms":dt[ceili(.95*n)-1],
		"qualite":jeu.profil.donnees.qualite,"echelle":jeu.profil.donnees.echelle}
	controle.mesures[ident]=echantillon
	print(ident," ",echantillon)
	_ok(joueur.distance-depart>.5 and joueur.nbr_collisions==collisions and joueur.is_on_floor(),"avance")

func _angle(nom:String,q:Vector3,cible:Vector3,angle:float) -> void:
	var pose:Vector3=passages.salle.position+q+Vector3.UP*.068
	joueur.placer(pose,atan2(q.x-cible.x,q.z-cible.z),angle,true)
	await _attendre(8)
	if nom.begins_with("lab_") or nom.begins_with("sombre_") or nom.begins_with("granit_"):
		_ok(joueur.is_on_floor() and joueur.position.distance_to(pose)<.19 and joueur.accessible(joueur.position),"pose_"+nom)
	await controle._photo("tour_"+nom)

func _album_tour() -> void:
	jeu._repere(42)
	Engine.max_fps=0
	jeu.interface.hide()
	for n in range(1,21):
		if "--sommet" in controle.args and n<20: continue
		passages.liberer(true)
		passages.entrer(42,n)
		await _attendre(6)
		var d:Dictionary=passages.plan
		if n==20: break
		if n>1:
			var a:Array=d.stations[1]
			var t:=Vector3(a[1],0.,a[2])
			var signe:=1 if n%4<2 else -1
			var q:=t+Vector3(0.,0.,-signe*3.93)
			await _angle("halte_%02d"%n,q,t+Vector3(signe*1.78,0.,signe*3.5),-.052)
		if n in [2,6,9,13,16,19]:
			var a:Array=d.axe[1]
			var b:Array=d.axe[2]
			var p:=Vector3(a[0],0.,a[1])
			var cible:=Vector3(b[0],0.,b[1])
			await _angle("galerie_%02d"%n,p.lerp(cible,.24),cible,.054)
		if n in [4,8,11,13,16,19]:
			for nom:String in d.motifs:
				if not nom.begins_with("Plafond"): continue
				var t:Array=d.motifs[nom][0]
				var axe:=Vector3(-sin(t[3]),0.,cos(t[3]))
				var baie:=Vector3(t[0],t[1],t[2])
				await _angle("voute_%02d"%n,baie-axe*3.921,baie,.289)
				break
		if n in [1,2,7,14,19]:
			var c:Array=d.axe[-1]
			var b:Array=d.axe[-5] if n>1 else d.axe[-3]
			var t:=Vector3(c[0],0.,c[1])
			var u:=(Vector3(b[0],0.,b[1])-t).normalized()
			await _angle("escalier_%02d"%n,t+u*13.8,t,.318)
		if n==7:
			jeu.interface.show()
			jeu.interface.hud.depuis=0.
			jeu.interface.hud.temps=0.
			controle._touche(KEY_TAB)
			await controle._photo("tour_mini")
			controle._touche(KEY_M)
			await controle._photo("tour_plan")
			controle._touche(KEY_M)
			controle._touche(KEY_TAB)
			Engine.max_fps=0
			jeu.interface.hide()
	for t:Array in [
		["battants",0.,0.,51.,0.,33.,.144],
		["nef",0.,0.,37.,0.,-27.,.09],
		["plafond",.63,0.,20.,5.,8.,.682],
		["piliers",2.56,0.,22.84,7.36,9.7,.215],
		["incrustation",2.07,0.,-3.52,-.65,-9.,-.63],
		["axe",0.,0.,-6.,0.,-40.,-.215],
		["trone",.21,0.,-32.,0.,-49.,.156],
		["chaire",-2.24,1.8,-42.2,0.,-48.,.293],
		["marqueterie",3.41,1.8,-42.1,-.38,-17.,-.168],
		["derriere",2.84,1.8,-51.87,0.,-57.,.02],
		["colimacon",0.,1.8,-64.7,1.9,-69.,.25],
		["vis",3.17,3.15,-70.,1.41,-73.,.245],
		["sortie",.49,12.6,-66.8,0.,-71.,-.03],
	]:
		await _angle(t[0],Vector3(t[1],t[2],t[3]),Vector3(t[4],0.,t[5]),t[6])
	jeu.interface.show()
	controle._touche(KEY_M)
	await controle._photo("tour_plan20")
	controle._touche(KEY_M)
	Engine.max_fps=0

func _essai_branches(sombre:bool) -> void:
	# La rotonde de montée relie les branches par le sol, autour de la volée.
	# La ligne d'axe de la V1 se termine au centre de l'escalier.
	jeu._repere(42)
	Engine.max_fps=0
	for n in range(1,21):
		ident="branches_%03d_%02d"%[3 if sombre else 2,n]
		if passages.actif(): passages.liberer(true)
		passages.entrer(435 if sombre else 222,n)
		await _attendre(11)
		var d:Dictionary=passages.plan
		if passages.plateau()!=(3 if sombre else 2) or passages.niveau!=n:
			_ok(false,"volume")
			return
		var centre:=Vector2.ZERO
		var axe:=Vector2.ZERO
		if n<20:
			var vol:Array=d.escaliers[0]
			centre=Vector2(vol[0],vol[1])
			axe=Vector2(vol[2],vol[3])
		var essais:=0
		var erreurs:=0
		var detours:=0
		for k in d.annexes.size():
			var points:Array[Vector2]=[]
			for a:Array in d.annexes[k]: points.append(Vector2(a[0],a[1]))
			if n<20 and (points.front()==centre or points.back()==centre):
				if points.front()==centre: points.reverse()
				points.pop_back()
				var lateral:=Vector2(-axe.y,axe.x)
				if (points.back()-centre).dot(lateral)<0.: lateral=-lateral
				if (points.back()-centre).dot(axe)>10.:
					points.append(centre+axe*5.926)
					points.append(centre+axe*5.926+lateral*3.054)
				points.append(centre+lateral*3.054)
				points.append(centre-axe*6.28+lateral*3.054)
				points.append(centre-axe*6.28)
				detours+=1
			for i in points.size()-1:
				var count:=ceili(points[i].distance_to(points[i+1])/.585)
				for j in count+1:
					var v:=points[i].lerp(points[i+1],float(j)/count)
					var but:Vector3=passages.salle.position+Vector3(v.x,0.,v.y)
					var sol:Vector3=passages.appui(but+Vector3.UP*.708)
					essais+=1
					if not sol.is_finite() or absf(sol.y-but.y)>.117 or not joueur.accessible(sol):
						if erreurs<4: print(ident," annexe ",k," but ",v," appui ",sol-passages.salle.position)
						erreurs+=1
		controle.mesures[ident]={"sondes":essais,"defauts":erreurs,"detours":detours,"branches":d.annexes.size()}
		print(ident," ",controle.mesures[ident])
		_ok(essais>0 and erreurs==0,"libres")

func _album_labyrinthe() -> void:
	ident="album_labyrinthe"
	jeu._repere(42)
	Engine.max_fps=0
	jeu.interface.hide()
	for n in range(1,21):
		if "--sommet" in controle.args and n<20: continue
		passages.liberer(true)
		passages.entrer(222,n)
		await _attendre(10)
		var d:Dictionary=passages.plan
		_ok(passages.tour_002() and passages.niveau==n and passages.banques.size()==3,"plan_%02d"%n)
		if not passages.tour_002(): return
		if n==1:
			await _angle("lab_entree",Vector3(-72.6,0.,-96.8),Vector3(-54.,0.,-72.),.049)
			await _angle("lab_coude",Vector3(-60.,0.,-80.),Vector3(-54.,0.,-72.),.042)
			await _angle("lab_retour",Vector3(-54.,0.,-72.),Vector3(-75.,0.,-100.),.02)
		if n<20:
			var station:Array=d.stations[1]
			var q:=Vector3(station[1],0.,station[2])
			var travee:Array=d.axe[d.axe.size()-4]
			var pied:=Vector3(travee[0],0.,travee[1])
			var vue:=Vector3(d.haut[0],0.,d.haut[1])
			var recul:Vector3=(pied-vue).normalized()
			await _angle("lab_repos_%02d"%n,q+Vector3(-1.1,0.,3.91),q+Vector3(1.,0.,-1.),.094)
			await _angle("lab_montee_%02d"%n,pied+recul*3.,vue,.337)
			if n in [1,3,6,9,13,16,19]:
				await _angle("lab_inverse_%02d"%n,vue+Vector3.UP*4.6,pied,-.288)
		else:
			for t:Array in [
				["vantaux",-43.8,0.,-58.4,0.,0.,.128],
				["vasque",-39.46,0.,-39.64,-40.11,-44.,.137],
				["vantail",-35.63,0.,-43.34,-41.,-49.,.126],
				["crosse",-24.43,0.,-50.12,-20.,-62.,.382],
				["decale_g",-30.8,0.,-36.9,-39.6,-52.8,.141],
				["decale_d",-26.8,0.,-39.9,-39.6,-52.8,.141],
				["apres_porte",-28.8,0.,-38.4,-39.6,-52.8,.141],
				["arene",-22.,0.,-27.,0.,0.,.081],
				["frise",-31.,0.,-30.,-11.,-54.,.26],
				["marqueterie",8.,0.,-12.,0.,0.,-.127],
				["couronnement",0.,0.,0.,-18.,-24.,.51],
				["entree_vue_centre",0.,0.,0.,-39.6,-52.8,.075],
				["vers_escalier",0.,0.,-48.,0.,-66.,.106],
				["galerie",.12,0.,-89.,0.,-116.,.029],
				["depart_racines",0.,0.,-116.,17.,-114.,.116],
				["porte_racines",-5.,12.51,-115.892,1.67,-116.,.173],
				["bois_noueux",-1.1,12.58,-116.,1.67,-116.,.349],
				["ecorce",-2.5,12.56,-117.13,1.67,-116.,.252],
				["charniere",-2.5,12.56,-114.87,1.67,-116.,.252],
				["vers_arene",0.,12.6,-116.,-21.,-113.8,.037],
				["repos",25.,0.,87.,80.,48.,.116]]:
				await _angle("lab_"+t[0],Vector3(t[1],t[2],t[3]),Vector3(t[4],0.,t[5]),t[6])
			for i in [78,150,222]:
				await _angle("lab_quart_%d"%i,Vector3(d.axe[i][0],d.cotes[i],d.axe[i][1]),Vector3(d.axe[i+8][0],0.,d.axe[i+8][1]),.101)
			await _angle("lab_seuil",Vector3(0.,12.6,-116.),Vector3(1.7,0.,-116.),.248)
		if n in [1,3,20]:
			jeu.interface.show()
			controle._touche(KEY_TAB)
			await _attendre(5)
			await controle._photo("tour_lab_mini_%02d"%n)
			controle._touche(KEY_TAB)
			controle._touche(KEY_M)
			await _attendre(7)
			_ok(jeu.interface.carte.plan.nom==d.nom and jeu.interface.reperes.has(222),"carte_%d"%n)
			await controle._photo("tour_lab_plan_%02d"%n)
			controle._touche(KEY_M)
			Engine.max_fps=0
			jeu.interface.hide()
			await _attendre(5)
	jeu.interface.show()

func _essai_labyrinthe() -> void:
	var debut:=1
	for arg in controle.args:
		if arg.begins_with("--depuis="): debut=clampi(arg.get_slice("=",1).to_int(),1,20)
	ident="labyrinthe"
	if debut==1:
		jeu._repere(222)
		Engine.max_fps=0
		await _attendre(17)
		var parvis:Node3D=passages.salle
		var but:Vector3=parvis.position+Vector3(2247.4,0.,8123.2)
		for point:Array in passages.plan.pistes.corne.slice(-8):
			if not await _suivre(parvis.position+Vector3(point[0],point[2],point[1])):
				_ok(false,"approche")
				return
		_ok(await _suivre(but) and passages.trouver()==passages.PARVIS,"devant")
		var ici:Vector3=joueur.position
		controle._touche(KEY_E)
		await _attendre_seuil()
		_ok(passages.tour_002() and passages.niveau==1 and passages.vallee==null and _memoire_001() and joueur.position.distance_to(ici)<.139 and not is_instance_valid(parvis),"vestibule")
	else:
		jeu._repere(42)
		passages.entrer(222,debut)
		Engine.max_fps=0
		await _attendre(15)
	await _niveaux(debut,false)

func _niveaux(debut:int,sombre:bool,granit:=false,secteur:Script=null) -> void:
	var parvis:int=passages.entree
	var propre:bool=passages.tour_propre()
	var tour:Dictionary=passages.TOURS.get(parvis,{})
	var prefixe:String=tour.serie if propre else ("sombre" if sombre else "lab")
	var dernier:int=passages.nombre_niveaux()
	var rang:int=passages.plateau()
	for sens in [1,-1]:
		var liste:=range(debut,dernier+1) if sens==1 else range(dernier,debut-1,-1)
		for n:int in liste:
			ident="%s_%02d_%s"%[prefixe,n,"aller" if sens>0 else "retour"]
			var cle:="%s%02d"%[prefixe,n]
			var attendues:=[cle,prefixe+"_parures"] if propre else [cle,"motifs","parures"]
			var valide:bool=passages.entree==parvis and passages.niveau==n and passages.banques.has_all(attendues) and passages.banques.size()==attendues.size() and _memoire_001()
			_ok(valide,"niveau")
			if not valide:
				print("Banques ",passages.banques.keys()," au ",passages.niveau)
				return
			var ancien:Node3D=passages.salle
			var d:Dictionary=passages.plan
			if n in [1,9,dernier] or (granit and n in [10,18]):
				controle._touche(KEY_TAB)
				await controle._images(3)
				_ok(jeu.interface.mini.galerie.plan.nom==d.nom,"mini")
				controle._touche(KEY_TAB)
				controle._touche(KEY_M)
				_ok(jeu.interface.carte.plan.nom==d.nom and jeu.interface.reperes.has(parvis),"carte")
				controle._touche(KEY_M)
				Engine.max_fps=0
			var depart:float=joueur.distance
			var chocs:int=joueur.nbr_collisions
			max_pas=0.
			perdus=0
			rattrapages=0
			var ecart:=0.
			for i in range(1,d.axe.size()):
				var j:int=i if sens>0 else d.axe.size()-1-i
				var t:Array=d.axe[j]
				var q:=ancien.position+Vector3(t[0],d.cotes[j],t[1])
				# Dans les hélices, viser le point à un centimètre pour ne
				# pas raccourcir la courbe au passage des nez de marche.
				if not await _suivre(q,.011 if d.has("spirale") and d.has("centre_plateau") else .052):
					_ok(false,"arret_%d"%j)
					return
				ecart=maxf(ecart,absf(joueur.position.y-q.y))
				if album and propre and secteur!=null and n in [1,3,dernier-1,dernier]:
					# Conserver l’œil du joueur qui suit les marches dans les deux sens.
					if i==maxi(1,int(d.axe.size()*.46)) or (sens>0 and i==1):
						await controle._images(3)
						await controle._photo("%s_%03d"%[ident,j])
				if sombre and n==20 and j in [int(d.depart_spirale),int(d.depart_spirale)+48,int(d.depart_spirale)+96,d.axe.size()-1]:
					_ok(absf(joueur.position.y-q.y)<.109,"spirale_%d"%j)
					controle._touche(KEY_M)
					var etape:=4 if j==d.axe.size()-1 else 3
					_ok(jeu.interface.carte.accent==etape and passages.lieu(joueur.position)==d.stations[etape][0],"orientation_%d"%j)
					controle._touche(KEY_M)
					Engine.max_fps=0
				elif granit and n==20 and j in [4,20,36,52,68,84]:
					_ok(absf(joueur.position.y-q.y)<.109,"spirale_%d"%j)
					controle._touche(KEY_M)
					var attendu:=4 if j==84 else 3
					_ok(jeu.interface.carte.accent==attendu and passages.lieu(joueur.position)==d.stations[attendu][0],"orientation_%d"%j)
					controle._touche(KEY_M)
					Engine.max_fps=0
				elif not sombre and not propre and n==20 and j in [6,78,150,222,294]:
					_ok(absf(joueur.position.y-q.y)<.109,"spirale_%d"%j)
					controle._touche(KEY_M)
					var attendu:=3+int((j-6)/72.)
					_ok(jeu.interface.carte.accent==attendu and passages.lieu(joueur.position)==d.stations[attendu][0],"orientation_%d"%j)
					controle._touche(KEY_M)
					Engine.max_fps=0
			var m:={"distance":joueur.distance-depart,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages,"ecart":ecart}
			controle.mesures[ident]=m
			print(ident," ",m)
			var distance_ok:bool=m.distance>=d.longueur*.98
			if propre:
				# Marche.distance cumule les déplacements XZ. La longueur de
				# l'itinéraire en 3D inclut aussi le dénivelé du colimaçon.
				var au_sol:=0.
				for k in range(1,d.axe.size()):
					var a:Array=d.axe[k-1]
					var b:Array=d.axe[k]
					au_sol+=Vector2(b[0]-a[0],b[1]-a[1]).length()
				m["trace_xz"]=au_sol
				distance_ok=absf(m.distance-au_sol)<au_sol*.003
			_ok(distance_ok and m.chocs==0 and rattrapages==0 and max_pas<.112 and perdus<10 and ecart<.126,"marche")
			if sens>0 and n==dernier and propre:
				var sommet:float=d.centre[1]+d.cotes[-1]
				_ok(passages.trouver()==tour.fin and absf(joueur.position.y-sommet)<.1,"sommet")
				if "--continu" not in controle.args:
					await _verifier_halte()
					_ok(passages.plateau()==rang and passages.halte.lire().get("lieu","")=="%03d.tour"%rang,"halte_haute")
				continue
			if sens>0 and n==20 and sombre:
				_ok(passages.trouver()==passages.BARQUE and absf(joueur.position.y-100.)<.1,"haut")
				await _franchir_barque()
				if not passages.tour_003(): return
				if "--continu" in controle.args: continue
				await _verifier_halte()
				_ok(passages.tour_003() and passages.halte.lire().lieu=="003.tour","halte_haute")
				continue
			if sens>0 and n==20:
				_ok(passages.trouver()==passages.RACINES and absf(joueur.position.y-100.)<.1,"haut")
				await _franchir_racines()
				if not passages.tour_002(): return
				if "--continu" in controle.args: continue
				await _verifier_halte()
				_ok(passages.tour_002() and passages.halte.lire().lieu=="002.tour","halte_haute")
				continue
			if n==debut and sens<0 and debut>1: return
			var prevu:int=passages.MONTEE if sens>0 else passages.DESCENTE
			if passages.trouver()!=prevu:
				_ok(false,"palier")
				return
			var ici:Vector3=joueur.position
			if sens<0 and n==1: controle._pad(JOY_BUTTON_B)
			else: controle._touche(KEY_E)
			await _attendre_seuil()
			if secteur and n==1 and sens<0:
				_ok(passages.plateau()==rang and passages.niveau==0 and not is_instance_valid(ancien) and not passages.banques.has(cle) and not passages.banques.has(prefixe+"_parures") and _memoire_001(),"retour")
				if passages.niveau!=0 or not passages.plan.has("poses"): return
				var cible:Vector3=secteur.position(passages.plan,parvis)
				_ok(joueur.position.distance_to(cible)<.13 and joueur.is_on_floor() and passages._indication(passages.trouver()).is_empty(),"sortie")
				return
			if granit and n==1 and sens<0:
				_ok(passages.canaux!=null and not is_instance_valid(ancien) and not passages.banques.has("granit01") and not passages.banques.has("granit_parures") and _memoire_001(),"retour")
				if not passages.canaux: return
				var cible:Vector3=passages.Rovia.position(passages.plan,passages.Rovia.PARVIS)
				_ok(joueur.position.distance_to(cible)<.13 and joueur.is_on_floor() and passages._indication(passages.trouver()).is_empty(),"sortie")
				return
			if sombre and n==1 and sens<0:
				_ok(passages.foret!=null and not is_instance_valid(ancien) and not passages.banques.has("sombre01") and _memoire_001(),"retour")
				_ok(joueur.position.distance_to(Vector3(-1090,14,-4029))<.13 and joueur.is_on_floor() and passages._indication(passages.trouver()).is_empty(),"sortie")
				return
			_ok(not is_instance_valid(ancien) and joueur.position.distance_to(ici)<.154 and joueur.is_on_floor(),"aplomb")
			if n==1 and sens<0:
				_ok(passages.vallee!=null and passages.site=="Urbus" and not passages.banques.has("lab01") and _memoire_001(),"retour")
				if not await _suivre(passages.salle.position+Vector3(2245.,0.,8120.)): _ok(false,"sortie")

func _franchir_barque() -> void:
	var precedent:Node3D=passages.salle
	var position:Vector3=joueur.position
	_regard(Vector3.FORWARD,.08)
	_ok(not passages._indication(passages.trouver()).is_empty(),"invitation_004")
	controle._touche(KEY_E)
	await _attendre_seuil()
	_ok(passages.canaux!=null and passages.niveau==0 and passages.site=="Rovia" and joueur.is_on_floor(),"borne_004")
	if not passages.canaux: return
	_ok(not is_instance_valid(precedent) and _memoire_001() and not passages.banques.has("sombre20"),"liberation_003")
	_ok(joueur.position.distance_to(passages.Rovia.PORTE+Vector3.BACK*2.59)<.18 and cos(joueur.cap)<-.91,"depart_004")
	_ok(passages._indication(passages.trouver()).is_empty(),"face_sentier")
	if "--continu" in controle.args:
		if not await _traverser_plateau(4): return
	precedent=passages.salle
	_regard(Vector3.FORWARD,-.08)
	_ok(passages.trouver()==passages.DESCENTE and not passages._indication(passages.DESCENTE).is_empty(),"invitation_003")
	controle._pad(JOY_BUTTON_B)
	await _attendre_seuil()
	_ok(not is_instance_valid(precedent) and passages.canaux==null and passages.niveau==20 and passages.tour_003() and joueur.position.distance_to(position)<.16 and joueur.is_on_floor(),"retour_003")

func _franchir_racines() -> void:
	var precedent:Node3D=passages.salle
	var position:Vector3=joueur.position
	controle._touche(KEY_E)
	await _attendre_seuil()
	_ok(passages.foret!=null and passages.niveau==0 and passages.site=="Zumfut" and joueur.is_on_floor(),"borne_003")
	if not passages.foret: return
	_ok(not is_instance_valid(precedent) and _memoire_001() and not passages.banques.has("lab20"),"liberation_002")
	var seuil:Vector3=passages.Zumfut.PORTE
	_ok(joueur.position.distance_to(seuil+Vector3.FORWARD*2.4)<.18 and cos(joueur.cap)>.91,"depart_003")
	_ok(passages._indication(passages.trouver()).is_empty(),"face_chemin")
	if "--continu" in controle.args:
		if not await _traverser_plateau(3): return
	precedent=passages.salle
	_regard(Vector3.BACK,-.08)
	_ok(passages.trouver()==passages.DESCENTE and not passages._indication(passages.DESCENTE).is_empty(),"invitation_002")
	controle._pad(JOY_BUTTON_B)
	await _attendre_seuil()
	_ok(not is_instance_valid(precedent) and passages.foret==null and passages.niveau==20 and passages.tour_002() and joueur.position.distance_to(position)<.16 and joueur.is_on_floor(),"retour_002")

func _essai_tour() -> void:
	var debut:=1
	for arg in controle.args:
		if arg.begins_with("--depuis="): debut=clampi(arg.get_slice("=",1).to_int(),1,20)
	if debut==1:
		if not await _seuil(42): return
	else:
		jeu._repere(42)
		passages.entrer(42,debut)
		Engine.max_fps=0
		await _attendre(14)
	for sens in [1,-1]:
		var liste:=range(debut,21) if sens==1 else range(20,debut-1,-1)
		for numero:int in liste:
			ident="tour_%02d_%s"%[numero,"aller" if sens>0 else "retour"]
			if passages.niveau!=numero:
				_ok(false,"erreur_de_niveau")
				return
			var ancien:Node3D=passages.salle
			var d:Dictionary=passages.plan
			var parcours:Array=d.axe.duplicate()
			if sens<0: parcours.reverse()
			var chocs:int=joueur.nbr_collisions
			var depart:float=joueur.distance
			max_pas=0.
			perdus=0
			rattrapages=0
			if numero in [2,13,20]:
				controle._touche(KEY_TAB)
				await controle._images(3)
				_ok(jeu.interface.mini.galerie.plan.get("numero",1)==numero,"mini")
				controle._touche(KEY_TAB)
				controle._touche(KEY_M)
				_ok(jeu.interface.carte.plan.get("numero",1)==numero,"carte")
				controle._touche(KEY_M)
				Engine.max_fps=0
			for i in range(1,parcours.size()):
				var t:Array=parcours[i]
				var q:=ancien.position+Vector3(t[0],0.,t[1])
				if not await _suivre(q):
					_ok(false,"marche_"+str(i))
					return
			var distance:float=joueur.distance-depart
			controle.mesures[ident+"_marche"]={"distance":distance,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages}
			print(ident," ",controle.mesures[ident+"_marche"]," à ",joueur.position)
			_ok(distance>=float(d.longueur)*.98 and chocs==joueur.nbr_collisions and rattrapages==0 and max_pas<.112 and perdus<10,"trajet")
			var prevu:int=passages.MONTEE if sens>0 else (passages.DESCENTE if numero>1 else 42)
			if passages.trouver()!=prevu:
				_ok(false,"aucun_palier")
				return
			var position:Vector3=joueur.position
			controle._touche(KEY_E)
			await _attendre_seuil()
			_ok(not is_instance_valid(ancien),"liberation")
			if numero==20 and sens>0:
				_ok(passages.vallee!=null and absf(joueur.position.y-32.)<.08 and cos(joueur.cap)<-.99,"vue_sud")
				_ok(_memoire_001(),"liberation_secteurs")
				var precedent:=ident
				ident="urbus"
				await _route()
				if not passages.vallee: return
				ident=precedent
				_ok(passages.trouver()==passages.DESCENTE,"battant")
				controle._pad(JOY_BUTTON_B)
				await _attendre_seuil()
				_ok(joueur.position.distance_to(position)<.128 and passages.niveau==20 and not passages.vallee,"retour_sommet")
			elif numero==1 and sens<0:
				_ok(not passages.actif() and joueur.collision_mask==7,"retour_001")
			else:
				_ok(joueur.position.distance_to(position)<.151 and joueur.is_on_floor(),"aplomb")

func _toitures() -> void:
	# Sondages à mi-pente depuis le ciel. La pente de certaines maisons
	# interdit la pose par G, tester la géométrie indépendamment de ce choix.
	var total:=0
	var ecarts:=0
	var pire:=0.
	var poses:=0
	var centre:Vector3=passages.salle.position
	for nom:String in passages.plan.motifs:
		if not nom.begins_with("Maison") and not nom.begins_with("Echoppe"): continue
		var i:=int(nom.right(1))
		var h:=6.15+.21*(i%4)
		var toit:=2.64+.32*(i%3)
		var pente:=(toit+.365)/5.57
		for t:Array in passages.plan.motifs[nom]:
			var u:=Vector3(cos(t[3]),0.,sin(t[3]))
			for s in [-1,1]:
				total+=1
				var p:Vector3=centre+Vector3(t[0],t[1],t[2])+u*(s*1.41*t[4])
				var niveau:float=p.y+t[5]*(h+toit+.152-1.41*pente+.1205*sqrt(1.+pente*pente))
				var rayon:=PhysicsRayQueryParameters3D.create(p+Vector3.UP*18.,p,passages.COUCHE)
				var trouve:Dictionary=passages.sonder(rayon)
				if trouve.is_empty():
					ecarts+=1
					continue
				var erreur:=absf(trouve.position.y-niveau)
				pire=maxf(pire,erreur)
				if erreur>.06: ecarts+=1
				if trouve.normal.y>=.75: poses+=1
	controle.mesures["toits"]={"rampants":total,"ecart_m":pire,"ecarts":ecarts,"pente_admise":poses}
	print("Toitures ",controle.mesures["toits"])
	_ok(total>220 and ecarts==0,"rampants")
	var libres:=0
	for x in [-2.49,2.49]:
		var depart:=centre+Vector3(x,4.27,1.3)
		var rayon:=PhysicsRayQueryParameters3D.create(depart,depart-Vector3.BACK*2.6,passages.COUCHE)
		if passages.sonder(rayon).is_empty(): libres+=1
	_ok(libres==2,"arche_cinq_metres")

func _cloches() -> void:
	var v=passages.vallee
	var audio:bool=v.cloches.size()==2
	if audio:
		for i in 2:
			var source:AudioStreamPlayer3D=v.cloches[i]
			var t:Array=passages.plan.cloches[i]
			audio=audio and source.stream!=null and source.stream==jeu.son.cloche.stream
			audio=audio and source.get_parent()==passages.salle and source.position.distance_to(Vector3(t[0],t[1],t[2]))<.01
	_ok(audio,"sources_cloches")
	if not audio: return
	var opt:Dictionary=jeu.profil.donnees.duplicate()
	opt.soir=0.
	v.regler(passages,opt)
	var proche:=Vector3(67.7,3.67,26.74)
	v._clochers(proche,1000)
	_ok(v.attente<0 and not v.sonnee,"jour_calme")
	opt.soir=1.
	v.regler(passages,opt)
	v._clochers(Vector3(917.,32.,-403.),3000)
	_ok(v.attente<0 and not v.sonnee,"hors_ville")
	v._clochers(proche,8000)
	v._clochers(proche,9649)
	_ok(not v.sonnee and v.attente>0,"avant_sonnerie")
	v._clochers(proche,9650)
	_ok(v.sonnee and v.cloches[0].playing and not v.cloches[1].playing,"premier_clocher")
	v._clochers(proche,12749)
	_ok(not v.cloches[1].playing and v.reponse>=0,"delai_cloches")
	v._clochers(proche,12750)
	_ok(v.reponse<0 and v.cloches[1].playing,"second_clocher")
	for source in v.cloches: source.stop()
	v._clochers(proche,42000)
	_ok(v.sonnee and not v.cloches[0].playing and not v.cloches[1].playing,"une_seule_fois")
	opt.soir=0.
	v.regler(passages,opt)
	_ok(not v.sonnee and v.reponse<0 and v.attente<0,"retour_jour")
	passages.regler()

func _poser_sur_toit() -> void:
	var pose:Array=passages.plan.motifs.Maison3[0]
	var u:=Vector3(cos(pose[3]),0.,sin(pose[3]))
	var q:Vector3=passages.salle.position+Vector3(pose[0],pose[1]+18.,pose[2])+u*(1.41*pose[4])
	# Le rayon central touche le rampant, mais la capsule y chevauche
	# la lucarne. En aval du même faîtage, le second essai reste dégagé.
	var lucarne:Vector3=passages.appui(q)
	_ok(lucarne.is_finite() and not joueur.accessible(lucarne),"reserve_lucarne")
	q+=u.cross(Vector3.UP)*(2.18*pose[6])
	var sol:Vector3=passages.appui(q)
	var cible_libre:bool=sol.is_finite() and joueur.accessible(sol)
	controle._touche(KEY_F)
	await _attendre(4)
	joueur.mobile.global_position=q
	await _attendre(3)
	controle._touche(KEY_G)
	await _attendre(15)
	print("Toit ouest ",{"appui":sol,"libre":cible_libre,"vol":joueur.libre,"sol":joueur.is_on_floor(),"pied":joueur.position})
	_ok(sol.is_finite() and not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(sol)<.141,"pose_toiture_ouest")
	if joueur.libre: controle._touche(KEY_F)

func _route() -> void:
	if "--continu" in controle.args:
		await _traverser_plateau(2)
		return
	_parvis_nord()
	_toitures()
	_cloches()
	if "--urbus" in controle.args and "--toits" in controle.args:
		await _poser_sur_toit()
		return
	max_pas=0.
	perdus=0
	rattrapages=0
	var depart:float=joueur.distance
	var chocs:int=joueur.nbr_collisions
	var d:Dictionary=passages.plan
	for sens in 2:
		var marche:=0.
		var axe:Array=d.axe
		for i in range(axe.size()):
			var j:=i if not sens else axe.size()-1-i
			var t:Array=axe[j]
			var q:Vector3=passages.salle.position+Vector3(t[0],d.cotes[j],t[1])
			if not await _suivre(q):
				_ok(false,"appui_"+str(j))
				return
			marche=maxf(marche,absf(q.y-joueur.position.y))
			if i in [27,130,241]: print(ident," ",sens," point ",j," ",joueur.position)
			if not sens and i==26:
				controle._touche(KEY_F)
				await _attendre(4)
				controle._touche(KEY_F)
				await _attendre(8)
				_ok(not joueur.libre and joueur.position.distance_to(q)<.19,"retour_sol")
		_ok(marche<.36,"ecart_sol_"+str(sens))
		print(ident," écart au profil ",marche)
		if not sens: _ok(joueur.position.distance_to(Vector3(-1000,3,-3950))<.125,"arche")
	var distance:float=joueur.distance-depart
	controle.mesures["urbus_marche"]={"distance":distance,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages}
	print("Urbus ",controle.mesures.urbus_marche)
	_ok(distance>d.longueur*1.98 and joueur.nbr_collisions==chocs and rattrapages==0 and max_pas<.11 and perdus<10,"aller_retour")
	# L'ascension repart à pied du battant. La visite indépendante de
	# la ville se termine, elle, sur la pente de la toiture ouest.
	if "--urbus" in controle.args: await _poser_sur_toit()

const VUES_002=[
	["seuil",915.31,32,-403,942,-403,-.233],
	["taureau",917.,32,-401.53,915,-406,.253],
	["lacets",935,24,-398,908,-365,-.32],
	["falaise",910,0,-353,925,-403,.42],
	["arches",925,0,-365.46,922,-391,.561],
	["repos",914.92,16,-389.58,933,-383,.067],
	["passage",1.3,0,158.73,0.,146.,.383],
	["retour",0.,0,137.16,0.,147.,.326],
	["champ",567.,3.,-102.,0.,0.,.079],
	["lisiere",21.,1.,211.,0.,139.,.133],
	["prairie",490,2.4,-73,427,-52,-.072],
	["mesa",127,1.4,177,-8,146,.118],
	["approche",0,0,175,0,134,.172],
	["sud",0,0,139,0,45,.11],
	["marche",1,0,88,-8,80,-.03],
	["degres",0,0,49,0,0,.129],
	["arche",0,3,14,0,0,.112],
	["temple",11,3,5,39,0,.276],
	["vitrail",24.2,3,7.44,33.2,.3,.49],
	["flanc",50.3,3,15.,39.,6.,.337],
	["rose",-3.3,19.,14.,0.,1.,-.92],
	["emaux",3.744,3,4.35,1.66,0.,.616],
	["verger",-15.98,3,16.9,-22.,12.,.205],
	["etal",-4.01,0,89.46,-8.01,88.64,-.083],
	["herbes",1.24,0.,167.,5.,159.,-.164],
	["passerelles",-9,3,-13,4,0,1.03],
	["venelle",-55,3,-42,-62,-46,.074],
	["patisserie",-52.,3,-46.,-58.,-46.,.116],
	["comptoir",-55.33,3,-47.6,-58.,-46.,-.073],
	["charrette",-1.26,0,71.9,-6.66,66.94,-.056],
	["colonne",-2.29,3,-116.6,6.,-126.,.156],
	["colonne_retour",-.4,3,-136.8,6.,-126.,.156],
	["quartier",-29.71,3,-6.,-38.,-20.,.189],
	["auberge",65.,3,17.,70.,35.,.122],
	["terrasse",67.7,2.,26.74,70.1,30.5,.126],
	["fenetre",73.19,2.,27.56,67.1,30.4,.046],
	["pomme",-5.49,0.,89.51,-8.,88.36,-.188],
	["gateau",-56.23,3.,-46.91,-57.45,-46.68,-.316],
	["arcades",0.,3.,-17.41,4.,19.,.157],
	["haut_pont",-.14,40.,.15,-41.,-127.,-.27],
	["haut_est",22.91,40.,-34.165,30.,0.,-.521],
	["porche_sud",0.,0.,163.,0.,148.,.288],
	["contre_allee",0.,0.,140.,0.,32.,.025],
	["vitrail_haut",21.,3.,-4.,35.,-6.,.703],
	["nord",0.,3.,-105.,0.,-145.,.123],
	["seuil_ouest",-154.,3.,.91,-142.,.2,.36],
	["seuil_est",136.,3.,-.98,150.,0.,.31],
	["toits",-11.53,40,-32,-53,-141,-.38],
]

func _album_urbus() -> void:
	jeu.interface.hide()
	var centre:Vector3=passages.salle.position
	for pose:Array in VUES_002:
		var q:=centre+Vector3(pose[1],pose[2]+.066,pose[3])
		joueur.placer(q,atan2(pose[1]-pose[4],pose[3]-pose[5]),pose[6],true)
		await _attendre(9)
		await controle._photo("urbus_"+pose[0])
		if pose[0] in ["auberge","degres","arche","champ","pomme","terrasse"]:
			controle._touche(KEY_F6)
			await _attendre(8)
			await controle._photo("urbus_soir_"+pose[0])
			controle._touche(KEY_F6)
			await _attendre(4)
		if pose[0]=="sud":
			jeu.interface.show()
			jeu.interface.hud.depuis=0.
			jeu.interface.hud.temps=0.
			controle._touche(KEY_TAB)
			await controle._photo("urbus_mini")
			controle._touche(KEY_M)
			await controle._photo("urbus_plan")
			jeu.interface.carte.cadrer()
			await controle._photo("urbus_vallee")
			controle._touche(KEY_M)
			controle._touche(KEY_TAB)
			Engine.max_fps=0
			jeu.interface.hide()
	jeu.interface.show()

func _traverser_plateau(numero:int) -> bool:
	# La provenance reste le dernier niveau de la tour précédente. Une fois
	# entré, aucune nouvelle pose, halte, carte de voyage ni remise à zéro.
	var ancien_ident:=ident
	var sombre:=numero==3
	var granit:=numero==4
	var foret:Node3D=passages.salle
	var d:Dictionary=passages.plan
	var trajet:=PackedVector3Array()
	for i in d.axe.size():
		var a:Array=d.axe[i]
		trajet.append(foret.position+Vector3(a[0],0.,a[1]))
	if not sombre and not granit:
		# L'arche d'Urbus est au fond de la rue du marché. Revenir à la
		# porte sud pour prendre la piste des pâtures vers le défilé.
		var croisee:=trajet.find(foret.position+Vector3(0.,0.,150.))
		_ok(croisee>=0,"porte_sud")
		if croisee<0: return false
		for i in range(trajet.size()-2,croisee-1,-1):
			trajet.append(trajet[i])
		for piste in ["croix","ravin","pont","creux","liaison","bassin","defile","paves","taran","t-est","corne"]:
			var points:Array=d.pistes[piste]
			var debut:Vector3=foret.position+Vector3(points[0][0],0.,points[0][1])
			_ok(trajet[-1].distance_to(debut)<.03,"raccord_"+piste)
			for j in range(1,points.size()):
				trajet.append(foret.position+Vector3(points[j][0],0.,points[j][1]))
		trajet.append(foret.position+Vector3(2247.4,0.,8123.2))
	for sens in 2:
		ident="continu_%03d_%s"%[numero,"aller" if sens==0 else "retour"]
		var chocs:int=joueur.nbr_collisions
		var distance:float=joueur.distance
		max_pas=0.
		perdus=0
		rattrapages=0
		for i in range(1,trajet.size()):
			var j:=i if sens==0 else trajet.size()-1-i
			if not await _suivre(trajet[j]):
				_ok(false,"interruption_%d"%j)
				return false
			if i%500==0: print(ident," ",i," / ",trajet.size())
		var m:={"distance":joueur.distance-distance,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages}
		print(ident," ",m)
		controle.mesures[ident]=m
		_ok(m.distance>12000. and m.chocs==0 and max_pas<.112 and perdus<10 and rattrapages==0 and _memoire_001(),"marche")
		if sens==1: break
		var porte:int=passages.TOUR_GRANIT if granit else (passages.TOUR_SOMBRE if sombre else passages.PARVIS)
		_ok(passages.trouver()==porte and not passages._indication(porte).is_empty(),"seuil")
		if passages.trouver()!=porte: return false
		controle._touche(KEY_E)
		await _attendre_seuil()
		_ok(not is_instance_valid(foret) and passages.plateau()==numero and passages.niveau==1 and _memoire_001(),"entree")
		if passages.niveau!=1: return false
		await _niveaux(1,sombre,granit)
		if passages.niveau!=0 or passages.plateau()!=numero:
			_ok(false,"retour_parvis")
			return false
	ident=ancien_ident
	return true
