extends SceneTree
## Contrôles fonctionnels des plantations intégrées. Aucun réglage du joueur
## n'est consulté. Les passages à temps simulé ne mesurent pas le rendu.
const Paysage = preload("res://paysage.gd")
const Prefs = preload("res://preferences.gd")
const Flore = preload("res://plateau/flore.gd")
const Marche = preload("res://marche.gd")
const HETRE := Vector2(-173.61,340.15)
const SORBIER := Vector2(2998.2,-2613.55)
const SUD := Vector2(-165.,350.)
const TOUR := Vector2(2859.,-4276.)
const VERGER := Vector2(3382.,3629.)
const MARCHE := Vector3(0.,1.67,0.)
var total := 0
var echecs := PackedStringArray()
var lieu := Paysage.new()
var flore: Flore
var reprises_sol := 0

func _initialize() -> void:
	_controler.call_deferred()

func _verifier(valide: bool, nom: String) -> void:
	total+=1
	if not valide: echecs.append(nom)

func _sol(pos: Vector2) -> Vector3:
	var ici:=Vector3(pos.x,0.,pos.y)
	ici.y=lieu.altitude(ici)
	return ici

func _contact(position: Vector2=HETRE) -> bool:
	var pied:=_sol(position)
	var rayon:=PhysicsRayQueryParameters3D.create(pied+Vector3.UP*7.,pied+Vector3.UP*.1,2)
	var rencontre:=lieu.get_world_3d().direct_space_state.intersect_ray(rayon)
	return not rencontre.is_empty() and rencontre.collider.get_parent()==flore

func _compter(niveau: int,modele: String,position: Vector2=HETRE) -> int:
	# La tête du tampon contient les seules instances soumises au rendu.
	var n:=0
	for cle: Vector3i in flore.actifs:
		if cle.y!=niveau: continue
		var secteur: Flore.Parcelle=flore.actifs[cle]
		for relais in secteur.relais:
			if relais.sujet.multimesh.mesh!=flore.modeles[modele]: continue
			for i in range(0,relais.nombre*16,16):
				var t:=relais.lignes
				if position.distance_to(Vector2(t[i+3],t[i+11]))<.01: n+=1
	return n

func _utile(r: Dictionary,nom: String) -> void:
	_verifier(r.erreurs==0 and r.manques==0,nom+" · secteur manquant")
	_verifier(r.attente==0 and r.actifs>0,nom+" · file inachevée")
	_verifier(r.actifs==r.entrees-r.sorties,nom+" · restitutions")
	_verifier(r.appuis==9,nom+" · neuf cellules physiques autour du marcheur")

func _cimes(fl: Flore) -> void:
	# La géométrie lointaine se teste sur un seul lot déjà présent en
	# Équilibré. Aucune augmentation de portée du jeu ou du profil.
	for cle: Vector3i in fl.actifs:
		if cle.y!=Flore.CIME: continue
		var secteur: Flore.Parcelle=fl.actifs[cle]
		if not secteur.instances: continue
		var lot:=secteur.objets[0].multimesh
		var modele:=lot.mesh
		var empreinte:=lot.buffer
		_verifier(empreinte.size()==16*lot.instance_count,"Taille du tampon de cimes")
		var pas: float=fl.mailles[Flore.CIME]
		var centre:=Vector3((cle.x+.5)*pas,0.,(cle.z+.5)*pas)
		fl._changer_cimes(cle,secteur,centre+Vector3.UP*8800.,false)
		_verifier(secteur.eloignee and fl.cimes_horizon==secteur.instances,"Silhouette en vol lointain")
		_verifier(lot.mesh!=modele and lot.buffer==empreinte,"Matrices préservées à l'horizon")
		fl._changer_cimes(cle,secteur,centre+Vector3.RIGHT*2180.,false)
		_verifier(secteur.eloignee,"Marge de retour de la cime")
		fl._changer_cimes(cle,secteur,centre+Vector3.RIGHT*2100.,false)
		_verifier(not secteur.eloignee and fl.cimes_horizon==0,"Retour de la cime avant 2 km")
		_verifier(lot.mesh==modele and lot.buffer==empreinte,"Silhouette locale retrouvée")
		return
	_verifier(false,"Aucune cime pour le contrôle")

