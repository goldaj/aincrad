extends RefCounted
## Un signet local de promenade, sans modification du point de départ.
## Repère relatif à la salle, stable si son origine change de plateau.
var chemin:="user://halte_aincrad.json"

func _init(controle:bool) -> void:
	if controle: chemin="user://controle/halte_%d.json"%OS.get_process_id()

func lire() -> Dictionary:
	if not FileAccess.file_exists(chemin): return {}
	var f:=FileAccess.open(chemin,FileAccess.READ)
	if not f or f.get_length()>2048: return {}
	var d:Variant=JSON.parse_string(f.get_as_text())
	if not d is Dictionary or d.get("format")!="aincrad.halte/1": return {}
	for cle in ["niveau","x","y","z","cap","tangage"]:
		if typeof(d.get(cle)) not in [TYPE_FLOAT,TYPE_INT] or not is_finite(d[cle]): return {}
	if d.niveau!=floorf(d.niveau) or d.niveau<0 or d.niveau>20: return {}
	if (d.niveau==0 and d.get("lieu") not in ["001.interieur","002.urbus","003.zumfut","004.rovia","005.karluin"]) or (d.niveau>0 and d.get("lieu") not in ["001.tour","002.tour","003.tour","004.tour"]): return {}
	if absf(d.cap)>TAU or absf(d.tangage)>PI*.5: return {}
	if absf(d.y)>150.: return {}
	if d.lieu=="001.interieur":
		var cle:Variant=d.get("cle","")
		if not cle is String or (typeof(d.get("id")) not in [TYPE_FLOAT,TYPE_INT]) or preload("res://plateau/adresses_interieurs_001.gd").identifiant(cle)!=int(d.id) or d.id!=int(d.id): return {}
		if int(d.id)<100001 or maxf(absf(d.x),absf(d.z))>240.: return {}
		var fichier:String="res://monde/interieurs_001_additions/"+String(cle)+".json"
		if not d.get("plan_sha256") is String or not FileAccess.file_exists(fichier) or FileAccess.get_sha256(fichier)!=d.plan_sha256: return {}
		return d
	if d.lieu=="005.karluin":
		if Vector2(d.x,d.z).length()>4840. or d.get("galerie",false)!=false: return {}
	elif d.lieu=="004.rovia":
		if Vector2(d.x,d.z).length()>4850. or d.get("galerie",false)!=false: return {}
	elif d.lieu=="003.zumfut":
		if Vector2(d.x,d.z).length()>4920. or d.get("galerie",false)!=false: return {}
	elif d.niveau==0:
		# Origine de la vallée à Urbus. Les haltes suivent le disque de la V1.
		if Vector2(d.x-1000.,d.z-3950.).length()>4960.: return {}
	elif maxf(absf(d.x),absf(d.z))>240.: return {}
	return d

