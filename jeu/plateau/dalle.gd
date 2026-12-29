extends Node3D
## La surface du premier disque, son dessous et la sous-face vue à 100 m.
## Aucun chargement de sol, arbre ou construction d'un autre plateau.
const CENTRE:=Vector3(2834.,0.,-218.)
const Matieres=preload("res://rendu/matieres.gd")
const Portees=preload("res://rendu/portees.gd")
const TRONCONS:=112
const PAS:=144
const PLAQUE:=576.
const DEMI:=PLAQUE*.5
const RANG:=9
const RAYON_VOUTE:=4950.
# Coupe du retour sous le plafond. Six consoles pour chaque pan angulaire.
# Les deux dernières valeurs règlent le pendage et le retrait entre consoles.
const CONSOLES:=6
const DIVISIONS:=CONSOLES*20
const LEVRE:=[
	[4930.,103.,0.,0.],[4933.5,98.4,.1,0.],[4935.6,98.4,.65,0.],
	[4935.85,97.64,.72,0.],[4937.,97.46,.86,.0],[4937.41,96.3,1.,.0],
	[4941.95,96.3,1.,.32],[4944.7,97.7,.84,.59],[4946.4,97.76,.46,.74],
	[4946.8,98.37,.33,.764],[4949.04,98.38,.26,.896],
	[4950.,99.85,.13,1.],[4950.,103.,.0,1.]]
const PROFIL:=[
	[4998.7,-.26,.0],[5000.02,.024,.004],[5000.31,-.033,.007],[5000.31,-.63,.012],
	[5001.1,-.77,.018],[5001.1,-1.47,.024],[4999.3,-1.97,.03],[4999.3,-5.7,.048],
	[5006.,-7.9,.068],[5008.,-10.87,.084],[5004.,-14.9,.105],[5000.,-15.8,.112],
	[4987.,-29.,.164],[4984.,-48.4,.225],[4993.,-49.3,.238],[4996.,-55.,.267],
	[4996.,-61.85,.286],[4981.,-67.62,.31],[4913.,-95.,.363],[4770.,-127.,.5],
	[4721.,-193.,.621],[4613.,-217.,.747],[4480.,-172.,.818],
	[4200.,-155.,.863],[2950.,-214.,.91],[1230.,-328.,.97],[.01,-474.,1.]]
var monde: Node3D
var ciel:=MeshInstance3D.new()
var plafond:=ShaderMaterial.new()
var crepuscule:=MeshInstance3D.new()
var contrejour:=ShaderMaterial.new()
var couchant:=false
var rebord:=ShaderMaterial.new()
var bandeau:=ShaderMaterial.new()
var corniche: ArrayMesh
var armature: ArrayMesh
var flancs: Dictionary={}
var voute_mobile: PlaneMesh
var voute_fine: PlaneMesh
var voute_lisse: PlaneMesh
var plaques: Dictionary={}
var fines:=0
var detail:=0.
var horizon:=750.
var regard:=Vector3.INF
var poses:=0
var retraits:=0