func _vol_disque(pied: Vector3,options: Dictionary) -> void:
	# Visibilité étendue manuellement, sans modifier la qualité Équilibré.
	var large:=options.duplicate()
	large.horizon=Flore.Portees.SANS_LIMITE
	flore.regler(large)
	var centre:=Vector3(Flore.CENTRE.x,3500.,Flore.CENTRE.y)
	var attendu:=0
	for i in Flore.Lecture.TRONCS:
		attendu+=int(flore.info.quantites[flore.info.noms[i]])
	flore.suivre(centre,pied,true)
	for i in 8000:
		flore.suivre(centre,pied)
		if flore.bilan().attente==0: break
		# En temps simulé, laisser aussi le fil de lecture avancer sur CPU.
		if i%4==0: OS.delay_msec(1)
		await process_frame
	_utile(flore.bilan(),"Disque entièrement chargé")
	var stable:=true
	var reprises:=0
	var couts:=PackedInt64Array()
	for i in 241:
		var vue:=centre+Vector3.RIGHT*(16.*(120-absi(120-i)))
		flore.suivre(vue,pied)
		couts.append(flore.cout_us)
		if flore.derniere_vue==vue: reprises+=1
		if flore.cimes_horizon!=attendu or flore.appuis.size()!=9: stable=false
		await process_frame
	_verifier(stable,"Toutes les cimes et les appuis du marcheur sont conservés")
	_verifier(reprises<24,"Réutilisation des mailles du disque")
	couts.sort()
	print("Disque · %d cimes, 241 poses, suivi médian %d µs, P95 %d µs."%[attendu,couts[120],couts[228]])
	var verticale:=pied+Vector3.UP*3500.
	flore.suivre(verticale,pied)
	_verifier(flore.derniere_vue==verticale,"Verticale du marcheur réévaluée")
	var eloignee:=verticale+Vector3.RIGHT*176.
	flore.suivre(eloignee,pied)
	_verifier(flore.derniere_vue==eloignee,"Réserve visuelle du marcheur rétablie")
	flore.suivre(eloignee,pied+Vector3.FORWARD*250.)
	_verifier(flore.ancre_retour==flore.pied_actuel,"Nouveau point de retour protégé en survol")
	var bas:=centre-Vector3.UP*2900.
	flore.suivre(bas,pied)
	_verifier(flore.derniere_vue==bas and flore.cimes_horizon<attendu,"Cimes intermédiaires à la descente")
	flore.regler(options)
	flore.suivre(pied+MARCHE,pied,true)
	_verifier(flore.cimes_horizon==0,"Retour du profil après le survol")

func _evenement(quoi: String,_d: Dictionary) -> void:
	if quoi=="reprise_sol": reprises_sol+=1

func _traverser(joueur: Marche,p: Vector3,direction: Vector3,longueur: float,nom: String) -> void:
	lieu.preparer_visite(p)
	joueur.position=p+Vector3.UP*.031
	joueur.pos_sure=joueur.position
	joueur.velocity=Vector3.ZERO
	reprises_sol=0
	var dt:=1./Engine.physics_ticks_per_second
	for i in 10:
		await physics_frame
		joueur.avancer(Vector3.ZERO,Marche.VITESSE,dt)
	var chocs:=joueur.nbr_collisions
	var hors:=0
	var pas:=0
	var distance:=0.
	var debut:=joueur.position
	while distance<longueur and pas<ceil(1.34*longueur/(Marche.VITESSE*dt)) and reprises_sol<4:
		await physics_frame
		joueur.avancer(direction,Marche.VITESSE,dt)
		flore.suivre(joueur.position+MARCHE,joueur.position)
		if not joueur.is_on_floor(): hors+=1
		pas+=1
		distance=direction.dot(joueur.position-debut)
	print("Tolbana · %s · %.3f m en %d pas, %d sans appui, %d chocs, %d reprises de sol."%
		[nom,distance,pas,hors,joueur.nbr_collisions-chocs,reprises_sol])
	_verifier(distance>=longueur,nom+" · franchissement incomplet")
	_verifier(hors==0,nom+" · appui perdu")
	_verifier(joueur.nbr_collisions==chocs,nom+" · collision")
	_verifier(reprises_sol==0,nom+" · reprise du sol")

func _vallon(options: Dictionary) -> void:
	# Franchir l'aplomb du tablier à pied et retrouver le chemin des deux porches.
	lieu.regler(options)
	var joueur:=Marche.new()
	root.add_child(joueur)
	joueur.installer(lieu,options,false)
	joueur.fait.connect(_evenement)
	await physics_frame
	await _traverser(joueur,_sol(Vector2(3074.,-3312.)),Vector3.BACK,22.,"sous le pont")
	await _traverser(joueur,_sol(Vector2(3050.,-3301.)),Vector3.RIGHT,48.,"sur le tablier")
	await _traverser(joueur,_sol(Vector2(3031.58,-3282.55)),Vector3.FORWARD,18.,"entre les pelouses")
	joueur.queue_free()
	await process_frame