func titre() -> String:
	var d:=lire()
	if d.is_empty(): return ""
	if d.lieu=="001.interieur":
		var plan:Variant=JSON.parse_string(FileAccess.get_file_as_string("res://monde/interieurs_001_additions/"+String(d.cle)+".json"))
		return plan.get("nom","Intérieur 001") if plan is Dictionary else "Intérieur 001"
	if d.lieu=="005.karluin":
		if d.y<7. and d.z>320.: return "Sous les ruines"
		if Vector2(d.x,d.z).length()<285.: return "Mananarena"
		if Vector2(d.x+700.,d.z+2650.).length()<200.: return "Shiyaya"
		if Vector2(d.x-3201.,d.z+3590.).length()<554.: return "Grand dédale"
		if absf(d.x-640.)<380. and absf(d.z-3730.)<380.: return "Karluin"
		return "Ruines du 005"
	if d.lieu=="004.rovia":
		if d.get("conduit",false)==true: return "Sous le lac"
		if Vector2(d.x+1080.,d.z+4140.).length()<44.: return "Îlot de l’escalier"
		if Vector2(d.x-2610.,d.z-2690.).length()<320.: return "Château de Yofel"
		if Vector2(d.x+2050.,d.z-1600.).length()<170.: return "Usco"
		if absf(d.x-1040.)<337. and absf(d.z+2920.)<342.: return "Rovia"
		return "En barque au 004" if d.y<1.09 else "Rives du 004"
	if d.lieu=="003.zumfut":
		if Vector2(d.x-3006.,d.z+1470.).length()<27. and d.y<13.9: return "Dédale bas   ·   "+("SS1" if d.y>7. else "SS2")
		if Vector2(d.x-1320.,d.z-4154.).length()<24.: return "Porte aux racines"
		var tronc:=preload("res://plateau/zumfut.gd").quartier_haut(Vector3(d.x,d.y,d.z))
		if not tronc.is_empty(): return tronc
		if Vector2(d.x-780.,d.z-1840.).length()<145.: return "Zumfut"
		if Vector2(d.x-3998.,d.z+626.).length()<18. and d.y>44.9: return "Belvédère du sureau"
		if absf(d.x-629.)<6.9 and absf(d.z+2106.)<6.3 and d.y<16.45: return "Hangar aux barques"
		if Vector2(d.x+2040.,d.z+170.).length()<53.: return "Cuvette des sources"
		if Vector2(d.x+2580.,d.z-1160.).length()<110.: return "Village du lac"
		if Vector2(d.x+1420.,d.z+3020.).length()<171.: return "Dessell"
		if Vector2(d.x+1080.,d.z+4140.).length()<139.: return "Tour sombre"
		return "Forêt du 003"
	if d.niveau==0 and d.get("galerie",false)==true: return "Galerie du nord"
	if d.niveau==0:
		if d.x< -260. and d.z>7260.:
			if d.z<8068.: return "Rampe du midi"
			if d.x> -450. and d.z>8325.: return "Jardin de la mesa"
			return "Grotte du courant"
		if d.x< -690. and d.z>4860.:
			if d.x< -3500.: return "Tranche du disque"
			if d.x< -2500.: return "Chutes sèches" if d.z>5470. else "Balcon de l’oued"
			if d.z<5240.: return "Selle des deux tables"
			if d.z<5790.: return "Source des trois ocres"
			return "Arche du couchant" if d.z<6510. else "Col des clochettes"
		if d.x< -1800.:
			if d.z<1300.: return "Aiguilles de grès"
			if d.z<1970.: return "Sentier des corniches" if d.x> -2300. else "Citerne des sables"
			if d.z<2460.: return "Puits des dalles rouges"
			return "Terrasses sèches" if d.z<4120. else "Aqueduc de l’oued"
		if d.x>1650. and d.z<1650.:
			if d.x<2410.: return "Terrasse des fossiles"
			if d.x<2900.: return "Roches hautes"
			if d.x<3320.: return "Toit des clochettes"
			return "Corniche claire" if d.z<1440. else "Pigeonnier"
		if d.x>2840. and d.x<4170. and d.z<2410.:
			return "Pigeonnier" if d.z<1890. else "Carrière de grès"
		if d.x>4170. and d.z<4720.:
			if d.z<2300.: return "Verger du levant"
			if d.z<3200.: return "Lèvre de l’est"
			if d.x<5010.: return "Sources du levant"
			return "Grand balcon"
		if d.x>3500. and d.z>4700. and d.z<=6850.:
			return "Spire orientale" if d.z<5300. else ("Gours de craie" if d.z<5810. else "Filets d’argent")
		if d.z>6850. and d.x>3250.: return "Mare des racines"
		if d.z>6850. and d.x>2560.: return "Grands roseaux"
		if d.z>7700. and d.x>1300.: return "Route de la tour"
		if d.z>7700.: return "Taran"
		if d.z>5200.: return "Forêt"
		if d.z>3800.: return "Cuvette"
		if d.x>1800.: return "Marome"
		return "Urbus"
	return ("Tour %02d" if d.lieu=="001.tour" else d.lieu.left(3)+" · Tour %02d")%int(d.niveau)

func interieur_optionnel(p:Node) -> bool:
	return p.interieurs.air1.valide(p.site) or (p.interieurs.paquets.actif and p.interieurs.complements.has(p.site) and p.interieurs.paquets.montes.get(p.site,false))

func disponible(p:Node) -> bool:
	return (p.niveau>0 or p.vallee!=null or p.foret!=null or p.canaux!=null or p.ruines!=null or interieur_optionnel(p)) and not p.joueur.libre and p.joueur.is_on_floor() and p.bascule<0 and not p.galerie.sens and p.fondu<=0.

func retenir(p:Node) -> Error:
	if not disponible(p): return ERR_UNAVAILABLE
	var q:Vector3=p.joueur.position-p.salle.position
	var d:={"format":"aincrad.halte/1","lieu":("%03d.tour"%p.plateau()) if p.niveau>0 else ("004.rovia" if p.canaux else ("003.zumfut" if p.foret else "002.urbus")),
		"niveau":p.niveau,"x":q.x,"y":q.y,"z":q.z,
		"cap":wrapf(p.joueur.cap,-PI,PI),"tangage":p.joueur.tangage}
	if p.ruines: d["lieu"]="005.karluin"
	if interieur_optionnel(p):
		d["lieu"]="001.interieur"
		d["cle"]=p.site
		d["id"]=p.entree
		d["plan_sha256"]=FileAccess.get_sha256("res://monde/interieurs_001_additions/"+String(p.site)+".json")
		if p.interieurs.air1.valide(p.site):d["air_sha256"]=p.interieurs.air1.cache_sha
	if p.canaux and p.canaux.galerie.au_sol: d["conduit"]=true
	if p.galerie.active():
		d["galerie"]=true
		d["ouverte"]=p.galerie.ouverte
	var f:=FileAccess.open(chemin+".tmp",FileAccess.WRITE)
	if not f: return FileAccess.get_open_error()
	if not f.store_string(JSON.stringify(d)): return ERR_FILE_CANT_WRITE
	f.flush()
	var statut:=f.get_error()
	f.close()
	if statut!=OK: return statut
	var dir:=DirAccess.open(chemin.get_base_dir())
	if not dir: return DirAccess.get_open_error()
	return dir.rename(chemin.get_file()+".tmp",chemin.get_file())