func initialiser(lieu: Node3D) -> void:
	monde=lieu
	name="Dalle"
	plafond.shader=preload("res://plateau/plafond.gdshader")
	plafond.set_shader_parameter("bruit",monde.ambiance.bruit)
	rebord.shader=preload("res://plateau/ceinture.gdshader")
	rebord.set_shader_parameter("bruit",monde.ambiance.bruit)
	rebord.set_shader_parameter("plateau",monde.plateau.hauteurs)
	for parametre in Matieres.PLANS.values():
		rebord.set_shader_parameter(parametre,monde.terre.get_shader_parameter(parametre))
	voute_mobile=_grille(10006.,256)
	voute_fine=_grille(PLAQUE,192)
	voute_lisse=_grille(PLAQUE,16)
	ciel.position=CENTRE+Vector3.UP*100.
	ciel.name="SousFace"
	ciel.mesh=voute_mobile
	ciel.material_override=plafond
	ciel.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	ciel.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	ciel.extra_cull_margin=16.
	add_child(ciel)
	# Dans le vallon de l'ouest, la nappe de poussière et les ombres
	# portées passent avant les embruns. Les autres régions s'en passent.
	var plan:=QuadMesh.new()
	plan.size=Vector2(2.,2.)
	contrejour.shader=preload("res://plateau/contrejour.gdshader")
	contrejour.set_shader_parameter("bruit",monde.ambiance.bruit)
	contrejour.render_priority=1
	crepuscule.name="LueursOuest"
	crepuscule.position=Vector3(-811.,64.,1760.)
	crepuscule.material_override=contrejour
	crepuscule.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	crepuscule.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	crepuscule.extra_cull_margin=1104.
	crepuscule.mesh=plan
	crepuscule.visible=false
	add_child(crepuscule)
	armature=_profil()
	corniche=_corniche()
	bandeau.shader=preload("res://plateau/corniche.gdshader")
	bandeau.set_shader_parameter("bruit",monde.ambiance.bruit)

func _grille(taille: float, intervalles: int) -> PlaneMesh:
	var plan:=PlaneMesh.new()
	plan.size=Vector2.ONE*taille
	plan.subdivide_depth=intervalles-1
	plan.subdivide_width=intervalles-1
	return plan

func _corniche() -> ArrayMesh:
	# La couronne et les vides entre ses éperons se lisent de profil depuis
	# les deux côtés de la verticale du plafond. Un tronçon est partagé.
	var points:=PackedVector3Array()
	var uv:=PackedVector2Array()
	var triangles:=PackedInt32Array()
	for i in LEVRE.size():
		var ligne:Array=LEVRE[i]
		var rang:=points.size()
		for j in DIVISIONS+1:
			var u:=float(j)/DIVISIONS
			var a:float=(u-.5)*TAU/TRONCONS
			var v:=absf(fposmod(u*CONSOLES,1.)-.5)
			var console:=1.-smoothstep(.064,.207,v)
			var assise:=.48*(1.-smoothstep(.041,.185,v))+.52*(1.-smoothstep(.19,.42,v))
			var r:float=ligne[0]-(1.-assise)*ligne[3]*3.74
			var y:float=ligne[1]-console*ligne[2]*3.25
			points.append(Vector3(cos(a)*r,y,sin(a)*r))
			uv.append(Vector2(u*CONSOLES,i))
			if i==0 or j==DIVISIONS: continue
			var devant:=rang+j
			var arriere:=devant-DIVISIONS-1
			triangles.append_array(PackedInt32Array([arriere,arriere+1,devant,devant,arriere+1,devant+1]))
	var data:=[]
	data.resize(Mesh.ARRAY_MAX)
	data[Mesh.ARRAY_VERTEX]=points
	data[Mesh.ARRAY_TEX_UV]=uv
	data[Mesh.ARRAY_INDEX]=triangles
	var pan:=ArrayMesh.new()
	pan.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,data)
	return pan

func _profil() -> ArrayMesh:
	# La couronne supérieure suit le pas du sol. Le profil de fond est
	# beaucoup moins divisé pour épargner les triangles vus uniquement en vol.
	var sommets:=PackedVector3Array()
	var coord:=PackedVector2Array()
	var indices:=PackedInt32Array()
	var precedent:=0
	for k in PROFIL.size():
		var ligne:Array=PROFIL[k]
		var n:=PAS if k<13 else 48 if k<21 else 12
		var m:=sommets.size()
		for j in n+1:
			var a:float=(float(j)/n-.5)*TAU/TRONCONS
			sommets.append(Vector3(cos(a)*ligne[0],ligne[1],sin(a)*ligne[0]))
			coord.append(Vector2(a,ligne[2]))
		if k>0:
			var q:=int(float(precedent)/n)
			for j in n:
				var p:=m-1-precedent+j*q
				for f in q:
					indices.append_array(PackedInt32Array([m+j,p+f,p+f+1]))
				indices.append_array(PackedInt32Array([m+j,p+q,m+j+1]))
		precedent=n
	_aiguilles(sommets,coord,indices)
	var data:=[]
	data.resize(Mesh.ARRAY_MAX)
	data[Mesh.ARRAY_VERTEX]=sommets
	data[Mesh.ARRAY_TEX_UV]=coord
	data[Mesh.ARRAY_INDEX]=indices
	var m:=ArrayMesh.new()
	m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,data)
	return m