func _rameaux(nom: String) -> Array:
	# Relire les codes après la compression Godot, comme dans relais_bouquet.
	# Un triangle à cheval sur deux seuils s'étirerait jusqu'au pied du sujet.
	var modele: Mesh=flore.modeles[nom]
	var donnees:=modele.surface_get_arrays(0)
	var uv: PackedVector2Array=donnees[Mesh.ARRAY_TEX_UV2]
	var index: PackedInt32Array=donnees[Mesh.ARRAY_INDEX]
	var codes:=PackedInt32Array()
	var groupes: Dictionary={}
	for point in uv:
		var code:=roundi((-2.-point.y)*256.) if point.y < -1.5 else -1
		codes.append(code)
		if code>=0: groupes[code]=true
	var dechires:=0
	for i in range(0,index.size(),3):
		var debut:=codes[index[i]]
		if codes[index[i+1]]!=debut or codes[index[i+2]]!=debut: dechires+=1
	_verifier(index.size()>0 and dechires==0,nom+" · triangles à cheval sur deux relais")
	var liste:=groupes.keys()
	liste.sort()
	return liste

func _col() -> void:
	var groupes:=_rameaux("Sorbier_Pres")
	_verifier(groupes==_rameaux("Sorbier_Moyen") and groupes.size()==29,
		"Sorbier · mêmes 29 bouquets après import des deux maillages")
	# Le regard passe devant le sorbier puis en vol vers la fourche.
	# Le marcheur garde le point de vue du moulin et les appuis voisins.
	var pied:=_sol(Vector2(3003.,-2620.))
	for distance: float in [8.,24.,100.,24.,8.]:
		var oeil:=_sol(SORBIER+Vector2(0.,distance))+MARCHE
		flore.suivre(oeil,pied,true)
		_utile(flore.bilan(),"Col à %.0f m"%distance)
		await physics_frame
		await physics_frame
		_verifier(_contact(SORBIER),"Cylindre du sorbier conservé")
		if distance<50.:
			var niveau:=Flore.ARBRE if distance<10. else Flore.BOIS
			var modele: String="Sorbier_"+Flore.NIVEAU[niveau]
			_verifier(_compter(niveau,modele,SORBIER)==1,modele+" · pied unique")
		else:
			var n:=0
			for cle: Vector3i in flore.actifs:
				if cle.y!=Flore.LOIN: continue
				var secteur: Flore.Parcelle=flore.actifs[cle]
				for objet in secteur.objets:
					if objet.multimesh.mesh==flore.modeles["Sorbier_Loin"]:
						n+=objet.multimesh.instance_count
			_verifier(n==1,"Sorbier_Loin · pied unique")

func _massifs() -> void:
	# La couronne appartient à 103 segments de la grille de 24 m. Vérifier la
	# présentation des plantations telle qu'elle est envoyée au MultiMesh.
	var lecture:=flore.table.lot()
	for x in range(111,126):
		for z in range(121,135):
			lecture.ajouter(Vector3i(x,Flore.SOL,z),1,true)
	lecture.lire()
	_verifier(lecture.erreur.is_empty(),"Relecture des plantations de la place")
	var bouquets:=0
	var traverses:=0
	var pierres:=0
	var marge:=INF
	for reponse: Array in lecture.reponse:
		var lots: Dictionary=reponse[1]
		for type: int in lots:
			var lignes: PackedFloat32Array=lots[type]
			if type==Flore.JARDIN:
				flore._parterre(lignes,true)
				for i in range(0,lignes.size(),16):
					pierres+=1
					traverses+=roundi(lignes[i+12]+lignes[i+13])
				continue
			if not flore.info.noms[type] in Flore.FLEURS_PLACE: continue
			if absf(Vector2(lignes[3],lignes[11]).distance_to(Flore.PLACE)-141.)>=5.67: continue
			flore._parterre(lignes,false)
			for i in range(0,lignes.size(),16):
				bouquets+=1
				var pied:=Vector2(lignes[i+3],lignes[i+11])-Flore.PLACE
				var a:=fposmod(pied.angle(),TAU)
				var arc:=floori(12.*a/TAU)
				var t:=(a-arc*TAU/12.-.08)/Flore.PAS_ARC
				var rang:=floori(t)
				var cle:=arc*16+rang
				var r:=pied.length()
				var d:=minf(r-134.88,147.12-r)
				if rang==0 or not flore.arcs_fleuris.has(cle-1):
					d=minf(d,(t-rang)*r*Flore.PAS_ARC-.293)
				if rang==15 or not flore.arcs_fleuris.has(cle+1):
					d=minf(d,(rang+1.-t)*r*Flore.PAS_ARC-.293)
				marge=minf(marge,d-.48*lignes[i+5])
	_verifier(pierres==103 and traverses==26,"Pierres de bout sur les seuls segments ouverts")
	_verifier(bouquets==35*pierres and marge>=0.,"Bouquets hors des dalles")
	print("Couronne · %d lits, %d traverses, %d bouquets · marge au bord %.3f m."%
			[pierres,traverses,bouquets,marge])

