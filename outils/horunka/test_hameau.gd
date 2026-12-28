extends SceneTree
## Horunka doit libérer le décor et les obstacles quand la vue et le pied
## s’éloignent, puis reprendre la promenade dès l’image du retour.
const Paysage=preload("res://paysage.gd")
const Prefs=preload("res://preferences.gd")
const Marche=preload("res://marche.gd")
const Immersion=preload("res://immersion.gd")
const LOIN=Vector3(4965.,41.,1960.)
const PIED=Vector3(-1.,2.141,5.)
var total:=0
var echecs:=PackedStringArray()
var s:Paysage
var p:=Prefs.new(true)

func _initialize() -> void:
	_verification.call_deferred()

func _ok(verifie: bool, test: String) -> void:
	total+=1
	if not verifie: echecs.append(test)

func _coup(pied:Vector3, masque:int) -> Dictionary:
	var requete:=PhysicsRayQueryParameters3D.create(pied+Vector3.UP*30.,pied+Vector3.DOWN*30.,masque)
	return s.get_world_3d().direct_space_state.intersect_ray(requete)

func _sol() -> bool:
	for position in [PIED,Vector3(131.25,0.,139.77),Vector3(-159.962,0.,81.73)]:
		var impact:=_coup(position,1)
		if impact.is_empty() or absf(impact.position.y-s.altitude(position))>.002: return false
	return true

func _tronc() -> bool:
	var a:=s.couvert.solides
	return not _coup(Vector3(a[0],a[1],a[2]),2).is_empty()

func _mur() -> bool:
	var requete:=PhysicsShapeQueryParameters3D.new()
	var capsule:=CapsuleShape3D.new()
	capsule.height=1.8
	capsule.radius=.23
	requete.shape=capsule
	requete.transform=Transform3D(Basis.IDENTITY,Vector3(-1.,3.,-13.))
	requete.collision_mask=2
	return not s.get_world_3d().direct_space_state.intersect_shape(requete,1).is_empty()

func _empreinte() -> Array:
	var pieces:=0
	var familles:={}
	for groupe in s.atelier.groupes:
		var cle:String=groupe.get_meta("famille")
		var n:=groupe.multimesh.instance_count
		pieces+=n
		familles[cle]=int(familles.get(cle,0))+n
	var formes:=0
	for corps in s.get_children():
		if corps is StaticBody3D: formes+=corps.get_shape_owners().size()
	return [s.get_node("Village").find_children("*","MeshInstance3D",true,false).size(),
		s.terroir.patchs.size(),s.terroir.variantes.size(),s.objets_limites.size(),formes,
		s.atelier.groupes.size(),pieces,s.atelier.get_child_count(),s.frondaison.arbres_place.size(),
		s.prairie.herbe.get_child_count(),s.prairie.cultures.get_child_count(),
		s.ambiance.lanternes.size(),s.ambiance.eau.get_child_count(),s.ambiance.balcons.size(),familles]

func _retirer(pied: Vector3=LOIN) -> int:
	var pic:=0
	for k in 120:
		s.hameau.suivre(LOIN,pied)
		pic=maxi(pic,s.hameau.cout_us)
		if s.hameau.etape==s.hameau.ABSENT and s.hameau.physique==s.hameau.VIDE: break
	return pic

func _absent() -> bool:
	return not s.has_node("Village") and not s.has_node("Terroir") and not s.has_node("Marche") \
		and not s.has_node("Bati") and not s.has_node("Perrons") and s.couvert.souches.is_empty() \
		and s.atelier.groupes.is_empty() and s.atelier.get_child_count()==0 and s.terroir.patchs.is_empty() \
		and s.objets_limites.is_empty() and s.frondaison.arbres_place.is_empty() \
		and s.prairie.herbe.get_child_count()==0 and s.prairie.cultures.get_child_count()==0 \
		and s.ambiance.lanternes.is_empty() and s.ambiance.eau.get_child_count()==0 \
		and s.ambiance.balcons.size()==4 and s.foyer==null

func _stick(xr: Immersion, direction: Vector2) -> void:
	xr._naviguer(Vector2.ZERO)
	xr._naviguer(direction)

