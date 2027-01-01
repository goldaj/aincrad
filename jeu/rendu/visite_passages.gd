extends RefCounted
## Les parcours de contrôle traversent réellement les seuils. Les poses de
## l'album isolent le rendu pour ne pas imposer trois kilomètres au GPU.
const Marche=preload("res://marche.gd")
var controle:Node
var jeu:Node3D
var joueur:CharacterBody3D
var passages:Node3D
var arbre:SceneTree
var ident:=""
var rattrapages:=0
var max_pas:=.0
var perdus:=0
var album:=false

func _ok(test:bool,nom:String) -> void:
	controle._ok(test,ident+"_"+nom)

func _regard(dir:Vector3,angle:float) -> void:
	joueur.cap=atan2(-dir.x,-dir.z)
	joueur.tangage=angle
	joueur.camera.rotation=Vector3(angle,joueur.cap,0.)

func _attendre(n:int) -> void:
	for i in n: await arbre.physics_frame

func _suivre(q:Vector3,proximite:=.052) -> bool:
	var minimum:=INF
	var fige:=0
	var y:=joueur.position.y
	# Deux longues lignes d'eau dépassent le rayon des anciennes étapes.
	# La détection d'un arrêt sur obstacle reste active à chaque pas.
	var distance:=Vector2(q.x-joueur.position.x,q.z-joueur.position.z).length()
	for i in maxi(2700,ceili(20.*distance)):
		var dir:Vector3=(q-joueur.position)*Vector3(1.,0.,1.)
		var d:=dir.length()
		if d<proximite: break
		if d+.018<minimum:
			minimum=d
			fige=0
		fige+=1
		if fige>53: break
		_regard(dir,-.085)
		jeu.commande_test=Vector3.FORWARD*minf(1.,d*3.13)
		await arbre.physics_frame
		var variation:=absf(joueur.position.y-y)
		if variation>.109 and variation>max_pas:
			print(ident," ressaut de ",variation," m à ",joueur.position," vers ",q)
		max_pas=maxf(max_pas,variation)
		if not joueur.is_on_floor():
			perdus+=1
			if perdus<=14: print(ident," appui absent ",joueur.position," vers ",q," vitesse ",joueur.velocity)
		y=joueur.position.y
	jeu.commande_test=Vector3.ZERO
	await _attendre(7)
	var ecart:=Vector2(q.x-joueur.position.x,q.z-joueur.position.z)
	if ecart.length()>.148:
		print(ident," arrêt ",joueur.position," vers ",q," normale ",joueur.get_wall_normal())
		return false
	return true

func _seuil(id:int) -> bool:
	var site:String=passages.SEUILS[id][0]
	ident=site+"_"+str(id)
	if not jeu.attente: controle._touche(KEY_M)
	else: jeu._menu("plan")
	if jeu.interface.souterrain!="": jeu.interface.region_plan(0)
	if album and id==17: await controle._photo("plateau")
	jeu.interface.bouton_passages.pressed.emit()
	jeu.interface.choisir_passage(site)
	_ok(jeu.interface.reperes.has(id),"acces_carte")
	jeu.interface.reperes[id].pressed.emit()
	Engine.max_fps=0
	await _attendre(12)
	var q:Vector3=passages.position_seuil(id,false)
	var ext:Vector2=passages.SEUILS[id][5]
	var cible:=q+Vector3(ext.x,0.,ext.y)*1.32
	print(ident," seuil ",q," depuis ",joueur.position)
	if album:
		jeu.interface.hide()
		joueur.placer(q+Vector3(ext.x,0.,ext.y)*(19.5 if id==42 else 13.95),atan2(ext.x,ext.y),.236 if id==42 else .065)
		await _attendre(14)
		await controle._photo(ident+"_dehors")
		jeu.interface.show()
		jeu.interface.hud.temps=0.
		jeu.interface.hud.depuis=0.
		joueur.placer(cible,atan2(ext.x,ext.y),.08)
		await _attendre(12)
	else:
		var approche:=await _suivre(cible)
		_ok(approche,"approche")
	_ok(passages.trouver()==id,"invitation")
	if passages.trouver()!=id: return false
	if album: await controle._photo(ident+"_porte")
	controle._touche(KEY_E)
	await _attendre(48)
	_ok(passages.site==site and joueur.collision_mask==passages.COUCHE and not jeu.village.visible and joueur.is_on_floor(),"entree")
	if not passages.actif(): return false
	print(ident," dedans ",joueur.position)
	return true

