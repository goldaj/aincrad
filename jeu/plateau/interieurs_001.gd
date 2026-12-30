extends RefCounted
## Chaque accès est pris sur sa rue du 001. Le plan ne charge aucune banque 3D.
## Une seule salle est instanciée pendant que le plateau est en veille.

const DOSSIER := "res://art/interieurs_001/"
const Matieres:=preload("res://rendu/matieres.gd")
const MATIERE := preload("res://plateau/interieurs_001.gdshader")
const LIEUX := ["fer","douve","vitrail","ferme","boutique","auberge","moulin"]
var lieux:Dictionary = {}
var numeros:Dictionary = {}
var portes:Array[Vector2] = []
var cles:Array[String] = []

# Objectif libre en espace étroit. Aucune pose imposée et aucun réglage persistant.
var focale_libre:=false

func zoom(p:Node3D,e:InputEvent) -> bool:
	if not numeros.has(p.entree) or not p.joueur.libre: return false
	if not (e is InputEventMouseButton and e.alt_pressed and e.pressed): return false
	if not e.button_index in [MOUSE_BUTTON_WHEEL_UP,MOUSE_BUTTON_WHEEL_DOWN]: return false
	var sens:float=-1. if e.button_index==MOUSE_BUTTON_WHEEL_UP else 1.
	var c:Camera3D=p.joueur.mobile
	c.fov=clampf(c.fov+sens*(.1 if e.shift_pressed else 1.),20.,110.)
	focale_libre=true
	p.jeu.interface.hud.avis("Champ vertical    ·    %.1f°    ·    F   Reprendre la marche"%c.fov,1.35)
	return true

func restituer(j:CharacterBody3D) -> void:
	if not focale_libre: return
	j.mobile.fov=j.camera.fov
	focale_libre=false

func installer(index:Dictionary) -> void:
	lieux.clear()
	numeros.clear()
	portes.clear()
	cles.clear()
	if index.get("format","")!="aincrad.interieurs/1":
		push_error("Répertoire des intérieurs du plateau 001 indisponible")
		return
	for cle:String in index.lieux:
		var plan:Dictionary=index.lieux[cle]
		var id:=int(plan.id)
		if plan.get("format","")!="aincrad.interieur/1" or numeros.has(id) or id<=1000 or id>=1100:
			push_error("Seuil du 001 invalide · "+cle)
			continue
		lieux[cle]=plan
		numeros[id]=cle
	var ids:Array=numeros.keys()
	ids.sort()
	for id:int in ids:
		var cle:String=numeros[id]
		cles.append(cle)
		var d:Dictionary=lieux[cle]
		portes.append(Vector2(d.seuil[0],d.seuil[1]))

func plan_pour(id:int) -> Dictionary:
	return lieux[numeros[id]]

func seuil(id:int) -> Vector3:
	var d:=plan_pour(id)
	return Vector3(d.seuil[0],0.,d.seuil[1])

func proche(p:Node3D, q:Vector3) -> int:
	if p.actif():
		if not numeros.has(p.entree): return -1
		var point:Vector3=q-p.salle.position
		if absf(point.y)>.94 or point.z< -3.76 or point.z>.7: return -1
		return int(p.entree) if absf(point.x)<float(p.plan.get("largeur_sortie",2.4)) else -1
	var ici:=Vector2(q.x,q.z)
	for i in portes.size():
		var delta:=ici-portes[i]
		if delta.length_squared()>64.: continue
		var d:Dictionary=lieux[cles[i]]
		var avant:=Vector2(d.dehors[0],d.dehors[1])
		var distance:=avant.dot(delta)
		if distance< -1.05 or distance>float(d.get("portee",4.48)): continue
		if absf(avant.cross(delta))>float(d.get("largeur_entree",2.44)): continue
		if absf(q.y-p.monde.altitude(seuil(int(d.id)),true))>3.1: continue
		return int(d.id)
	return -1

func indication(p:Node3D, id:int) -> String:
	var d:=plan_pour(id)
	var vue:Vector3=-p.joueur.camera.global_basis.z
	if p.actif():
		if vue.z<.12: return ""
		return "Sortir    ·    "+d.rue
	if vue.dot(Vector3(d.dehors[0],0.,d.dehors[1]))>-.08: return ""
	return "Entrer    ·    "+d.nom

func rejoindre(p:Node3D,id:int,sortie:=false) -> void:
	var d:=plan_pour(id)
	var direction:=Vector3(d.dehors[0],0.,d.dehors[1])
	var pos:=seuil(id)+direction*float(d.recul)
	var angle:=atan2(direction.x,direction.z)
	var voile:float=p.fondu if sortie else 0.
	p.jeu.interface.hud.guide=null
	p.joueur.placer(pos,angle+PI if sortie else angle,-.042)
	p.fondu=voile
	p.jeu.interface.hud.lieu(d.rue if sortie else d.nom)
	if sortie:
		p.jeu.journal.ecrire("sortie_passage",{"repere":id})
	else:
		p.jeu.interface.hud.avis("M   Plan des intérieurs",3.9)

func lieu(d:Dictionary,q:Vector3) -> String:
	var mini:=INF
	var nom:=""
	for t:Array in d.stations:
		var dist:=Vector2(q.x-t[1],q.z-t[2]).length_squared()
		if t.size()>3: dist+=pow(absf(q.y-t[3])*3.3,2.)
		if dist<mini:
			mini=dist
			nom=t[0]
	return nom

