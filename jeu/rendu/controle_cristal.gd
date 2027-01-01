extends RefCounted
## On conserve la scène du fût depuis la première marche jusqu'au cristal.
const Tour=preload("res://plateau/cristal_005.gd")
var v:RefCounted
var p:Node
var joueur:CharacterBody3D
var c:Node

func _entree(id:int,pad:bool) -> bool:
	v.ident="cristal_entree_%d"%id
	var exterieur:bool=p.ruines!=null
	var ancien:Node3D=p.salle
	var direction:Vector3=Tour.VERS_LE_FUT[id-Tour.BAS] if exterieur else Tour.VERS_LA_PORTE[id-Tour.BAS]
	v._regard(-direction,.0)
	v._ok(p.trouver()==id and p._indication(id).is_empty(),"dos")
	v._regard(direction,.0)
	v._ok(p.trouver()==id and not p._indication(id).is_empty(),"face")
	if pad: c._pad(JOY_BUTTON_B)
	else: c._touche(KEY_E)
	await v._attendre_seuil()
	await v._attendre(3)
	var bon:bool=p.tour_005() if exterieur else p.ruines!=null
	v._ok(bon and p.plateau()==5 and not is_instance_valid(ancien) and v._memoire_001(),"traversee")
	if not bon: return false
	var attendu:Vector3=Tour.palier(p.plan,id)+p.salle.position if exterieur else p.Karluin.position(p.plan,618 if id==Tour.BAS else 620)
	v._ok(joueur.position.distance_to(attendu)<.139 and joueur.is_on_floor(),"pied")
	v._ok(p._indication(p.trouver()).is_empty(),"demi_tour")
	return true


func _carte(tag:String) -> void:
	var ui:Control=v.jeu.interface
	c._touche(KEY_M)
	await v._attendre(3)
	v._ok(ui.souterrain=="Tour" and ui.carte and ui.carte.plan.get("format","")==Tour.FORMAT,"plan")
	if ui.carte and ui.carte.plan.get("format","")==Tour.FORMAT:
		v._ok(absf(ui.carte.altitude-joueur.position.y+p.salle.position.y)<.173 and ui.reperes.has(618) and ui.reperes.has(620),"plan_hauteur")
		if v.album: await c._photo("plan_cristal_"+tag)
		var valide:=true
		for i in 6:
			var b:Button=ui.panneau.get_node_or_null("CoupeCristal%d"%i)
			if not b:
				valide=false
				break
			b.pressed.emit()
			valide=valide and ui.carte.accent==i and b.button_pressed and b.is_visible_in_tree()
		v._ok(valide,"coupes")
	c._touche(KEY_M)
	await v._attendre(4)


func _marche(nom:String,pts:Array) -> bool:
	v.ident="cristal_"+nom
	var origine:Vector3=p.salle.position
	var depart:float=joueur.distance
	var chocs:int=joueur.nbr_collisions
	var ecart:=.0
	v.perdus=0
	v.rattrapages=0
	v.max_pas=.0
	var ok:=true
	var derniere:=0
	var adresse:Node3D=p.salle
	for i in range(1,pts.size()):
		derniere=i
		var but:=origine+Tour.point(pts[i])
		if not await v._suivre(but):
			ok=false
			break
		ecart=maxf(ecart,absf(but.y-joueur.position.y))
		if ecart>.167:
			print(nom," cote incorrecte ",i," ",joueur.position-origine," attendu ",pts[i])
			ok=false
			break
		if not is_instance_valid(adresse) or p.salle!=adresse:
			ok=false
			break
	var m:={"metres":joueur.distance-depart,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":v.max_pas,
		"sans_appui":v.perdus,"reprises":v.rattrapages,"derniere":derniere,"ecart_cote":ecart}
	c.mesures[v.ident]=m
	print(v.ident," ",m)
	v._ok(ok and m.chocs==0 and v.rattrapages==0 and v.perdus==0 and v.max_pas<.111,"marche")
	return ok


func _station(q:Vector3) -> bool:
	var a:Vector3=q+p.salle.position+Vector3.UP*.481
	var sol:Vector3=p.appui(a)
	if not sol.is_finite() or absf(sol.y-a.y+.421)>.156:
		print("sol du cristal ",q," · ",sol)
		return false
	joueur.placer(sol,0.,.0,true)
	await v._attendre(12)
	return joueur.is_on_floor() and joueur.accessible(joueur.position+Vector3.UP*.064)


func _essais() -> void:
	for t:Array in p.plan.troncons:
		if t[0].begins_with("rampe") and t[2].size()<6: continue
		var pts:Array=t[2].duplicate()
		v.ident="cristal_segment_"+t[0]
		var sol:=await _station(Tour.point(pts[0]))
		v._ok(sol,"appui")
		if not sol: continue
		if await _marche(t[0],pts):
			pts.reverse()
			await _marche("ret_"+t[0],pts)