func reprendre(p:Node) -> void:
	var d:=lire()
	if d.is_empty():
		p.jeu.interface.hud.avis("Aucune halte enregistrée")
		return
	if d.lieu=="001.interieur":
		await reprendre_interieur(p,d)
		return
	var n:=int(d.niveau)
	if p.actif(): p.liberer()
	if d.lieu=="005.karluin": p.vers_karluin(p.Karluin.SEUIL)
	elif d.lieu=="004.rovia": p.vers_rovia(p.Rovia.SEUIL)
	elif d.lieu=="003.zumfut": p.vers_zumfut(p.Zumfut.SEUIL)
	elif n==0: p.vers_urbus(p.Urbus.FALAISE)
	elif d.lieu=="004.tour": p.entrer(p.Rovia.PARVIS,n)
	elif d.lieu=="003.tour": p.entrer(p.Zumfut.PARVIS,n)
	else: p.entrer(p.Urbus.PARVIS if d.lieu=="002.tour" else 42,n)
	if not p.actif(): return
	var salle:Node3D=p.salle
	var q:=salle.position+Vector3(d.x,d.y,d.z)
	if p.foret: p.foret.suivre(q,q,true)
	if p.ruines:
		p.joueur.placer(q,d.cap,d.tangage,true)
		p.ruines.suivre(q,q,true)
	if p.canaux:
		p.canaux.galerie.placer(d.get("conduit",false)==true)
		p.joueur.placer(q,d.cap,d.tangage,true)
		p.canaux.suivre(q,q,true)
	if n==0 and d.get("galerie",false)==true:
		p.galerie.entrer(p)
		if d.get("ouverte",false)==true: p.galerie.ouvrir(true)
		p.galerie.baisser(p.joueur,q-salle.position)
		p.joueur.placer(q,d.cap,d.tangage,true)
	# Attendre la publication des collisions avant de valider le sol exact.
	await p.get_tree().physics_frame
	if not is_instance_valid(salle) or p.salle!=salle: return
	var sol:Vector3=p.appui(q+Vector3.UP*.43)
	if not sol.is_finite() or absf(q.y-sol.y)>.19 or not p.joueur.accessible(sol):
		if p.galerie.active():
			p.galerie.fermer(p)
			p.joueur.placer(salle.position+p.galerie.PORTE+Vector3.UP*.059,PI*.5,-.05,true)
		if p.canaux: p.vers_rovia(p.Rovia.SEUIL)
		if p.ruines: p.vers_karluin(p.Karluin.SEUIL)
		p.jeu.interface.hud.avis("Appui modifié    ·    Reprise au seuil",4.)
		return
	p.joueur.placer(sol,d.cap,d.tangage,true)
	p.suivre(p.joueur.camera.global_position,sol,true)
	p.jeu.interface.hud.avis("Halte retrouvée    ·    "+titre(),3.4)

# Recherche uniquement : ne déplacer le joueur qu'après validation du paquet
# et restaurer l'appui dans le repère local, pas une position globale périmée.
func reprendre_interieur(p:Node,d:Dictionary) -> void:
	var id:=int(d.id)
	if not (p.interieurs.paquets.actif or p.interieurs.air1.actif) or p.interieurs.numeros.get(id,"")!=d.cle or not p.interieurs.preparer_entree(id) or (d.has("air_sha256") and (not p.interieurs.air1.valide(d.cle) or p.interieurs.air1.cache_sha!=d.air_sha256)):
		p.jeu.interface.hud.avis("Halte intérieure indisponible : vérifie le paquet local",4.)
		return
	if p.actif():p.liberer()
	p.interieurs.entrer(p,id)
	if not p.actif() or p.entree!=id:return
	var salle:Node3D=p.salle
	var q:=salle.position+Vector3(d.x,d.y,d.z)
	await p.get_tree().physics_frame
	if not is_instance_valid(salle) or p.salle!=salle:return
	var sol:Vector3=p.appui(q+Vector3.UP*.43)
	if not sol.is_finite() or absf(q.y-sol.y)>.19 or not p.joueur.accessible(sol):
		p.jeu.interface.hud.avis("Appui modifié : reprise au seuil",4.)
		return
	p.joueur.placer(sol,d.cap,d.tangage,true)
	p.suivre(p.joueur.camera.global_position,sol,true)
	p.jeu.interface.hud.avis("Halte retrouvée : "+titre(),3.4)