static func matiere(d:Dictionary,bruit:Texture2D) -> ShaderMaterial:
	var mat:=ShaderMaterial.new()
	mat.shader=MATIERE
	mat.set_shader_parameter("bruit",bruit)
	mat.set_shader_parameter("lieu",LIEUX.find(d.ambiance))
	if d.ambiance=="fer":
		mat.set_shader_parameter("inscriptions",load(DOSSIER+"inscriptions.png"))
	elif d.ambiance=="douve":
		var f:Array=d.chambre
		mat.set_shader_parameter("baie",Vector3(f[0],f[1],f[2]))
		mat.set_shader_parameter("volume",Vector4(f[3],f[4],f[5],f[6]))
		mat.set_shader_parameter("bloc",Vector3(d.bloc[0],d.bloc[1],d.bloc[2]))
	return mat

static func lumiere(p:Node3D,q:Vector3) -> void:
	if p.plan.ambiance!="douve": return
	var d:Array=p.plan.chambre
	var adaptation:=smoothstep(-2.01,.22,q.x-d[0])*smoothstep(-6.,-2.,-absf(q.z-d[2]))
	var e:Environment=p.joueur.camera.environment
	e.fog_density=.0093*(1.-adaptation)
	e.glow_intensity=.642-.571*adaptation
	p.lanterne.light_energy=(.257 if q.z< -23.1 else .813)*(1.-adaptation)
	p.surface.set_shader_parameter("veille",1. if p.lanterne.visible else .0)

static func ambiance(d:Dictionary) -> Environment:
	var e:=Environment.new()
	var froid:bool=d.ambiance in ["fer","douve"]
	e.background_mode=Environment.BG_COLOR
	e.background_color=Color("111d30" if froid else "dac193")
	e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR
	e.ambient_light_color=Color("a7c8ec" if froid else "f4e3d3")
	e.ambient_light_energy=.412 if froid else .62
	e.reflected_light_source=Environment.REFLECTION_SOURCE_DISABLED
	e.tonemap_mode=Environment.TONE_MAPPER_ACES
	e.tonemap_exposure=1.
	e.tonemap_white=4.
	e.fog_enabled=true
	e.fog_density=.0093 if froid else .003
	e.fog_light_color=Color("749ed1" if froid else "d6b684")
	e.fog_light_energy=.369
	e.fog_sky_affect=0.
	e.glow_enabled=true
	e.glow_intensity=.666
	e.glow_bloom=.048
	e.glow_hdr_threshold=.91
	e.glow_hdr_scale=1.48
	e.glow_blend_mode=Environment.GLOW_BLEND_MODE_ADDITIVE
	if d.ambiance=="douve":
		e.ambient_light_color=Color("aaa7bb")
		e.ambient_light_energy=.139
		e.fog_light_color=Color("35313d")
		e.fog_light_energy=.124
	return e

static func regler(p:Node3D,qualite:int,ombres:bool,soir:float) -> void:
	var e:Environment=p.joueur.camera.environment
	p.surface.set_shader_parameter("qualite",qualite)
	p.surface.set_shader_parameter("soir",soir)
	e.ssao_enabled=qualite>=2
	e.ssao_radius=.885
	e.ssao_intensity=2.33
	e.ssao_detail=.786
	e.glow_enabled=qualite>=1
	e.ssr_enabled=qualite>=3 and p.plan.ambiance in ["fer","douve"]
	e.ssr_max_steps=72 if qualite<4 else 118
	p.lanterne.shadow_enabled=ombres
	p.lanterne.shadow_bias=.046
	p.lanterne.shadow_normal_bias=.53
	p.proche=Vector3.INF

func entrer(p:Node3D,id:int) -> void:
	var cle:String=numeros[id]
	var d:=plan_pour(id)
	p.dossier=DOSSIER
	p._charger(cle,true)
	if not p.banques.has(cle):
		p.dossier="res://art/passages/"
		p.jeu.interface.hud.avis("Intérieur indisponible    ·    Vérifie les fichiers du jeu")
		return
	p.entree=id
	p.site=cle
	p.niveau=0
	p.plan=d
	p.salle=Node3D.new()
	p.salle.name=cle
	p.salle.position=Vector3(d.centre[0],d.centre[1],d.centre[2])
	p.add_child(p.salle)
	p.surface=matiere(d,p.monde.ambiance.bruit)
	for parametre:String in Matieres.PLANS.values():
		p.surface.set_shader_parameter(parametre,p.monde.terre.get_shader_parameter(parametre))
	p._coque(p.banques[cle])
	p.lanterne=p._foyer("ffe3bd",6.58,1.14)
	p.lanterne.visible=p.lampe_allumee
	p.joueur.camera.environment=ambiance(d)
	p.joueur.mobile.environment=p.joueur.camera.environment
	p.regler()
	p.monde.hide()
	p.monde.set_process(false)
	p.joueur.collision_mask=p.COUCHE
	var pied:=Vector3(0.,.082,-float(d.get("accueil",2.29)))
	p.joueur.placer(p.salle.position+pied,0.,float(d.get("regard",.136 if cle=="palais" else -.048)),true)
	p.suivre(p.joueur.camera.global_position,Vector3.ZERO,true)
	p.jeu.interface.hud.guide=null
	p.jeu.son.passage(cle,d)
	p.jeu.interface.hud.lieu(d.nom)
	p.jeu.interface.hud.avis("Tab   Mini-carte    ·    M   Plan    ·    L   Lanterne    ·    E   Sortir au seuil",4.6)
	p.jeu.journal.ecrire("entree_passage",{"site":cle,"repere":id,"plateau":1,"niveau":0})