func _controler() -> void:
	if DisplayServer.get_name()!="headless":
		lieu.free()
		printerr("Lancer ce contrôle avec --headless")
		quit(2)
		return
	root.add_child(lieu)
	lieu.construire()
	lieu.set_process(false)
	flore=lieu.plateau.flore
	var pref:=Prefs.new(true)
	var pied:=_sol(SUD)
	var oeil:=pied+MARCHE
	var regard:=_sol(TOUR)+MARCHE
	var proche: Dictionary
	for i in 3:
		pref.qualite(i)
		flore.regler(pref.donnees)
		flore.suivre(oeil,pied,true)
		proche=flore.bilan()
		var nom: String=Prefs.NOMS[i]
		_utile(proche,nom)
		var formes: Dictionary={}
		for forme: String in flore.variantes.values(): formes[forme]=true
		_verifier(proche.modeles==2*(flore.info.noms.size()+Flore.FLEURS_PLACE.size())+33+3*formes.size(),nom+" · pépinière incomplète")
		_verifier(proche.octets_masque_brins==4096*4096,nom+" · masque des emprises")
		_verifier(_compter(Flore.ARBRE,"Hetre_Pres")==1,nom+" · hêtre de la lisière")
		_verifier(proche.troncs>0 and proche.rochers>0,nom+" · formes solides")
		await physics_frame
		await physics_frame
		_verifier(_contact(),nom+" · rencontre physique du hêtre de repère")
	_cimes(flore)
	var plan:=flore.plan(HETRE,Vector2(.031,.031))
	_verifier(plan.size()==1 and absf(plan[0].z-5.86)<.002,"Couronne de référence sur le plan")
	var carte:=flore.plan(VERGER,Vector2(116.,75.))
	_verifier(carte.size()>=10,"Lecture distante de l'est 7")
	_verifier(flore.bilan().entrees==proche.entrees,"Plan consulté sans charger le verger")
	flore.suivre(_sol(HETRE+Vector2(34.,0.))+MARCHE,pied,true)
	_verifier(_compter(Flore.BOIS,"Hetre_Moyen")==1,"Relais du même hêtre au deuxième niveau")
	flore.suivre(regard,pied,true)
	var distant:=flore.bilan()
	_utile(distant,"Vol vers la tour")
	_verifier(distant.troncs==proche.troncs and distant.rochers==proche.rochers,"Retour au sol protégé")
	await physics_frame
	await physics_frame
	_verifier(_contact(),"Hêtre maintenu loin du regard")
	flore.suivre(regard,regard-MARCHE,true)
	_utile(flore.bilan(),"Arrivée à la clairière")
	_verifier(not _contact(),"Ancien cylindre retiré dès l’arrivée à la clairière")
	await physics_frame
	await physics_frame
	_verifier(not _contact(),"Ancien cylindre retiré après le déplacement du marcheur")
	flore.suivre(oeil,pied,true)
	_verifier(_contact(),"Cylindre du hêtre actif au premier pas du retour")
	# 48 m de simulation sur le bord du chemin, puis 360 m en vol libre.
	# La géométrie est inspectée indépendamment du déplacement de la capsule.
	for k in 240:
		var t:=float(k)
		var actuel:=_sol(SUD+Vector2(-.094,.389)*minf(t,119.))
		var vue:=actuel+MARCHE
		if k>=120: vue+=Vector3(2.4,.613,1.8)*(t-119.)
		flore.suivre(vue,actuel)
		await physics_frame
	flore.suivre(oeil,pied,true)
	var retour:=flore.bilan()
	_utile(retour,"Retour au sud")
	for cle in ["instances","lots","actifs","octets","appuis","troncs","rochers","par_bande"]:
		_verifier(proche[cle]==retour[cle],"Écart au retour · "+cle)
	_verifier(retour.entrees>proche.entrees and retour.sorties>proche.sorties,"Libération en déplacement")
	if "--disque" in OS.get_cmdline_user_args():
		await _vol_disque(pied,pref.donnees)
		var apres:=flore.bilan()
		_utile(apres,"Retour après survol du disque")
		for cle in ["instances","lots","actifs","octets","appuis","troncs","rochers","par_bande"]:
			_verifier(proche[cle]==apres[cle],"Écart après survol du disque · "+cle)
	if "--vallon" in OS.get_cmdline_user_args(): await _vallon(pref.donnees)
	if "--col" in OS.get_cmdline_user_args(): await _col()
	if "--massifs" in OS.get_cmdline_user_args(): _massifs()
	print("Flore · %d vérifications, %d échecs, reprises de proximité %d, cellules au retour %d."%
		[total,echecs.size(),retour.rattrapages,retour.actifs])
	for cause in echecs: printerr(cause)
	quit(0 if echecs.is_empty() else 1)
