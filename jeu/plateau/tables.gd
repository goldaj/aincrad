extends "res://plateau/pelouses.gd"
## Au-dessus des prairies, une même verticale possède deux sols. L'altitude
## de départ sépare les promenades et une pose en vol choisit le plan inférieur.
const Chute = preload("res://plateau/chute.gd")
const NIVEAUX = ["Pres","Moyen","Loin"]
var plates: Array[Dictionary] = []
var appui_min := INF
var astres: Array[ShaderMaterial] = []
var cours: Dictionary = {}
var effets: Dictionary = {}
var materiaux: Array[ShaderMaterial] = []
var dernier := Vector3.INF
var arbres_proches := 0.
var arbres_moyens := 0.
var fleurs_proches := 0.
var fleurs_moyennes := 0.
var ombres := false
var qualite_eau := 0
var options: Dictionary

func initialiser(lieu: Node3D) -> void:
	name="Tables"
	monde=lieu
	dossier="res://art/tables/"
	_pierre()
	var guide: Dictionary=monde._json("tables")
	if guide.get("format","")!="aincrad.tables/1":
		_erreur("index des terrasses")
		return
	cours=guide.chutes
	for id:String in ["Lac","Ravin"]:
		strates.set_shader_parameter("pied_"+id.to_lower(),float(cours[id].bas))
	for id: String in guide.sites:
		var d:Dictionary=guide.sites[id]
		d.id=id
		d.centre=Vector2(d.centre[0],d.centre[1])
		d.position=Vector3(d.centre.x,d.y,d.centre.y)
		d.banque=id.to_lower() if d.genre=="table" else "ressauts"
		if d.genre=="table":
			var sol:=ShaderMaterial.new()
			sol.shader=preload("res://plateau/jardin.gdshader")
			sol.set_shader_parameter("bruit",monde.ambiance.bruit)
			for p in Matieres.PLANS.values():
				sol.set_shader_parameter(p,monde.terre.get_shader_parameter(p))
			sol.set_shader_parameter("rayons",Vector2(d.w,d.d))
			sol.set_shader_parameter("jardin",d.get("pres",["Sources","Astronome","Verger"].find(id)))
			d.sol=sol
			d.touffes={}
			d.graminees={}
			repartir(d,d.arbres)
			plates.append(d)
			appui_min=minf(appui_min,float(d.y)-.593)
		liste.append(d)
	var plans:=PackedVector4Array()
	var hauteurs:=Vector3.ZERO
	# Les trois ombres portées sur le sol du plateau restent celles des jardins
	# historiques. Les prairies utilisent seulement les ombres géométriques.
	for id in ["Sources","Astronome","Verger"]:
		var jardin:Dictionary=guide.sites[id]
		var i:=plans.size()
		plans.append(Vector4(jardin.centre.x,jardin.centre.y,jardin.w,jardin.d))
		hauteurs[i]=jardin.y
	monde.terre.set_shader_parameter("plans_jardins",plans)
	monde.terre.set_shader_parameter("niveaux_jardins",hauteurs)

func repartir(d: Dictionary, arbres: Array) -> void:
	d.poses={}
	d.herbacees={}
	for a in d.fleurs: d.herbacees[a[0]]=true
	for a in arbres+d.fleurs:
		var sol:=float(a[7]) if d.herbacees.has(a[0]) and a.size()>7 else 0.
		var pos:=Vector3(a[1],sol,a[2])
		var axes:=Basis(Vector3.UP,a[5]).scaled_local(Vector3(a[3],a[4],a[3]))
		if not d.poses.has(a[0]): d.poses[a[0]]=[]
		d.poses[a[0]].append([Transform3D(axes,pos),Color(1.,1.,1.,a[6])])

func terrasse(p: Vector3) -> Dictionary:
	if p.y<appui_min: return {}
	var ici:=Vector2(p.x,p.z)
	for d in plates:
		if p.y<d.y-.593: continue
		var rayon:Vector2=(ici-d.centre)/Vector2(d.w,d.d)
		if rayon.length_squared()<.994: return d
	return {}

func palier(p: Vector3) -> float:
	var d:=terrasse(p)
	return -INF if d.is_empty() else d.y

func nom(p: Vector3) -> String:
	var d:=terrasse(p)
	if d.is_empty() or p.y>d.y+20.: return ""
	if d.has("titre"): return str(d.titre)
	match str(d.id):
		"Sources": return "Jardin des Sources"
		"Astronome": return "Sphère de cuivre"
		"Verger": return "Verger suspendu"
	return ""

