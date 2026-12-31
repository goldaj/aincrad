extends RefCounted
## Petites graminées sur la triangulation déjà chargée. Les mailles
## partagent le sol, le vent et les distances métriques de la pépinière.
## Le disque entier ne possède aucun fichier de brins individuels.
const Portees=preload("res://rendu/portees.gd")
const PAS=8.
const MARGE=14.
const DENSITE=4.616
var modele:Array[ArrayMesh]=[]
var mat:=ShaderMaterial.new()
var portee:=0.
var pres:=0.
var densite:=1.
var cache:Dictionary={}
var sols:Dictionary={}
var dernier:=Vector3.INF
var racines:=0
var lectures:=0

func _modele(debut:int,fin:int,n:int) -> ArrayMesh:
	# La première couronne se fond dans l'herbe des talus. Les rangs
	# supplémentaires garnissent la touffe au sol, sans échange de maillage.
	var v:=PackedVector3Array()
	var uv:=PackedVector2Array()
	var t:=PackedVector2Array()
	var couleurs:=PackedColorArray()
	var ind:=PackedInt32Array()
	for i in range(debut,fin):
		var angle:=i*2.39996323
		var rayon:=.395*sqrt((i+.14)/17.) if i>=4 else .18*sqrt(i+.14)
		var p:=Vector3(cos(angle),0.,sin(angle))*rayon
		for j in n:
			var a:=angle*1.173+j*2.39996323
			var cote:=Vector3(-sin(a),0.,cos(a))
			var axe:=Vector3(cos(a),0.,sin(a))
			var r:=.5+.5*sin(j*6.93+i*4.374)
			var h:=.616+.414*r
			var base:=p+axe*(.027+.009*j)
			var bout:=base+axe*(.032+.062*r)+Vector3.UP*h
			var milieu:=base.lerp(bout,.57)+Vector3.UP*.096-axe*.018
			var l:=(.012+.006*r) if debut==0 else .009+.003*r
			var k:=v.size()
			if debut==0:
				v.append_array(PackedVector3Array([base-cote*l,base+cote*l,milieu-cote*l*.73,milieu+cote*l*.73,bout]))
				uv.append_array(PackedVector2Array([Vector2(0.,0.),Vector2(1.,0.),Vector2(0.,.61),Vector2(1.,.61),Vector2(.5,1.)]))
				ind.append_array(PackedInt32Array([k,k+1,k+2,k+2,k+1,k+3,k+2,k+3,k+4]))
			else:
				v.append_array(PackedVector3Array([base-cote*l,base+cote*l,bout]))
				uv.append_array(PackedVector2Array([Vector2(0.,0.),Vector2(1.,0.),Vector2(.5,1.)]))
				ind.append_array(PackedInt32Array([k,k+1,k+2]))
			for d in range(k,v.size()):
				t.append(Vector2(r,1. if debut>0 else 0.))
				couleurs.append(Color(.5+.5*cos(a),.5+.5*sin(a),r))
	var a:=[]
	a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX]=v
	a[Mesh.ARRAY_TEX_UV]=uv
	a[Mesh.ARRAY_TEX_UV2]=t
	a[Mesh.ARRAY_COLOR]=couleurs
	a[Mesh.ARRAY_INDEX]=ind
	var m:=ArrayMesh.new()
	m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)
	return m

func preparer(plan:Dictionary) -> void:
	modele=[_modele(0,4,6),_modele(4,17,7)]
	mat.shader=preload("res://plateau/herbiers.gdshader")
	# Index de petits rectangles. Un passage superposé sous le relief
	# n'interdit pas la pousse sur la prairie de surface.
	for lot:Array in plan.empreintes:
		if lot[0]: continue
		for forme:Array in lot[2]:
			var trace:PackedVector2Array=forme[1][0]
			var cadre:=Rect2(trace[0],Vector2.ZERO)
			for p in trace: cadre=cadre.expand(p)
			cadre=cadre.grow(.27)
			for x in range(floori(cadre.position.x/PAS),floori(cadre.end.x/PAS)+1):
				for z in range(floori(cadre.position.y/PAS),floori(cadre.end.y/PAS)+1):
					var adresse:=Vector2i(x,z)
					if not sols.has(adresse): sols[adresse]=[]
					sols[adresse].append([cadre,forme[1]])

