extends RefCounted
## Remplacement local des dix coques du hameau. Les maillages ouverts gardent
## le pivot du GLB d'origine, les ferrures tournent autour des gonds de la rue.
const Lumiere := preload("res://rendu/lumiere_logis.gd")
const Foyer := preload("res://rendu/foyer.gd")
const COUCHE_PIECES := 1 << 8
const AVANCE := 51.
const ENTREE := 25.
const SORTIE := 32.
const VERRE := preload("res://rendu/carreaux.gdshader")
var monde: Node3D
var fiches := {}
var actifs := {}
var charge:=false
var preparation: Lumiere
var rendu := DisplayServer.get_name() != "headless"
var vitrage := ShaderMaterial.new()
var contacts := ShaderMaterial.new()

func installer(lieu: Node3D, plans: Array, catalogue: Dictionary) -> void:
	monde=lieu
	vitrage.shader=VERRE
	contacts.shader=preload("res://rendu/contacts.gdshader")
	for bati in plans:
		var id:String=bati.id
		if not catalogue.has(id): continue
		var d:Dictionary=catalogue[id]
		var p:Array=bati.plan
		d.pose=Transform3D(Basis(Vector3.UP,-float(p[4])+(PI if bati.facade<0 else 0.)),Vector3(p[0],bati.sol,p[1]))
		d.plafond=bati.egout
		d.chemin="res://art/logis/"+id.replace("-","_")+".glb"
		d.attente=false
		fiches[id]=d

func memoriser(bati:StaticBody3D, etiquette:String, index:int) -> void:
	if not etiquette.begins_with("Maison_"): return
	var id:=etiquette.trim_prefix("Maison_").trim_suffix("-porte").trim_suffix("-marche")
	if not fiches.has(id): return
	# Réenregistrer avec chaque Bati et chaque Perrons recréé par le hameau.
	var cle:=id.replace("-","_")
	var formes:Array=bati.get_meta(cle,[])
	formes.append(index)
	bati.set_meta(cle,formes)

func _coque(id:String, ouverte:bool) -> void:
	for nom in ["Bati","Perrons"]:
		var bati:=monde.get_node_or_null(nom) as StaticBody3D
		if not bati: continue
		for i in bati.get_meta(id.replace("-","_"),[]):
			bati.shape_owner_set_disabled(i,ouverte)
	var village:=monde.get_node_or_null("Village")
	if village:
		var facade:=village.find_child("Maison_"+id,true,false) as MeshInstance3D
		if facade: facade.visible=not ouverte
		var masque:=village.get_node_or_null("Masque_"+id) as OccluderInstance3D
		if masque: masque.visible=not ouverte

func _boite(corps:StaticBody3D, pose:Transform3D, taille:Vector3) -> int:
	var numero:=corps.create_shape_owner(corps)
	var forme:=BoxShape3D.new()
	forme.size=taille
	corps.shape_owner_add_shape(numero,forme)
	corps.shape_owner_set_transform(numero,pose)
	return numero