func matiere(p: Vector3) -> String:
	# Les rayons pavés et le tour des terrasses suivent jardin.gdshader.
	var d:=terrasse(p)
	if d.is_empty(): return ""
	if d.has("pres"): return "herbe"
	var loc:Vector2=(Vector2(p.x,p.z)-d.centre)
	var rho:float=(loc/Vector2(d.w,d.d)).length()
	if minf(absf(loc.x),absf(loc.y))<1.42 or absf(absf(loc.x*d.d/d.w)-absf(loc.y))<1.725: return "pierre"
	if absf(rho-.583)*d.d<1.38 or rho>.968: return "pierre"
	match str(d.id):
		"Sources":
			var axe:=loc+Vector2(0.,4.25)
			if axe.length()<11.82 or (absf(loc.x)<5.8 and loc.y>19.1): return "pierre"
			if (loc-Vector2(0.,26.76)).length()<7.82 or (axe.abs()-Vector2(15.8,13.6)).length()<2.28: return "pierre"
		"Verger":
			if absf(loc.x)<11.71 and absf(loc.y)<11.59: return "pierre"
			if Vector2(absf(loc.x)-14.43,loc.y).length()<1.94: return "pierre"
		_:
			if loc.length()<10.16 or (loc.abs()-Vector2(9.2146,9.2146)).length()<2.2: return "pierre"
	return "herbe"

func _completer_appui(d: Dictionary, b: Node3D) -> void:
	if d.genre!="table": return
	var tiges:=StaticBody3D.new()
	tiges.name="Bosquet"
	tiges.collision_layer=2
	tiges.collision_mask=0
	for a in d.arbres:
		var h:=maxf(1.39,a[6]*.671)
		monde._cylindre(tiges,Vector3(a[1],h*.5,a[2]),a[7],h)
	b.add_child(tiges)

func _habiller(d: Dictionary, obj: MeshInstance3D) -> void:
	if d.genre!="table": return
	obj.material_override=monde.enduit
	var sol:=MeshInstance3D.new()
	sol.name="Cour"
	sol.mesh=banques.silhouettes["Sol_"+str(d.id)]
	sol.material_override=d.sol
	obj.add_child(sol)
	planter(d,obj)
	if d.has("astre"):
		var a:Array=d.astre
		for k in 2:
			var luminaire:=MeshInstance3D.new()
			luminaire.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			luminaire.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
			if k==0:
				luminaire.mesh=banques.silhouettes["Astre_"+str(d.id)]
			else:
				var halo:=QuadMesh.new()
				halo.size=Vector2.ONE*float(a[3])*7.49
				luminaire.mesh=halo
				luminaire.position=Vector3(a[0],a[1],a[2])
				luminaire.extra_cull_margin=halo.size.x*.53
			luminaire.material_override=astres[k+2*int(a[5])]
			obj.add_child(luminaire)
	dernier=Vector3.INF

func planter(d: Dictionary, obj: MeshInstance3D) -> void:
	for espece: String in d.poses:
		for i in (2 if d.herbacees.has(espece) else 3):
			var branche:=MultiMeshInstance3D.new()
			branche.name=espece+str(i)
			var m:=MultiMesh.new()
			m.transform_format=MultiMesh.TRANSFORM_3D
			m.use_custom_data=true
			m.mesh=monde.plateau.flore.modeles[espece+"_"+NIVEAUX[i]]
			m.instance_count=d.poses[espece].size()
			m.visible_instance_count=0
			branche.multimesh=m
			branche.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
			branche.extra_cull_margin=3.
			obj.add_child(branche)

func bosquets(d: Dictionary, obj: MeshInstance3D, position_vue: Vector3) -> void:
	for espece:String in d.poses:
		var lots:Array[MultiMesh]=[]
		var massif:bool=d.herbacees.has(espece)
		for i in (2 if massif else 3):
			var arbre:MultiMeshInstance3D=obj.get_node(espece+str(i))
			arbre.material_override=materiaux[0 if massif else i]
			arbre.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if i<2 and ombres else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			lots.append(arbre.multimesh)
		var lignes:=[0,0,0]
		for a in d.poses[espece]:
			var tr:Transform3D=a[0]
			var delta:=position_vue-tr.origin
			delta.y-=clampf(delta.y,0.,a[1].a)
			var dist:=delta.length()-tr.basis.x.length()
			var niveau:=0 if dist<=arbres_proches else 1 if dist<=arbres_moyens else 2
			if massif:
				if dist>fleurs_moyennes: continue
				niveau=0 if dist<=fleurs_proches else 1
			var m:=lots[niveau]
			m.set_instance_transform(lignes[niveau],tr)
			m.set_instance_custom_data(lignes[niveau],a[1])
			lignes[niveau]+=1
		for i in lots.size():
			lots[i].visible_instance_count=lignes[i]

