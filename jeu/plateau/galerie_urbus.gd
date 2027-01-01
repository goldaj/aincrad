extends RefCounted
## Niveau de passage en coordonnées du 002. Un seul sol actif par traversée.
## Les gestes de la maison utilisent la plage libre après les accès du 001.
const MAISON=3101
const RUE=3102
const CACHE=3103
const ECHELLE=3104
const TRAPPE=3105
const CRETE=3106
const PORTE:=Vector3(-44.,3.,-92.)
const PALIER:=Vector3(-50.,-1.,-139.)
const HAUT:=Vector3(-50.,40.,-139.)
const CONSEILS:={MAISON:"Entrer dans la maison du nord",RUE:"Retrouver la rue",
	CACHE:"Faire coulisser la pierre",ECHELLE:"Monter à la crête",TRAPPE:"Descendre dans la galerie"}

var salle:Node3D
var pierre:MeshInstance3D
var fermeture:StaticBody3D
var ouverture:=0.
var ouverte:=false
var sens:=0
var progres:=0.
var dehors:Environment
var dormants:Array[StaticBody3D]=[]
var marque:OmniLight3D

func active() -> bool:
	return is_instance_valid(salle)

func proche(q:Vector3) -> int:
	if not active():
		if q.distance_squared_to(PORTE)<4.4 and q.x> -45.91: return MAISON
		if q.distance_squared_to(HAUT)<2.66: return TRAPPE
		return -1
	if q.distance_squared_to(Vector3(-47.5,3.,-92.))<2.87: return RUE
	if not ouverte and q.distance_squared_to(Vector3(-50.,3.,-94.61))<4.2: return CACHE
	if q.distance_squared_to(PALIER)<2.166: return ECHELLE
	return -1

func _lampe(q:Vector3,teinte:String,r:float,intensite:float) -> OmniLight3D:
	var l:=OmniLight3D.new()
	l.position=q
	l.omni_range=r
	l.light_color=Color.from_string(teinte,Color.WHITE)
	l.light_energy=intensite
	l.shadow_enabled=false
	l.distance_fade_enabled=true
	l.distance_fade_begin=12.
	l.distance_fade_length=6.
	salle.add_child(l)
	return l

func entrer(p:Node) -> void:
	if active(): return
	salle=Node3D.new()
	salle.name="GalerieNord"
	salle.position=p.salle.position
	p.add_child(salle)
	for n in p.salle.get_children():
		if n is StaticBody3D and n.collision_layer==p.COUCHE:
			dormants.append(n)
			n.collision_layer=0
	p.salle.hide()
	p.lanterne.reparent(salle,false)
	var banque:Dictionary=p.banques.vallee
	for nom:String in ["GalerieNord","GalerieCache","AppuisGalerie","AppuisGalerieCache"]:
		var mesh:Mesh=banque[nom]
		if nom.begins_with("Appuis"):
			var corps:=StaticBody3D.new()
			corps.collision_layer=p.COUCHE
			corps.collision_mask=0
			var volume:=CollisionShape3D.new()
			var forme:=mesh.create_trimesh_shape()
			forme.backface_collision=true
			volume.shape=forme
			corps.add_child(volume)
			salle.add_child(corps)
			if nom.ends_with("Cache"): fermeture=corps
		else:
			var m:=MeshInstance3D.new()
			m.mesh=mesh
			m.material_override=p.surface
			m.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
			salle.add_child(m)
			if nom.ends_with("Cache"): pierre=m
	dehors=p.joueur.camera.environment
	var nuit:Environment=p._ambiance()
	nuit.ambient_light_color=Color("abb2ce")
	nuit.ambient_light_energy=.412
	nuit.fog_density=.009
	p.joueur.camera.environment=nuit
	p.joueur.mobile.environment=nuit
	_lampe(Vector3(-48.,5.42,-91.8),"ffe0a6",7.,2.74)
	_lampe(Vector3(-54.797,4.911,-92.31),"97c7e5",5.66,2.93)
	marque=_lampe(Vector3(-50.,3.87,-94.16),"87dcff",2.,.84)
	_lampe(Vector3(-50.,2.501,-98.6),"e9ac65",5.5,1.58)
	var axe:Array=p.plan.galerie.axe
	for k in range(3,10):
		var a:Array=axe[k]
		var b:Array=axe[k+1]
		var u:=Vector3(a[0],.814,a[2])
		var v:=Vector3(b[0],.814,b[2])
		_lampe(u,"88b9d1",4.1,.781)
		_lampe((u+v)*.5,"ffbf75" if k%2 else "efdaa7",6.53,1.51+.486*cos(k*.925))
	for k in range(7):
		_lampe(Vector3(-50.,.85+6.53*k,-139.),"91c6dc" if k else "ffcb81",5.2,2.1)
	_lampe(Vector3(-50.,40.97,-139.),"ffffe6",5.,4.8)
	p.jeu.son.passage("Galerie")