func _ajouter(id:String, d:Dictionary, physique:bool) -> void:
	var scene:PackedScene=d.modele
	var piece:=scene.instantiate() as Node3D
	piece.name="Visite_"+id
	piece.transform=d.pose
	var a:={"noeud":piece,"physique":physique,"battants":[],"ouverture":0.,"ouvrir":false}
	if rendu:
		var jour: Lumiere = d.lumiere
		a.surface = jour.matiere(monde.enduit)
		d.erase("lumiere")
	var parois:=StaticBody3D.new()
	var planchers:=StaticBody3D.new()
	parois.collision_layer=2
	planchers.collision_layer=4
	for corps:StaticBody3D in [parois,planchers]:
		corps.collision_mask=0
		piece.add_child(corps)
	if physique:
		for q in d.formes:
			var base:=Basis(Vector3.UP,-q[8])*Basis(Vector3.BACK,q[7])
			_boite(planchers if q[6]==4 else parois,
				Transform3D(base,Vector3(q[0],q[1],q[2])),Vector3(q[3],q[4],q[5]))
	for o:MeshInstance3D in piece.find_children("*","MeshInstance3D",true,false):
		var nom:=str(o.name).get_slice("_",0)
		o.lod_bias=2.2
		o.material_override=a.surface if rendu and nom in ["Pieces","Meubles","Ornements"] else monde.enduit
		if nom=="Verre":
			o.material_override=vitrage
			o.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if nom=="Contacts":
			o.material_override=contacts
			o.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		if nom!="Maison": o.layers=COUCHE_PIECES
		if nom not in ["Gauche","Droite"]: continue
		var signe:=1. if nom=="Droite" else -1.
		var largeur:=float(d.porte)
		var pivot:=Vector3(signe*largeur*.5,0.,float(d.murs[1])+.263)
		var taille:=largeur*.5 if d.double else largeur
		var milieu:=pivot+Vector3(-signe*taille*.5,1.63,0.)
		var verrou:=-1
		if physique:
			verrou=_boite(parois,Transform3D(Basis.IDENTITY,milieu),Vector3(taille-.01,2.34,.118))
		a.battants.append({"signe":signe,"objet":o,"pivot":pivot,"milieu":milieu,"verrou":verrou})
	if not d.atre.is_empty():
		var flammes:=MultiMeshInstance3D.new()
		Foyer.grappe(flammes,"Flammes",0,16,monde.ambiance.bruit)
		flammes.scale=Vector3(1.,.823,.737)
		flammes.position=Vector3(d.atre[0],d.atre[1]-.965*.823,d.atre[2]+.133*.737)
		piece.add_child(flammes)
	for l in d.lumieres:
		var feu:=OmniLight3D.new()
		feu.position=Vector3(l[0],l[1],l[2])
		feu.light_color=Color(l[3])
		feu.omni_range=l[4]
		feu.light_energy=l[5]
		feu.light_cull_mask=COUCHE_PIECES
		feu.omni_attenuation=1.38
		feu.light_size=.315
		feu.light_specular=.075
		if l[3]=="ff953d": a.foyer=feu
		piece.add_child(feu)
	a.parois=parois
	_coque(id,true)
	monde.add_child(piece)
	actifs[id]=a

func _retirer(id:String) -> void:
	actifs[id].noeud.free()
	actifs.erase(id)
	_coque(id,false)

func terminer_lectures() -> void:
	# Chaque requête asynchrone doit être consommée, même si la visite
	# se termine avant la prochaine mise à jour des maisons.
	if preparation != null:
		preparation.attendre()
		preparation=null
	for d:Dictionary in fiches.values():
		d.erase("lumiere")
		if d.attente:
			ResourceLoader.load_threaded_get(d.chemin)
			d.attente=false

func suspendre() -> void:
	terminer_lectures()
	for id:String in actifs.keys(): _retirer(id)
	for d:Dictionary in fiches.values(): d.erase("modele")
	charge=false