func _plat(m:ShaderMaterial,d:Dictionary) -> void:
	m.set_shader_parameter("plan_jardin",Vector4(d.centre.x,d.centre.y,d.w,d.d))
	m.set_shader_parameter("variete",d.sol.get_shader_parameter("jardin"))

func regler(o: Dictionary) -> void:
	super.regler(o)
	options=o
	if astres.is_empty():
		for i in 4:
			var astre:=ShaderMaterial.new()
			astre.shader=preload("res://plateau/astres.gdshader")
			astre.set_shader_parameter("halo",(i%2)==1)
			astre.set_shader_parameter("croissant",i>=2)
			astre.render_priority=8 if (i%2)==1 else 7
			astres.append(astre)
	for m in astres:
		m.set_shader_parameter("soleil",monde.ambiance.soleil.global_basis.z)
		m.set_shader_parameter("soir",o.soir)
		m.set_shader_parameter("limite",horizon)
	qualite_eau=4 if Portees.detail(o)>0 else Portees.niveau(o)
	for effet:Node3D in effets.values(): effet.regler(o,qualite_eau)
	_retirer_tapis(plates)
	for d in plates:
		_herbes(d.graminees,_plat.bind(d))
		d.sol.set_shader_parameter("plein_detail",Portees.portee_shader(Portees.detail(o)))
		d.sol.set_shader_parameter("qualite",qualite_eau)
		d.sol.set_shader_parameter("limite",horizon)
		d.sol.set_shader_parameter("soleil",monde.ambiance.soleil.global_basis.z)
		d.sol.set_shader_parameter("soir",o.soir)
	ombres=o.ombres>0
	var cascades:float=monde.ambiance.soleil.directional_shadow_max_distance
	monde.terre.set_shader_parameter("ombres_jardins",cascades if ombres else .0)
	var flore:Node3D=monde.plateau.flore
	materiaux.clear()
	for i in 3:
		var mat:ShaderMaterial=flore.matieres[i].duplicate()
		mat.set_shader_parameter("relais",Vector2(-1.,1.e15))
		if i<=1: mat.set_shader_parameter("suspendu",true)
		materiaux.append(mat)
	arbres_proches=Portees.portee_shader(flore.niveaux[0].y)
	arbres_moyens=Portees.portee_shader(flore.niveaux[1].y)
	fleurs_proches=Portees.portee_shader(flore.niveaux[4].y)
	fleurs_moyennes=flore.matieres[5].get_shader_parameter("relais").y
	dernier=Vector3.INF

func suivre(oeil: Vector3, pied: Vector3, force:=false) -> void:
	super.suivre(oeil,pied,force)
	for d in plates:
		if not d.touffes.is_empty() or absf(pied.y-d.y)<2.:
			for m:ShaderMaterial in d.graminees.values(): m.set_shader_parameter("marcheur",pied)
	if not force and dernier.distance_squared_to(oeil)<9.: return
	dernier=oeil
	for d in plates:
		if objets.has(d.id):
			_gazon(d,oeil-d.position,d.graminees)
			bosquets(d,objets[d.id],oeil-d.position)
		else:
			d.touffes.clear()
	for id:String in cours:
		var chute:Dictionary=cours[id]
		var distance:=Vector2(oeil.x,oeil.z).distance_to(Vector2(chute.origine[0],chute.origine[1]))
		if distance<horizon+59. and not effets.has(id):
			var effet:=Chute.new()
			effet.name="Chute_"+id
			add_child(effet)
			effet.construire(chute,monde.ambiance,id)
			effet.regler(options,qualite_eau)
			effets[id]=effet
		if distance>horizon+103. and effets.has(id):
			effets[id].queue_free()
			effets.erase(id)

func bilan() -> Dictionary:
	var chiffres:=super.bilan()
	chiffres.chutes=effets.size()
	chiffres.bosquets=0
	chiffres.fleurs=0
	chiffres.touffes=0
	for d in plates:
		chiffres.touffes+=d.touffes.size()
		if objets.has(d.id):
			chiffres.bosquets+=d.arbres.size()
			chiffres.fleurs+=d.fleurs.size()
	return chiffres