func _voyages() -> void:
	var j:=Marche.new()
	var xr:=Immersion.new()
	root.add_child(j)
	root.add_child(xr)
	j.installer(s,p.donnees,true)
	j.libre=true
	j.mobile.global_position=Vector3(2834.,40000.,-218.)
	j.ecran(1./60.,Vector3.ZERO)
	_ok(j.mobile.far>45000. and j.camera.far==32768.,"La limite du vol extérieur ne déplace pas celle du marcheur")
	j.mobile.global_position=j.position
	j.ecran(1./60.,Vector3.ZERO)
	_ok(j.mobile.far==32768.,"Restauration du plan lointain au retour")
	j.libre=false
	xr.creer(j,p.donnees,null,true)
	xr.initialise=true
	xr.centrer()
	var hauteur:=xr.casque.position.y
	var debut:=j.position
	xr._action("ax_button",xr.gauche)
	_stick(xr,Vector2(0.,1.))
	_stick(xr,Vector2(0.,1.))
	xr._action("ax_button",xr.droite)
	_ok(xr.destinations and xr.texte.text.contains(Marche.REGIONS[0][0]),"Accès à l’ensemble du plateau en casque")
	var atteints:={}
	for i in Marche.REGIONS.size():
		var groupe:Array=Marche.REGIONS[i]
		var correct:bool=xr.region==i and xr.texte.text.contains(groupe[0])
		for k in groupe[1].size():
			var repere:int=groupe[1][k]
			atteints[repere]=true
			if xr.ligne!=k or not xr.texte.text.contains("›    "+xr._nom_repere(repere)+"    ‹"): correct=false
			_stick(xr,Vector2(0.,-1.))
		_ok(correct and xr.ligne==0,"Boucle des destinations "+str(groupe[0]))
		_stick(xr,Vector2.RIGHT)
	_ok(atteints.size()==Marche.POINTS.size() and xr.region==0,"Toutes les étapes du plan accessibles au stick")
	xr._action("by_button",xr.droite)
	_ok(xr.en_menu and not xr.destinations and j.position==debut,"B revient au menu sans changer de lieu")
	xr._action("ax_button",xr.droite)
	_stick(xr,Vector2.LEFT)
	_stick(xr,Vector2(0.,1.))
	var repere:int=Marche.REGIONS[-1][1][-1]
	var attendu:Array=Marche.POINTS[repere]
	xr._action("ax_button",xr.droite)
	xr.physique(1./90.)
	_ok(xr.voyage==repere and j.position==debut,"Position maintenue en attendant le voile")
	xr.afficher(1./90.)
	_ok(xr.voile.visible and xr.voile.material_override.albedo_color.a==1. and j.position==debut,"Voile opaque avant la préparation du lieu")
	xr.physique(1./90.)
	var arrivee:=Vector2(j.position.x,j.position.z)
	_ok(not xr.en_menu and xr.voyage<0 and arrivee.distance_to(Vector2(attendu[1],attendu[2]))<.002 and xr.cligne>.1,"Arrivée à la dernière étape du plan sous le voile")
	_ok(absf(xr.casque.position.y-hauteur)<.0001 and Vector2(xr.casque.global_position.x,xr.casque.global_position.z).distance_to(arrivee)<.001,"Hauteur et centrage à l’arrivée")
	_retirer()
	_ok(_absent(),"Village retiré pendant le voyage en casque")
	xr.menu(true)
	for k in 3: _stick(xr,Vector2(0.,1.))
	xr._action("ax_button",xr.droite)
	xr.afficher(1./90.)
	xr.physique(1./90.)
	_ok(j.position.distance_to(debut)<.002 and j.accessible(j.position) and not s.hameau.bilan().physique and xr.sauts==2,"Raccourci direct vers la place et ses obstacles")
	xr.afficher(.5)
	_ok(not xr.voile.visible and xr.instruction.text.contains("Cité du Départ"),"Fin du voile et nom du lieu")
	# Deux sols sur une même verticale. Dès la levée du voile, le pied doit
	# être sur le jardin, avec son appui physique et la place pour la capsule.
	for i in Marche.POINTS.size():
		var etape:Array=Marche.POINTS[i]
		if etape.size()<6: continue
		xr.menu(true)
		xr._voyager(i)
		xr.afficher(1./90.)
		xr.physique(1./90.)
		var jardin:=Vector3(etape[1],etape[5],etape[2])
		var impact:=_coup(j.position,1)
		_ok(j.position.distance_to(jardin+Vector3.UP*.041)<.002 and j.accessible(j.position)
			and not impact.is_empty() and impact.position.distance_to(jardin)<.002,
			"Appui immédiat en réalité virtuelle sur "+str(etape[0]))
	xr.free()
	j.free()