func suivre(oeil:Vector3, pied:Vector3) -> void:
	# La caméra libre peut s'approcher sans transférer les appuis du marcheur.
	if preparation != null and preparation.pret():
		preparation.attendre()
		preparation=null
	if actifs.is_empty() and not charge and minf(oeil.length_squared(),pied.length_squared())>160.*160.:
		return
	var present:bool=monde.hameau.jardins_actifs()
	var physique:=monde.has_node("Bati")
	charge=false
	for id:String in fiches:
		var d:Dictionary=fiches[id]
		var centre:Vector3=d.pose.origin
		var distance:=minf(oeil.distance_to(centre),pied.distance_to(centre)) if present else INF
		if actifs.has(id) and (distance>SORTIE or physique!=actifs[id].physique):
			_retirer(id)
		if d.attente and (distance<ENTREE or ResourceLoader.load_threaded_get_status(d.chemin)!=ResourceLoader.THREAD_LOAD_IN_PROGRESS):
			d.modele=ResourceLoader.load_threaded_get(d.chemin)
			d.attente=false
		if distance>AVANCE+14.:
			d.erase("modele")
		elif distance<=AVANCE and not d.has("modele") and not d.attente:
			if distance<ENTREE:
				d.modele=load(d.chemin)
			else:
				d.attente=ResourceLoader.load_threaded_request(d.chemin)==OK
		if distance>SORTIE+10.:
			d.erase("lumiere")
		if rendu and distance<=SORTIE+5. and not actifs.has(id) and not d.has("lumiere"):
			if distance<ENTREE:
				d.lumiere=Lumiere.new(id,false)
			elif preparation == null:
				preparation=Lumiere.new(id,true)
				d.lumiere=preparation
		if rendu and actifs.has(id) and actifs[id].surface != monde.enduit:
			Lumiere.regler(actifs[id].surface,monde.enduit)
		if distance<ENTREE and not actifs.has(id) and d.get("modele"):
			_ajouter(id,d,physique)
		charge=charge or d.attente or d.has("modele") or d.has("lumiere")

func portes(pied:Vector3, dt:float) -> void:
	for id:String in actifs:
		var a:Dictionary=actifs[id]
		if a.has("foyer"):
			var t:=Time.get_ticks_msec()*.001+float(a.noeud.position.x)
			a.foyer.light_energy=.78+.055*sin(t*7.33)+.037*sin(t*9.77)
		if not a.physique: continue
		var d:Dictionary=fiches[id]
		var p:Vector3=d.pose.affine_inverse()*pied
		var dz:=p.z-float(d.murs[1])-.263
		var marge:=.87 if a.ouvrir else 0.
		# La fermeture attend que le marcheur ait dégagé toute la course du vantail.
		a.ouvrir=(p.y<2.1 and absf(p.x)<float(d.porte)*.5+1.02+marge
				and dz<3.51+marge and dz> -2.91-marge)
		var etat:=move_toward(float(a.ouverture),1. if a.ouvrir else 0.,dt*(2.88 if a.ouvrir else 1.41))
		if etat==a.ouverture: continue
		a.ouverture=etat
		var angle:=smoothstep(0.,1.,etat)*PI*.491
		for b in a.battants:
			var r:=Basis(Vector3.UP,-b.signe*angle)
			var pose:=Transform3D(r,b.pivot-r*b.pivot)
			b.objet.transform=pose
			a.parois.shape_owner_set_transform(b.verrou,Transform3D(r,pose*b.milieu))

func appui(camera:Vector3, sol:float) -> float:
	# La dépose G choisit le plancher visible sous une caméra déjà entrée.
	# Depuis le toit, le volume de la maison reste un obstacle à la dépose.
	if nom(camera).is_empty(): return sol
	var espace:=monde.get_world_3d().direct_space_state
	var rayon:=PhysicsRayQueryParameters3D.create(camera,Vector3(camera.x,sol,camera.z),6)
	var touche:=espace.intersect_ray(rayon)
	if touche.is_empty() or touche.normal.y<.96 or touche.collider.collision_layer!=4:
		return sol
	return touche.position.y

func nom(p:Vector3) -> String:
	for id:String in actifs:
		var d:Dictionary=fiches[id]
		var q:Vector3=d.pose.affine_inverse()*p
		if q.y<.3 or q.y>=d.plafond or absf(q.x)>d.murs[0] or absf(q.z)>d.murs[1]: continue
		var escalier:Array=d.escalier
		if escalier.is_empty(): return d.pieces[0]
		if absf(q.z-escalier[1])<.98 and absf(q.x)<escalier[0]: return "Escalier · "+d.nom
		return d.pieces[1 if q.y>d.etage-.15 else 0]
	return ""