func _aiguilles(v: PackedVector3Array, uv: PackedVector2Array, tris: PackedInt32Array) -> void:
	# Racines logées dans la masse. Les deux files ont des largeurs, axes
	# et déports différents. Le matériau module leur longueur par orientation.
	var rng:=RandomNumberGenerator.new()
	rng.seed=180927
	for i in 15:
		var externe:=i<9
		var n:=rng.randi_range(5,8)
		var r:=rng.randf_range(4620.,4730.) if externe else rng.randf_range(4300.,4540.)
		var a:=((i%9+rng.randf_range(.27,.73))/(9. if externe else 6.)-.5)*TAU/TRONCONS
		var w:=rng.randf_range(8.,25.) if externe else rng.randf_range(19.,48.)
		var u:=rng.randf_range(-.48,.48)
		var axe:=Vector2.from_angle(a)
		var h:=rng.randf_range(185.,342.) if externe else rng.randf_range(159.,306.)
		var saillie:=rng.randf_range(-.66,.65)
		var assise:=v.size()
		for niveau:float in [0.,.411,.698,.894,1.]:
			var taille:float=lerpf(1.31,.048,niveau*niveau)
			for j in n:
				var b:=TAU*j/n+.432+i*2.39
				var rayon:=taille*w*rng.randf_range(.62,1.24)
				var x:float=cos(b)*rayon*1.52+w*saillie*niveau
				var z:float=sin(b)*rayon+w*u*niveau
				var q:Vector2=axe*(r+x)+Vector2(-axe.y,axe.x)*z
				v.append(Vector3(q.x,-47.-h*niveau+rng.randf_range(-4.,4.),q.y))
				uv.append(Vector2(a,1.5+niveau))
			if niveau==0.: continue
			var p:=v.size()-2*n
			for j in n:
				var k:=(j+1)%n
				tris.append_array(PackedInt32Array([p+j,p+j+n,p+k,p+k,p+j+n,p+k+n]))
		for j in range(1,n-1):
			var d:=assise+4*n
			tris.append_array(PackedInt32Array([d,d+j,d+j+1]))

func regler(o: Dictionary) -> void:
	horizon=float(o.horizon)
	detail=Portees.detail(o)
	# Jusqu'à 192 m, le relief et son fondu tiennent sur les 184 pas
	# centraux de la grille mobile. Au-delà, partager des carrés de 576 m.
	var decouper:=detail>192.
	ciel.mesh=null if decouper else voute_mobile
	plafond.set_shader_parameter("decouper",decouper)
	plafond.set_shader_parameter("limite",horizon)
	plafond.set_shader_parameter("plein_detail",Portees.portee_shader(detail))
	rebord.set_shader_parameter("limite",horizon)
	rebord.set_shader_parameter("plein_detail",Portees.portee_shader(detail))
	rebord.set_shader_parameter("qualite",Portees.niveau(o))
	bandeau.set_shader_parameter("limite",horizon)
	bandeau.set_shader_parameter("plein_detail",Portees.portee_shader(detail))
	couchant=o.soir>.627
	contrejour.set_shader_parameter("limite",horizon)
	for m in [plafond,rebord,bandeau,contrejour]:
		m.set_shader_parameter("soir",o.soir)
		m.set_shader_parameter("soleil",monde.ambiance.soleil.global_basis.z)
	regard=Vector3.INF