func _cadrages() -> void:
	v.jeu.interface.hud.hide()
	for arg:String in c.args:
		if not arg.begins_with("--point="): continue
		var valeurs:=arg.get_slice("=",1).split(",")
		v.ident="cristal_"+valeurs[0]
		var q:=Vector3(valeurs[1].to_float(),valeurs[2].to_float(),valeurs[3].to_float())
		var cible:=Vector3(valeurs[4].to_float(),valeurs[5].to_float(),valeurs[6].to_float())
		var bon:=await _station(q)
		v._ok(bon,"pose")
		if not bon: continue
		var dir:Vector3=p.salle.position+cible-joueur.camera.global_position
		v._regard(dir,asin(dir.normalized().y))
		await v._attendre(7)
		await v._ligne_de_vue()
		if v.album:
			await c._images(6)
			await c._photo(v.ident)
		if "--plans-cristal" in c.args: await _carte(valeurs[0])


func verifier(visite:RefCounted) -> void:
	v=visite
	p=v.passages
	joueur=v.joueur
	c=v.controle
	if p.entree!=618:
		v.jeu._repere(618)
		await v._attendre(18)
	if not await _entree(Tour.BAS,false): return
	joueur.fait.connect(v._obstacle)
	if "--epreuves" in c.args: await _essais()
	elif "--echantillons" in c.args: await _cadrages()
	else: await _traversees()
	joueur.fait.disconnect(v._obstacle)


func _aller_retour_006() -> bool:
	# La chambre et le pavillon donnent sur des axes différents.
	var chambre:Node3D=p.salle
	v._regard(Vector3.LEFT,.0)
	c._touche(KEY_E)
	v._ok(p.bascule<0 and p.tour_005() and p._indication(Tour.SORTIE).is_empty(),"dos_006")
	v._regard(Vector3.RIGHT,.0)
	v._ok(p._indication(Tour.SORTIE).contains("006"),"face_006")
	c._touche(KEY_E)
	await v._attendre_seuil()
	var arrivee:bool=p.talpha!=null and p.plateau()==6
	v._ok(arrivee and not is_instance_valid(chambre) and not p.banques.has("tour_cristal") and v._memoire_001(),"arrivee_006")
	if not arrivee: return false
	var pavillon:Node3D=p.salle
	var attendu:Vector3=p.Stachion.position(p.plan,p.Stachion.SEUIL)
	v._ok(joueur.position.distance_to(attendu)<.14 and joueur.is_on_floor(),"pied_006")
	v._ok(-joueur.camera.global_basis.z.dot(p.Stachion.SORTIE)>.98,"regard_006")
	if v.album: await c._photo("arrivee_pavillon")
	var pied:Vector3=p.Stachion.PORTE+p.Stachion.SORTIE*1.35
	if not await v._suivre(pied):
		v._ok(false,"approche_005")
		return false
	v._regard(p.Stachion.SORTIE,.0)
	c._pad(JOY_BUTTON_B)
	v._ok(p.trouver()==Tour.SORTIE and p.bascule<0 and p._indication(Tour.SORTIE).is_empty(),"dos_005")
	v._regard(-p.Stachion.SORTIE,.0)
	v._ok(p._indication(Tour.SORTIE).contains("005"),"face_005")
	c._pad(JOY_BUTTON_B)
	await v._attendre_seuil()
	var retour:bool=p.tour_005() and not p.talpha
	v._ok(retour and not is_instance_valid(pavillon) and p.trouver()==Tour.SORTIE and joueur.is_on_floor() and v._memoire_001(),"retour_005")
	if retour:
		v._ok(joueur.position.distance_to(p.salle.position+Tour.palier(p.plan,Tour.SORTIE))<.14,"pied_005")
	return retour

func _traversees() -> void:
	var complet:Array=p.plan.montee.duplicate()
	var court:Array=p.plan.seconde.duplicate()
	var embranchement:int=complet.find(court[-1])
	v._ok(embranchement>0,"embranchement")
	if embranchement<=0: return
	court.append_array(complet.slice(embranchement+1))
	await _carte("nef")
	if not await _marche("montee",complet): return
	v._regard(Vector3.RIGHT,-.01)
	v._ok(p.trouver()==Tour.SORTIE,"dernier_palier")
	await _carte("sortie")
	await v._verifier_halte()
	if not p.tour_005(): return
	if not await _aller_retour_006(): return
	# Le regard porte à l'ouest et vers les marches en contrebas.
	var regard:=Vector3(-cos(.324),-sin(.324),.0)
	v._ok(regard.angle_to(-joueur.camera.global_basis.z)<.003,"regard_retour_006")
	court.reverse()
	if not await _marche("vers_rempart",court): return
	if not await _entree(Tour.RONDE,true): return
	if not await _entree(Tour.RONDE,true): return
	await _carte("rempart")
	court.reverse()
	if not await _marche("raccourci",court): return
	complet.reverse()
	if not await _marche("descente",complet): return
	if not await _entree(Tour.BAS,false): return
	v._ok(not p.banques.has("tour_cristal") and not p.tour_005(),"decharge")