func regler(o:Dictionary,source:Vector3) -> void:
	var q:=int(o.vegetation)
	# La couverture disparaît dans l'albédo continu quand une feuille
	# devient plus fine qu'un échantillon de l'écran.
	var detail:=Portees.detail(o)
	pres=minf(o.horizon,[5.3,7.8,10.2,14.6,18.3][q]+minf(8.,detail*.25))
	portee=minf(o.horizon,[13.,19.,27.,36.,51.][q]+minf(24.,detail*.26))
	densite=[.419,.631,.814,.928,1.][q]
	for cle in ["soir","vent"]: mat.set_shader_parameter(cle,o[cle])
	mat.set_shader_parameter("soleil",source)
	mat.set_shader_parameter("limite",float(o.horizon))
	mat.set_shader_parameter("densite",densite)
	mat.set_shader_parameter("pres",pres)
	mat.set_shader_parameter("portee",portee)
	dernier=Vector3.INF

func _occupe(q:Vector2) -> bool:
	var adresse:=Vector2i(floori(q.x/PAS),floori(q.y/PAS))
	if not sols.has(adresse): return false
	for lot:Array in sols[adresse]:
		if not lot[0].has_point(q): continue
		if not Geometry2D.is_point_in_polygon(q,lot[1][0]): continue
		var trou:=false
		for i in range(1,lot[1].size()):
			if Geometry2D.is_point_in_polygon(q,lot[1][i]):
				trou=true
				break
		if not trou: return true
	return false

func _lire(d:Dictionary) -> void:
	# Une arête ne crée jamais deux lots. La maille du barycentre gère
	# toute la face et la marge inclut son sommet le plus éloigné.
	var f:PackedInt32Array=d.indices
	var v:PackedVector3Array=d.sommets
	var uv:PackedVector2Array=d.distances
	var t:={}
	for j in range(0,f.size(),3):
		var a:=v[f[j]]
		var b:=v[f[j+1]]
		var c:=v[f[j+2]]
		if maxf(a.y,maxf(b.y,c.y))<1.43: continue
		if maxf(uv[f[j]].y,maxf(uv[f[j+1]].y,uv[f[j+2]].y))<-.21: continue
		var m:=(a+b+c)*.3333333333
		var cle:=Vector2i(floori(m.x/PAS),floori(m.z/PAS))
		if not t.has(cle): t[cle]=[]
		t[cle].append(j)
	d.herbes=t
	lectures+=1

func _semer(d:Dictionary,triangles:Array,indice:int) -> PackedFloat32Array:
	var g:=RandomNumberGenerator.new()
	var f:PackedInt32Array=d.indices
	var v:PackedVector3Array=d.sommets
	var uv:PackedVector2Array=d.distances
	var valeurs:=PackedFloat32Array()
	for j:int in triangles:
		var a:=v[f[j]]
		var b:=v[f[j+1]]-a
		var c:=v[f[j+2]]-a
		var n:=b.cross(c)
		var surface:=absf(n.y)*.5
		if surface<.0004: continue
		n/=n.y
		var pente:=n.x*n.x+n.z*n.z
		if pente>.452: continue
		var w:=uv[f[j]].y
		var x:=uv[f[j+1]].y-w
		var z:=uv[f[j+2]].y-w
		g.seed=37+indice*91107283+j*75347
		var nombre:=floori(surface*DENSITE+g.randf())
		for i in nombre:
			var u:=sqrt(g.randf())
			var s:=u*g.randf()
			var t:=u-s
			var q:=a+b*s+c*t
			if q.y<1.458 or q.x*q.x+q.z*q.z>4849.6*4849.6: continue
			var chemin:=w+x*s+z*t
			if chemin<-.104: continue
			if absf(q.x+1080.)<18. and absf(q.z+4140.)<18.:
				if absf(q.x+1080.-.11*maxf(0.,q.z+4140.))<1.48 and q.z>-4142.: continue
			if _occupe(Vector2(q.x,q.z)): continue
			var e:=smoothstep(-.121,.694,chemin)*smoothstep(1.415,2.067,q.y)
			e*=1.-smoothstep(.153,.477,pente)
			if e<.106: continue
			var angle:=g.randf()*TAU
			var co:=cos(angle)
			var si:=sin(angle)
			# Les axes latéraux sont tangents à cette face précise, les tiges
			# poussent vers le haut. Éviter les flottements au bord du sentier.
			var soleil:=.502+.255*sin(q.x*.681+q.z*.214)+.144*cos(q.x*2.357-q.z*.816)
			var h:=(.108+.138*soleil+.066*g.randf())*e
			var larg:=.786+g.randf()*.361
			if chemin<1.69: h*=1.14
			valeurs.append_array(PackedFloat32Array([
				co*larg,0.,-si*larg,q.x,
				-(co*n.x+si*n.z)*larg,h,(si*n.x-co*n.z)*larg,q.y-.022,
				si*larg,0.,co*larg,q.z,soleil,minf(1.,chemin*.626),g.randf(),g.randf()]))
	return valeurs