func baisser(j:Node,q:Vector3) -> void:
	var approche:=minf(-q.z-93.56,q.z+99.)
	var centre:=2.04-absf(q.x+50.)
	var ramasse:=smoothstep(.0,.967,minf(approche,centre)) if ouverte and q.y>-.6 and q.y<3.51 else 0.
	var h:float=lerpf(j.HAUTEUR,.845,ramasse)
	if absf(j.capsules.height-h)>.0001:
		j.capsules.height=h
		j.volume.position.y=h*.5
	j.camera.v_offset=-.956*ramasse

func fermer(p:Node) -> void:
	if not active(): return
	sens=0
	ouverte=false
	ouverture=0.
	baisser(p.joueur,Vector3.ZERO)
	for n in dormants: n.collision_layer=p.COUCHE
	dormants.clear()
	p.lanterne.reparent(p.salle,false)
	p.salle.show()
	p.joueur.camera.environment=dehors
	p.joueur.mobile.environment=dehors
	p.remove_child(salle)
	salle.queue_free()
	salle=null
	pierre=null
	fermeture=null
	marque=null
	dehors=null
	p.jeu.son.passage("Urbus")

func ouvrir(deja:=false) -> void:
	ouverte=true
	if deja:
		ouverture=1.
		pierre.position.x=-.986
		fermeture.collision_layer=0

func changer(p:Node,id:int) -> void:
	var j:Node=p.joueur
	if id==MAISON or id==TRAPPE:
		entrer(p)
	else:
		fermer(p)
	var base:Vector3=p.salle.position
	match id:
		MAISON: j.placer(base+Vector3(-47.42,3.048,-92.),PI*.5,-.136,true)
		RUE: j.placer(base+PORTE+Vector3.UP*.049,-PI*.5,-.113,true)
		CRETE: j.placer(base+HAUT+Vector3.UP*.079,atan2(-50.,-139.),-.149,true)
		TRAPPE:
			ouvrir(true)
			grimper(p,-1)
	p.suivre(j.camera.global_position,j.position,true)

func grimper(p:Node,direction:int) -> void:
	sens=direction
	progres=0. if sens>0 else 41.
	p.joueur.placer(salle.position+PALIER+Vector3.UP*progres,0.,.865 if sens>0 else -.879,true)

func avancer(p:Node,dt:float) -> bool:
	var j:Node=p.joueur
	if ouverte and ouverture<1.:
		ouverture=minf(1.,ouverture+dt*1.319)
		pierre.position.x=-.986*smoothstep(0.,1.,ouverture)
		if ouverture>=1.: fermeture.collision_layer=0
	if not sens:
		baisser(j,j.position-salle.position)
		return false
	if j.libre: j.basculer()
	progres=clampf(progres+dt*sens*3.48,0.,41.)
	var prise:=sin(progres*TAU*64./41.)
	var pieds:=salle.position+PALIER+Vector3.UP*progres
	j.vue_precedente=j.position+Vector3.UP*j.YEUX
	j.position=pieds+Vector3(.028*prise,.013*cos(2.*progres*TAU*64./41.),.015*prise)
	j.pos_sure=j.position
	p.jeu.interface.hud.passage="Échelle    ·    %.1f / 41 m    ·    E   Inverser le sens"%progres
	if progres>=41.:
		sens=0
		p.bascule=CRETE
	elif progres<=0.:
		sens=0
		j.placer(salle.position+PALIER+Vector3.UP*.051,-PI*.5,-.051,true)
	return true