func _vol_exterieur() -> void:
	# Le point de retour reste à la place du village. Examiner la première
	# image stabilisée de chaque vue après lecture des lots asynchrones.
	s.preparer_visite(PIED)
	var depart:=[]
	var sol:=s.plateau.sols.duplicate()
	for vue:Vector3 in [Vector3(2834.,8900.,101.),Vector3(2834.,18499.,101.),
		Vector3(2834.,18501.,101.),Vector3(2834.,40000.,101.),
		Vector3(43000.,240.,0.),Vector3(43000.,-120.,0.),
		Vector3(-47000.,40000.,-36000.),Vector3(2834.,8900.,101.)]:
		var b:Dictionary
		var c:Dictionary
		var images:=0
		var limite_ms:=Time.get_ticks_msec()+60000
		var stable:=false
		while Time.get_ticks_msec()<limite_ms:
			s.plateau.suivre(vue,PIED)
			s.couvert.suivre(vue,1./60.)
			s.hameau.suivre(vue,PIED)
			images+=1
			await process_frame
			b=s.plateau.bilan()
			c=s.couvert.bilan()
			stable=b.Flore.attente+b.Bati.en_attente+b.Bati.en_lecture+b.Ouvrages.attentes+b.Dalhari.attentes+b.Tables.attentes+c.attente==0
			if stable: break
			# Le temps simulé n'est pas le temps de lecture sur disque.
			if images%8==0: OS.delay_msec(1)
		var constate:=[b.relief,b.rives,b.Flore.par_bande[3],b.Bati.lointains,b.Ouvrages.ouvrages,
			b.Dalle.pans,b.Dalhari.corniches,c.par_bande[2],b.Tables.visibles,b.Tables.chutes,b.Tables.bosquets]
		if depart.is_empty(): depart=constate
		print({"vue":vue,"images":images,"effectifs":constate})
		_ok(stable and constate==depart and not constate.has(0),"Couverture de la vue %s"%vue)
		_ok(b.erreurs+b.Flore.erreurs+b.Bati.erreurs+b.Ouvrages.erreurs+b.Dalhari.erreurs+b.Tables.erreurs+c.erreurs==0,"Aucune erreur de secteur %s"%vue)
		_ok(b.Dalle.sous_face==(vue.y<0.),"Bon côté de la sous-face %s"%vue)
		_ok(s.plateau.marcheur==PIED and s.plateau.sols==sol and _sol() and _mur() and _tronc(),"Point de retour et obstacles %s"%vue)
	s.preparer_visite(PIED)
	_ok(_sol() and _mur() and _tronc(),"Retour à pied après vol extérieur")
	var j:=Marche.new()
	root.add_child(j)
	j.installer(s,p.donnees,false,0)
	var origine:=j.global_position
	j.basculer()
	for vue:Vector3 in [Vector3(43000.,240.,0.),Vector3(4080.,40000.,-560.)]:
		j.mobile.global_position=vue
		j.attente_pose=true
		j.ecran(1./60.,Vector3.ZERO)
		_ok(j.libre and j.global_position==origine and _mur() and _tronc(),"Pose refusée hors plateau ou au milieu du lac %s"%vue)
	j.mobile.global_position=Vector3(origine.x,40000.,origine.z)
	j.attente_pose=true
	j.ecran(1./60.,Vector3.ZERO)
	_ok(not j.libre and j.global_position.distance_to(origine)<.01 and j.accessible(j.position) and _sol() and _mur() and _tronc(),"Pose sur la place depuis 40 km de hauteur")
	j.free()