func _distance(p: Vector2) -> float:
	return (p.abs()-Vector2.ONE*DEMI).max(Vector2.ZERO).length()

func _sous_face(p: Vector2) -> void:
	# En plein détail, tout point à portée conserve le même pas de 3 m
	# qu'au zénith. Les plaques voisines se rejoignent sur une portion
	# déjà plane. Garder 76 m pour le fondu et 22 m pour le déplacement.
	var restes:=plaques.duplicate()
	fines=0
	if detail>192.:
		var etendue:=horizon+126.
		var debut:=Vector2i(((p-Vector2.ONE*etendue)/PLAQUE).floor()).max(Vector2i.ONE*-RANG)
		var fin:=Vector2i(((p+Vector2.ONE*etendue)/PLAQUE).floor()).min(Vector2i.ONE*(RANG-1))
		for i in range(debut.x,fin.x+1):
			for j in range(debut.y,fin.y+1):
				var id:=Vector2i(i,j)
				var centre:=(Vector2(id)+Vector2.ONE*.5)*PLAQUE
				var rayon:=_distance(p-centre)
				if rayon>etendue or _distance(centre)>RAYON_VOUTE: continue
				var m:MeshInstance3D=plaques.get(id)
				if not m:
					m=MeshInstance3D.new()
					m.material_override=plafond
					m.position=Vector3(centre.x,0.,centre.y)
					m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
					m.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
					m.extra_cull_margin=16.
					ciel.add_child(m)
					plaques[id]=m
				var finie:=rayon<=detail+101.
				var grille:=voute_fine if finie else voute_lisse
				if m.mesh!=grille: m.mesh=grille
				if finie: fines+=1
				restes.erase(id)
	for id in restes:
		plaques[id].visible=false
		plaques[id].queue_free()
		plaques.erase(id)

func suivre(oeil: Vector3, _pied: Vector3, force:=false) -> void:
	ciel.visible=oeil.y<104.
	crepuscule.visible=couchant and oeil.y> -1. and oeil.y<94. and (
			Vector2(oeil.x+811.,oeil.z-1760.).length_squared()<659.*659.)
	if not force and regard.distance_squared_to(oeil)<484.: return
	regard=oeil
	var p:=Vector2(oeil.x-CENTRE.x,oeil.z-CENTRE.z)
	if detail>192. or not plaques.is_empty(): _sous_face(p)
	var dessous:=oeil.y< -4.
	var autour:=dessous or p.length()+horizon>=4730.
	if not autour and flancs.is_empty(): return
	for i in TRONCONS:
		var a:=i*TAU/TRONCONS
		var axe:=Vector2.from_angle(a)
		# Le parvis bas de Rēzeru passe sous la cote zéro. Depuis ce parvis
		# ou en vol sous le disque, borner chaque pan par son axe radial.
		var rayon:=clampf(p.dot(axe),0.,5000.) if dessous else 5000.
		var voulu:=autour and p.distance_to(axe*rayon)<=horizon+288.
		if voulu and not flancs.has(i):
			var instance:=MeshInstance3D.new()
			instance.mesh=armature
			instance.material_override=rebord
			instance.position=CENTRE
			instance.rotation.y=-a
			instance.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			instance.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
			instance.extra_cull_margin=247.
			var arrondi:=MeshInstance3D.new()
			arrondi.name="Corniche"
			arrondi.mesh=corniche
			arrondi.material_override=bandeau
			arrondi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			arrondi.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
			instance.add_child(arrondi)
			add_child(instance)
			flancs[i]=instance
			poses+=1
		elif not voulu and flancs.has(i):
			flancs[i].queue_free()
			flancs.erase(i)
			retraits+=1

func bilan() -> Dictionary:
	return {"pans":flancs.size(),"entrees":poses,"sorties":retraits,"sous_face":ciel.visible,
		"plaques":plaques.size(),"plaques_fines":fines}
