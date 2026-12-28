extends SceneTree
## Contrôle local du jardin sur écran, sans lecture des réglages personnels.
const Paysage = preload("res://paysage.gd")
const Marche = preload("res://marche.gd")
const Prefs = preload("res://preferences.gd")
const DT := 1./90.
var lieu:=Paysage.new()
var joueur:=Marche.new()
var succes:=0
var echecs:=0
var ecarts:=0
var pire:=0.
var sommet:=Vector3.ZERO
var bas:=0.
var haut:=0.
var manques:=0
var sondes:=0

func _initialize() -> void:
	examiner.call_deferred()

func _ok(verifie: bool, nom: String) -> void:
	if verifie: succes+=1
	else:
		echecs+=1
		print("Échec    ",nom)

func _placer(p: Vector3) -> void:
	joueur.placer(p,0.,0.)
	await physics_frame
	for i in 12: joueur.avancer(Vector3.ZERO,0.,DT)

func _avance(a: Vector3,b: Vector3,nom: String) -> void:
	await _placer(a)
	var cible:=Vector3(b.x,0.,b.z)
	var collision:=joueur.nbr_collisions
	var ecart:=0.
	var saut:=0.
	var a_vide:=0
	for i in ceili((a.distance_to(b)+9.)/(DT*3.)):
		var pied:=joueur.position
		var sens:=cible-Vector3(pied.x,0.,pied.z)
		if sens.length()<.075: break
		joueur.avancer(sens.normalized(),3.,DT)
		if not joueur.is_on_floor(): a_vide+=1
		ecart=maxf(ecart,absf(lieu.altitude(joueur.position,true)-joueur.position.y))
		saut=maxf(saut,absf(joueur.position.y-pied.y))
		if i%45==0: await physics_frame
	var p:=joueur.position
	var manque:=Vector2(p.x-b.x,p.z-b.z).length()
	var chocs:=joueur.nbr_collisions-collision
	print("Passage ",[nom,manque,chocs,saut,ecart,a_vide,p])
	_ok(manque<.09 and not chocs and saut<.05 and ecart<.065 and a_vide<3,nom)

func _sonder() -> void:
	var plateau:=lieu.plateau
	var berge:=plateau.berge
	var physique:=joueur.get_world_3d().direct_space_state
	var faux:=0
	var plan:=0
	var rivage:=0
	var rouleau:=0
	for rive in 4:
		var n:int=[410,182,410,175][rive]
		for k in n:
			for d:float in [-2.,-.24,.18,1.,2.,4.,6.,8.]:
				var v:=berge._point(rive,(k+.5)/n,d)
				var p:=Vector3(v.x,0.,v.y)
				var tablier:bool=is_finite(plateau.ouvrages.tablier(p))
				if d<0.:
					if not tablier and plateau.praticable(p): faux+=1
					if d==-.24:
						var e:=plateau._interpoler(p,plateau.eaux)
						var h:=plateau._interpoler(p,plateau.niveaux)
						if e< -1.286 or h> -1.286:
							if rivage<4: print("Trou ",[p,e,h])
							rivage+=1
						if e-h<.054: rouleau+=1
				else:
					if not plateau.praticable(p): faux+=1
					if tablier: continue
					var ray:=PhysicsRayQueryParameters3D.create(p+Vector3.UP,p-3.*Vector3.UP,1)
					var vue:=physique.intersect_ray(ray)
					sondes+=1
					if vue.is_empty(): manques+=1
					else:
						var diff:float=vue.position.y-plateau.altitude(p)
						var dy:=absf(diff)
						if dy>pire: sommet=vue.position
						pire=maxf(pire,dy)
						bas=minf(bas,diff)
						haut=maxf(haut,diff)
						if dy>.029:
							if ecarts<4: print("Écart ",[p,dy,vue.position.y,plateau.altitude(p)])
							ecarts+=1
				if absf(d)==2.:
					var cell:=Vector2i(((v-plateau.ORIGINE)/plateau.PAS).floor())
					var alpha:=plateau.couleurs.get_pixelv(cell).a
					if (alpha>.5)!=(d<0.): plan+=1
	print("Contrôle ",[sondes,manques,pire,ecarts,faux,plan,rivage,rouleau])
	print("Hauteur physique moins altitude de jeu ",[bas,haut,sommet])
	_ok(not manques and not ecarts,"Continuité des appuis")
	_ok(not faux,"Séparation de la berge et du bassin")
	_ok(not plan,"Rive sur la carte")
	_ok(not rivage,"Raccord eau et mur")
	var poches:=0
	for i in range(2630,2844,2):
		for j in range(3744,3778,2):
			var p:=Vector3(i,0.,j)
			if berge.distance(p)>1. and (not plateau.praticable(p) or plateau._profondeur(p)>0.): poches+=1
	_ok(poches==0,"Terre ferme au revers de la chaussée")