func _verification() -> void:
	if DisplayServer.get_name()!="headless":
		printerr("Utiliser --headless pour ce test.")
		quit(2)
		return
	s=Paysage.new()
	root.add_child(s)
	s.construire()
	s.regler(p.donnees)
	# Piloter la vue et le pied à part. Les chronos ci-dessous n'incluent ni
	# les régions voisines ni le lecteur du couvert, vérifiés par --secteurs.
	s.set_process(false)
	await physics_frame
	var ref:=_empreinte()
	_ok(_sol() and _mur() and _tronc(),"Appui et mur du restaurant avant départ")
	_ok(ref[0]>0 and ref[4]>3000 and ref[6]>70000 and ref[13]==4,"Périmètre du témoin")
	print("Ressources locales au départ ",ref.slice(0,14))
	for k in 3:
		s.hameau.suivre(LOIN,PIED)
		_ok(_empreinte()==ref and _sol() and _mur() and _tronc(),"Réserve du retour F %d"%k)
		var avant:=OS.get_static_memory_usage()
		var retrait:=_retirer()
		await process_frame
		var gain:=avant-OS.get_static_memory_usage()
		_ok(_absent() and not _mur() and not _tronc() and _coup(PIED,1).is_empty(),"Retrait complet %d"%k)
		var t:=Time.get_ticks_usec()
		s.hameau.suivre(PIED,PIED,true)
		var retour:=Time.get_ticks_usec()-t
		_ok(_sol() and _mur() and _tronc(),"Obstacles et sol à l’arrivée immédiate %d"%k)
		_ok(_empreinte()==ref,"Ni manque ni cumul après rappel %d"%k)
		_ok(s.atelier.groupes.all(func(g): return g.gi_mode==GeometryInstance3D.GI_MODE_DISABLED),"Préserver la lumière des pièces %d"%k)
		print({"cycle":k,"variation_memoire_statique_octets":gain,"pic_retrait_us":retrait,"retour_force_us":retour})
		await process_frame
	_retirer()
	for k in 4:
		s.hameau.suivre(Vector3(1560.,11.,0.),LOIN)
		s.hameau.suivre(Vector3(1550.,11.,0.),LOIN)
		s.hameau.suivre(Vector3(1540.,11.,0.),LOIN)
		s.hameau.suivre(LOIN,LOIN)
	_retirer()
	_ok(_absent(),"Demi-tours pendant la préparation des pièces")
	s.hameau.suivre(PIED,PIED,true)
	s.hameau.suivre(LOIN,LOIN)
	s.hameau.suivre(PIED,PIED,true)
	_ok(_empreinte()==ref and _sol() and _mur() and _tronc(),"Demi-tour pendant la libération des obstacles")
	_retirer()
	var pics:Array[int]=[]
	var retour_pret:=false
	for k in 31:
		var x:=1600.-k*(520./30.)
		s.hameau.suivre(Vector3(x,27.,0.),LOIN)
		pics.append(s.hameau.cout_us)
		if x>1150. and s.hameau.jardins_actifs(): retour_pret=true
	_ok(retour_pret and not _mur() and not s.has_node("Marche"),"Village visible avant le seuil en vol, sans collisions distantes")
	var appui_pret:=false
	for k in 101:
		var x:=430.-k*.75
		s.hameau.suivre(Vector3(x,2.,0.),Vector3(x,0.,0.))
		pics.append(s.hameau.cout_us)
		if x>365. and s.hameau.physique==s.hameau.SOLIDE: appui_pret=true
	_ok(appui_pret and _sol() and _mur() and _tronc() and _empreinte()==ref,"Réactivation anticipée des appuis et des cylindres")
	pics.sort()
	print({"p95_passage_us":pics[floori(.95*pics.size())],"pic_passage_us":pics.back()})
	s.preparer_visite(LOIN)
	_retirer()
	_ok(_absent(),"Départ par le plan")
	s.preparer_visite(PIED)
	_ok(_sol() and _mur() and _tronc() and _empreinte()==ref,"Retour par le plan, avant même la première image")
	s.preparer_visite(LOIN)
	p.donnees.horizon=Prefs.Portees.SANS_LIMITE
	s.regler(p.donnees)
	for k in 12: s.hameau.suivre(LOIN,LOIN)
	_ok(s.hameau.jardins_actifs() and not _mur() and not s.has_node("Marche"),"Sans limite garde uniquement le visuel")
	s.ambiance.au_dessus_du_plateau(Vector3(2834.,8900.,101.),s.plateau.CENTRE)
	_ok(s.ambiance.environnement.fog_density<.2,"Atmosphère allégée en survol global")
	s.ambiance.au_dessus_du_plateau(Vector3(43000.,0.,0.),s.plateau.CENTRE)
	_ok(s.ambiance.environnement.fog_density<.2,"Bord encore lisible depuis l’extérieur")
	s.ambiance.au_dessus_du_plateau(PIED,s.plateau.CENTRE)
	_ok(s.ambiance.environnement.fog_density==1.,"Atmosphère restaurée à hauteur d’œil")
	if "--vol-exterieur" in OS.get_cmdline_user_args(): await _vol_exterieur()
	p.donnees.horizon=750
	s.regler(p.donnees)
	_retirer()
	s.preparer_visite(LOIN)
	p.qualite(1)
	s.regler(p.donnees)
	s.preparer_visite(PIED)
	var vitres:=s.atelier.groupes.filter(func(g): return g.get_meta("famille")=="fenetre")
	_ok(s.prairie.qualite==1 and vitres.size()>0 and vitres[0].visibility_range_end==59. and _sol() and _mur() and _tronc(),"Profil modifié hors du village")
	p.qualite(2)
	s.regler(p.donnees)
	_ok(_empreinte()==ref and s.couvert.erreurs==0,"Retour du profil et de tous ses objets")
	_voyages()
	print("Hameau ",s.hameau.bilan())
	s.free()
	await process_frame
	print("Horunka, %d contrôles, %d échecs"%[total,echecs.size()])
	for message in echecs: printerr(message)
	quit(0 if echecs.is_empty() else 1)