func _trajet(id:int,retour:int) -> void:
	if not await _seuil(id): return
	if id in [17,49,42]: _branches()
	var salle:Node3D=passages.salle
	var d:Dictionary=passages.plan
	var trajet:Array=d.axe.duplicate()
	if passages.SEUILS[id][1]==1: trajet.reverse()
	if id==42:
		var inverse:=trajet.duplicate()
		inverse.reverse()
		trajet.append_array(inverse.slice(1))
	var cible:int=retour
	var depart:float=joueur.distance
	var chocs:int=joueur.nbr_collisions
	max_pas=.0
	perdus=0
	rattrapages=0
	for i in range(1,trajet.size()):
		var t:Array=trajet[i]
		var q:=salle.position+Vector3(t[0],0,t[1])
		if not await _suivre(q):
			_ok(false,"trajet_"+str(i))
			return
		if id==42 and i==d.axe.size()-1:
			_ok(absf(joueur.position.y-salle.position.y-4.6)<.058,"palier")
		if i==3:
			controle._touche(KEY_TAB)
			await controle._images(2)
			_ok(jeu.interface.mini.site==passages.site and jeu.interface.mini.galerie.ici.is_finite(),"mini")
			controle._touche(KEY_L)
			_ok(not passages.lanterne.visible and jeu.son.galerie==passages.site,"lampe_eteinte")
			controle._pad(JOY_BUTTON_DPAD_UP)
			_ok(passages.lanterne.visible,"lampe_rallumee")
			controle._touche(KEY_V)
			controle._touche(KEY_M)
			_ok(jeu.interface.souterrain==passages.site and jeu.interface.carte.ici.is_finite(),"plan")
			jeu.interface._tracer_passage()
			_ok(not jeu.interface.carte.trace,"sans_trace")
			jeu.interface._tracer_passage()
			controle._touche(KEY_M)
			Engine.max_fps=0
			controle._touche(KEY_TAB)
			var p:=joueur.position
			controle._touche(KEY_F)
			jeu.commande_test=Vector3.UP
			await _attendre(4)
			jeu.commande_test=Vector3.ZERO
			controle._touche(KEY_G)
			await _attendre(10)
			_ok(not joueur.libre and joueur.position.distance_to(p)<.12,"vol_pose")
			if joueur.libre: controle._touche(KEY_F)
	var distance:float=joueur.distance-depart
	controle.mesures[ident+"_marche"]={"distance":distance,"chocs":joueur.nbr_collisions-chocs,"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages}
	print(ident," marche ",controle.mesures[ident+"_marche"])
	_ok(joueur.nbr_collisions==chocs and rattrapages==0 and max_pas<.092 and perdus<10,"appuis")
	_ok(distance>=float(d.longueur)*(.98 if id!=42 else 1.98),"distance")
	_ok(passages.trouver()==cible,"issue")
	controle._pad(JOY_BUTTON_B)
	await _attendre(51)
	_ok(not passages.actif() and joueur.collision_mask==7 and jeu.village.visible and joueur.is_on_floor() and joueur.camera.environment==null,"sortie")
	_ok(passages.banques.is_empty() and passages.lumieres.is_empty() and not is_instance_valid(salle),"restitution")
	if passages.actif(): return
	controle._touche(KEY_TAB)
	await controle._images(2)
	_ok(jeu.interface.mini.site.is_empty() and jeu.interface.mini.fond.visible and jeu.son.galerie.is_empty(),"retour_surface")
	controle._touche(KEY_TAB)
	var ext:Vector2=passages.SEUILS[cible][5]
	var dehors:Vector3=joueur.position+Vector3(ext.x,0.,ext.y)*7.
	_ok(await _suivre(dehors),"chemin_exterieur")

func _fait(nom:String,_d:Dictionary) -> void:
	if nom=="reprise_sol": rattrapages+=1

func verifier(c:Node) -> void:
	controle=c
	jeu=c.jeu
	joueur=jeu.joueur
	passages=jeu.passages
	arbre=jeu.get_tree()
	joueur.fait.connect(_fait)
	album="--album-passages" in c.args
	if album:
		await _vues()
	else:
		for couple:Array in [[17,33],[33,17],[49,50],[50,49],[42,42]]:
			await _trajet(couple[0],couple[1])
	controle._touche(KEY_R)
	await _attendre(10)
	_ok(not passages.actif() and jeu.village.visible and joueur.position.distance_to(Vector3(2846,joueur.position.y,3148))<.2,"cite")
	joueur.fait.disconnect(_fait)

const VUES={
	17:[
		["entree",-76,156,-76,126,-.08],["fourche",-73,92,-67,78,-.108],
		["bassin",-148,49,-149,42,-.111],["lueur",-14,69,-11,52,-.092],
		["aiguilles",84,-103,84,-136,.097],["nef",84,-119,84,-138,.004],
		["montee",84,-136,84,-169,.313],["sortie",84,-163,84,-170,.079]],
	49:[
		["descente",85,90,85,69,-.299],["parvis",85,50,85,33,.105],
		["niches",5,22,6,9,-.058],["galerie",30,-21,-31,-21,.049],
		["canal",13,-21,-25,-21,-.066],["dalles",99,-81,99,-91,.069],
		["fougeres",-65,-45,-77,-45,.06],["portique",-77,-94,-77,-109,.31]],
	42:[
		["vestibule",0,142,0,131,.015],["arches",-22,127,-22,91,.02],
		["rotonde",-66,71,-66,64,.047],["repos",-6,44,0,43,-.103],
		["nef",10,22,71,22,-.019],["halle",88,-6,88,-48,.01],
		["escalier",88,-55,88,-70,.218],["palier",88,-71,88,-73,.053],
		["retour",88,-71.5,88,-54,-.281]]
}

func _vues() -> void:
	for i:int in [17,49,42,33,50]:
		if not await _seuil(i): continue
		var centre:Vector3=passages.salle.position
		jeu.interface.hide()
		if i in [33,50]:
			joueur.camera.rotation.x=-.316
			await controle._photo(ident+"_inverse")
			jeu.interface.show()
			continue
		for pose:Array in VUES[i]:
			var q:=centre+Vector3(pose[1],0.,pose[2])
			var pied:Vector3=passages.appui(q+Vector3.UP*(6.61 if i==42 and q.z-centre.z< -66. else minf(24.,_hauteur(q-centre)+1.2)))
			if not pied.is_finite():
				print("Vue sans appui ",pose[0])
				continue
			joueur.placer(pied,atan2(pose[1]-pose[3],pose[2]-pose[4]),pose[5],true)
			await _attendre(10)
			await controle._photo(ident+"_"+pose[0])
			if pose[0] in ["aiguilles","bassin"]:
				controle._touche(KEY_L)
				await controle._photo(ident+"_"+pose[0]+"_sans_lampe")
				controle._touche(KEY_L)
			if pose[0] in ["fourche","canal","repos"]:
				jeu.interface.show()
				jeu.interface.hud.depuis=0.
				jeu.interface.hud.temps=0.
				controle._touche(KEY_TAB)
				await controle._photo(ident+"_mini")
				controle._touche(KEY_M)
				await controle._photo(ident+"_plan")
				controle._touche(KEY_M)
				Engine.max_fps=0
				controle._touche(KEY_TAB)
				jeu.interface.hide()
		jeu.interface.show()

func _hauteur(q:Vector3) -> float:
	var d:Dictionary=passages.plan
	var h:=.0
	var mini:=INF
	for i in d.cotes.size()-1:
		var a:=Vector2(d.axe[i][0],d.axe[i][1])
		var b:=Vector2(d.axe[i+1][0],d.axe[i+1][1])
		var xz:=Vector2(q.x,q.z)
		var t:=clampf((xz-a).dot(b-a)/a.distance_squared_to(b),0.,1.)
		var dist:=xz.distance_to(a.lerp(b,t))
		if dist<mini:
			h=lerpf(d.cotes[i],d.cotes[i+1],t)
			mini=dist
	return h

func _branches() -> void:
	# Sondage géométrique des axes annexes. Le dernier couloir de la tour
	# débouche au flanc de la volée, le milieu de la rotonde est occupé.
	var d:Dictionary=passages.plan
	var n:=0
	var manques:=0
	var bas:=INF
	var espace:=jeu.get_world_3d().direct_space_state
	for k in d.annexes.size():
		var chemin:Array=d.annexes[k]
		for i in chemin.size()-1:
			var a:=Vector3(chemin[i][0],d.niveaux[k][i],chemin[i][1])
			var b:=Vector3(chemin[i+1][0],d.niveaux[k][i+1],chemin[i+1][1])
			var compte:=ceili(a.distance_to(b)/1.37)
			for j in compte+1:
				var p:=a.lerp(b,float(j)/compte)
				if passages.site=="Tour" and Vector2(p.x-88,p.z+66).length()<3.35: continue
				n+=1
				var pied:Vector3=passages.appui(passages.salle.position+p+Vector3.UP*.86)
				var libre:bool=pied.is_finite() and absf(pied.y-passages.salle.position.y-p.y)<.432 and joueur.accessible(pied)
				if not libre:
					if manques<7: print(ident," branche ",k," point ",p," appui ",pied)
					manques+=1
					continue
				var haut:=PhysicsRayQueryParameters3D.create(pied,pied+Vector3.UP*22.,passages.COUCHE)
				var contact:=espace.intersect_ray(haut)
				if not contact.is_empty(): bas=minf(bas,pied.distance_to(contact.position))
				else: manques+=1
	print(ident," branches ",n," écarts ",manques," plafond min ",bas)
	controle.mesures[ident+"_sondes"]={"nombre":n,"ecarts":manques,"plafond":bas}
	_ok(manques==0 and bas>2.05,"annexes")

# Les sept boutons suivent le site actif. Les autres sont accessibles par
# les chevrons, même quand les cent emplacements seront occupés.
func _verifier_sites(ui:Control) -> bool:
	var n:int=ui.sites_passages.size()
	var k:int=ui.sites_passages.find(ui.souterrain)
	if k<0 or ui.titres_passages.size()!=n: return false
	var count:=mini(n,7) if n>8 else n
	var debut:=clampi(k-3,0,n-count)
	var fin:=0.
	if n>8:
		var gauche:Button=ui.panneau.get_node_or_null("PageGauche")
		var droite:Button=ui.panneau.get_node_or_null("PageDroite")
		if gauche==null or droite==null or not gauche.visible or not droite.visible: return false
		fin=gauche.position.x+gauche.size.x
	for j in range(debut,debut+count):
		var b:Button=ui.panneau.get_node_or_null("Passage%d"%j)
		if b==null or not b.is_visible_in_tree() or b.position.x<fin: return false
		var texte:float=ui.gras.get_string_size(b.text,HORIZONTAL_ALIGNMENT_LEFT,-1,b.get_theme_font_size("font_size")).x
		if texte>b.size.x-12.: return false
		fin=b.position.x+b.size.x
	return n<=8 or fin<=ui.panneau.get_node("PageDroite").position.x