func _poser() -> void:
	var b:=lieu.plateau.berge
	var test:=Vector3(2703.,-1.7,b.ligne(2703.)-.25)
	var pied:=joueur.position
	joueur.basculer()
	joueur.mobile.global_position=test
	joueur._poser()
	_ok(joueur.libre and joueur.position==pied,"G sous la chaussée ne rejoint pas le fond")
	if not joueur.libre: joueur.basculer()
	joueur.mobile.global_position=test+Vector3(0.,4.,.55)
	joueur._poser()
	_ok(joueur.libre and joueur.position==pied,"G dans le bassin reste en vol")
	if not joueur.libre: joueur.basculer()
	joueur.mobile.global_position=test+Vector3.UP*4.
	joueur._poser()
	_ok(not joueur.libre and absf(joueur.position.y-b.palier(test))<.055,"G ramène en haut de la margelle")

func _limites() -> void:
	var b:=lieu.plateau.berge
	var avant:=b.horizon
	b.horizon=120.
	var est:=b.CENTRE+Vector3.RIGHT*(205.+b.FIN+120.)
	b.suivre(est+Vector3.RIGHT*53.,Vector3.ZERO)
	_ok(not b.modele and not b.sol,"Bord encore masqué")
	b.suivre(est+Vector3.RIGHT*51.,Vector3.ZERO)
	_ok(b.modele!=null and not b.sol,"Avant la fin du voile")
	b.suivre(est+Vector3.RIGHT*91.,Vector3.ZERO)
	_ok(b.modele!=null and not b.sol,"Faible éloignement")
	b.suivre(est+Vector3.RIGHT*94.,Vector3.ZERO)
	_ok(not b.modele and not b.sol,"Restitution après éloignement")
	b.horizon=avant

func _longer() -> void:
	var b:=lieu.plateau.berge
	await _placer(Vector3(2834.414,0.,3748.448))
	var z0:=joueur.position.z
	var y0:=joueur.position.y
	for i in 241: joueur.avancer(Vector3.BACK,3.,DT)
	var p:=joueur.position
	_ok(p.z>z0+6. and p.y>=y0-.05 and b.distance(p)<.12 and b.distance(p)>.02,"Arrêt en haut du mur")
	var chocs:=joueur.nbr_collisions
	var sans_appui:=0
	var niveau:=0.
	for i in 2790:
		var pied:=joueur.position
		var angle:=b.ligne(pied.x-1.)-b.ligne(pied.x)
		joueur.avancer(Vector3(-1.,0.,angle+.146).normalized(),3.,DT)
		if not joueur.is_on_floor(): sans_appui+=1
		niveau=maxf(niveau,absf(joueur.position.y-pied.y))
		if i%45==0: await physics_frame
	print("Bord ",[p,joueur.position,niveau,sans_appui,joueur.nbr_collisions-chocs])
	_ok(p.x-joueur.position.x>83. and sans_appui<2 and niveau<.024 and joueur.nbr_collisions==chocs,"Glissement sur l'arc")

func examiner() -> void:
	_ok(Engine.physics_ticks_per_second==90,"Cadence du marcheur")
	var choix:=Prefs.new(true)
	choix.qualite(2)
	root.add_child(lieu)
	lieu.construire()
	lieu.regler(choix.donnees)
	root.add_child(joueur)
	joueur.installer(lieu,choix.donnees,false)
	await physics_frame
	var b:=lieu.plateau.berge
	b.suivre(Vector3.ZERO,Vector3.ZERO)
	_ok(not b.modele and not b.sol,"Retrait au village")
	_limites()
	var dep:=Time.get_ticks_usec()
	b.suivre(Vector3(2834.,0.,3750.),Vector3(2834.,0.,3750.))
	print("Création ",[Time.get_ticks_usec()-dep,b.bilan()])
	print("Gabarits ",[b.maille.surface_get_array_len(0),b.maille.surface_get_array_index_len(0),b.forme_sol.get_faces().size()])
	for p:Vector3 in [Vector3(2834.414,0.,3748.448),Vector3(2829.521,0.,3753.996)]:
		await _placer(p)
		print("Œil ",[joueur.position,joueur.position.y+Marche.YEUX,b.distance(joueur.position)])
		_ok(joueur.is_on_floor() and joueur.accessible(joueur.position),"Pose libre")
	_sonder()
	await _longer()
	_poser()
	for d:Dictionary in lieu.plateau.ouvrages.liste:
		if not str(d.nom).begins_with("Nenuphars"): continue
		var centre:=Vector3(d.x,0.,d.z)
		var vecteur:Vector3=Vector3(d.sens.x,0.,d.sens.y)*(.5*d.longueur+2.)
		for signe in [1,-1]: await _avance(centre-vecteur*signe,centre+vecteur*signe,d.nom)
	b.suivre(Vector3.ZERO,joueur.position)
	_ok(b.sol!=null and not b.modele,"Sol conservé pendant le vol")
	b.suivre(Vector3.ZERO,Vector3.ZERO)
	_ok(not b.sol and not b.modele and b.appui.is_empty(),"Restitution")
	joueur.free()
	lieu.free()
	await process_frame
	print("Berge    %d contrôles, %d écarts"%[succes+echecs,echecs])
	quit(1 if echecs else 0)