func _lot(actifs:Node3D,plantes:PackedFloat32Array,k:int) -> MultiMeshInstance3D:
	var m:=MultiMesh.new()
	m.transform_format=MultiMesh.TRANSFORM_3D
	m.use_custom_data=true
	m.mesh=modele[k]
	m.instance_count=plantes.size()>>4
	m.buffer=plantes
	var o:=MultiMeshInstance3D.new()
	o.multimesh=m
	o.material_override=mat
	o.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	o.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	o.extra_cull_margin=.57
	actifs.add_child(o)
	return o

func _retirer(cle:Vector3i) -> void:
	var d:Dictionary=cache[cle]
	if is_instance_valid(d.fins): d.fins.queue_free()
	if is_instance_valid(d.larges): d.larges.queue_free()
	racines-=d.valeurs.size()>>4
	cache.erase(cle)

func suspendre() -> void:
	for cle:Vector3i in cache.keys(): _retirer(cle)
	dernier=Vector3.INF

func suivre(actifs:Dictionary,vue:Vector3,pied:Vector3,force:bool) -> void:
	mat.set_shader_parameter("pied",pied)
	if not force and vue.distance_squared_to(dernier)<8.6: return
	dernier=vue
	var oeil:=Vector2(vue.x,vue.z)
	var limite:=portee+MARGE+4.
	var proche:=pres+MARGE+3.1
	var garder:={}
	for id:int in actifs:
		var d:Dictionary=actifs[id]
		var ecart:=(oeil-Vector2(d.centre.x,d.centre.z)).abs()-Vector2.ONE*100.
		if ecart.max(Vector2.ZERO).length_squared()>limite*limite: continue
		if not d.has("herbes"): _lire(d)
		if d.herbes.is_empty(): continue
		var rayon:=ceili(limite/PAS)
		var base:=Vector2i(floori(oeil.x/PAS),floori(oeil.y/PAS))
		for x in range(base.x-rayon,base.x+rayon+1):
			for z in range(base.y-rayon,base.y+rayon+1):
				var case_sol:=Vector2i(x,z)
				if not d.herbes.has(case_sol): continue
				var distance:float=oeil.distance_squared_to((Vector2(x,z)+Vector2(.5,.5))*PAS)
				if distance>limite*limite: continue
				var cle:=Vector3i(x,id,z)
				garder[cle]=true
				if not cache.has(cle):
					var valeurs:=_semer(d,d.herbes[case_sol],id)
					racines+=valeurs.size()>>4
					cache[cle]={"larges":null,"fins":null,"valeurs":valeurs}
				var lot:Dictionary=cache[cle]
				if lot.valeurs.is_empty(): continue
				if not is_instance_valid(lot.larges): lot.larges=_lot(d.noeud,lot.valeurs,0)
				if distance<proche*proche:
					if not is_instance_valid(lot.fins): lot.fins=_lot(d.noeud,lot.valeurs,1)
				elif is_instance_valid(lot.fins):
					lot.fins.queue_free()
					lot.fins=null
	for cle:Vector3i in cache.keys():
		if not garder.has(cle): _retirer(cle)
