extends "res://plateau/pelouses.gd"
## Quatre sommets d’Horunka. Le plan du dessous reste accessible sous chaque
## îlot. Le pas, la pose en vol et les racines se servent des mêmes triangles.
const CELLULE:=6.
const COTE:=1600
var graminees:Dictionary={}
var au_dessus:=false
var sol:Texture2D
var nord:=Vector4.ZERO
var sud:=Vector4.ZERO
var dernier:=Vector3.INF
var arbres:=0
var massifs:=0

func initialiser(lieu: Node3D) -> void:
	name="Balcons"
	monde=lieu
	dossier="res://art/balcons/"
	_pierre()
	for d:Dictionary in monde.ambiance.jardins.values():
		var att: Array=d.centre
		var m: Array=d.axes
		var base:=Basis(Vector3(m[0],0.,m[1]),Vector3(.0,m[2],.0),Vector3(m[3],0.,m[4]))
		d.centre=Vector2(att[0],att[2])
		d.position=Vector3(att[0],att[1],att[2])
		if d.ile.position.distance_to(d.position)>.001 or not d.ile.basis.is_equal_approx(base):
			_erreur("repère de "+str(d.id))
			return
		d.banque=str(d.id).to_lower()
		d.touffes={}
		d.contour=PackedVector2Array()
		for q in d.garde: d.contour.append(Vector2(q[0],q[2]))
		_indexer(d)
		if d.triangles.size()!=4592*3:
			_erreur("%s · %d triangles de sol"%[d.id,d.triangles.size()/3])
			return
		monde.plateau.tables.repartir(d,[])
		arbres+=d.arbres.size()
		massifs+=d.fleurs.size()
		liste.append(d)
		if d.position.z<0.: nord=_paire(nord,d.centre)
		else: sud=_paire(sud,d.centre)
	var donnees:PackedByteArray=monde.plateau._ouvrir("hauts",COTE*COTE*4)
	if donnees.size()!=COTE*COTE*4: return
	sol=ImageTexture.create_from_image(Image.create_from_data(COTE,COTE,false,Image.FORMAT_RGBA8,donnees))
	_relief(monde.ambiance.lointain)
	_relief(monde.ambiance.futaie)

func _paire(p:Vector4,q:Vector2) -> Vector4:
	return Vector4(q.x,q.y,p.z,p.w) if q.x>0. else Vector4(p.x,p.y,q.x,q.y)

func _relief(m:ShaderMaterial) -> void:
	m.set_shader_parameter("sol_balcons",sol)
	m.set_shader_parameter("balcons_nord",nord)
	m.set_shader_parameter("balcons_sud",sud)

func _indexer(d:Dictionary) -> void:
	var tab:Array=d.ile.mesh.surface_get_arrays(0)
	var pts:PackedVector3Array=tab[Mesh.ARRAY_VERTEX]
	var index:PackedInt32Array=tab[Mesh.ARRAY_INDEX]
	var mat:PackedVector2Array=tab[Mesh.ARRAY_TEX_UV2]
	var base:Basis=d.ile.basis
	var zones:Dictionary={}
	var gazon:=PackedVector3Array()
	var pierre:=PackedVector3Array()
	for i in range(0,index.size(),3):
		var nature:=roundi(mat[index[i]].x)
		if nature==28: continue
		var a:=pts[index[i]]
		var b:=pts[index[i+1]]
		var c:=pts[index[i+2]]
		# Godot importe les faces dans l'ordre horaire. Isoler la prairie,
		# sans le repli de mousse des deux dernières couronnes.
		if nature==29:
			var n:=(b-a).cross(c-a)
			if -n.y<=.5*n.length(): continue
			a=base*a
			b=base*b
			c=base*c
			var debut:=gazon.size()
			gazon.append(a)
			gazon.append(b)
			gazon.append(c)
			var coin:=(a.min(b).min(c)/CELLULE).floor()
			var fin:=(a.max(b).max(c)/CELLULE).floor()
			for x in range(int(coin.x),int(fin.x)+1):
				for z in range(int(coin.z),int(fin.z)+1):
					var cle:=Vector2i(x,z)
					if not zones.has(cle): zones[cle]=[]
					zones[cle].append(debut)
		else:
			pierre.append(base*a)
			pierre.append(base*b)
			pierre.append(base*c)
	d.triangles=gazon
	d.zones=zones
	d.pierre=pierre

func _cote(d: Dictionary, p: Vector2) -> float:
	var cle:=Vector2i((p/CELLULE).floor())
	if not d.zones.has(cle): return -INF
	var f:PackedVector3Array=d.triangles
	for i:int in d.zones[cle]:
		var a:=f[i]
		var b:=f[i+1]-a
		var c:=f[i+2]-a
		var dx:=p.x-a.x
		var dz:=p.y-a.z
		var aire:=b.x*c.z-b.z*c.x
		var u:=(dx*c.z-dz*c.x)/aire
		var v:=(dz*b.x-dx*b.z)/aire
		if u>=-.00001 and v>=-.00001 and u+v<=1.00001:
			return float(d.position.y)+a.y+u*b.y+v*c.y
	return -INF

func palier(p: Vector3) -> float:
	var q:=Vector2(p.x,p.z)
	for d in liste:
		if q.distance_squared_to(d.centre)>d.rayon*d.rayon: continue
		var h:=_cote(d,q-d.centre)
		return h if h<=p.y+.593 else -INF
	return -INF

func present(p: Vector3) -> bool:
	return is_finite(palier(p))

func matiere(p:Vector3) -> String:
	var pied:=Vector2(p.x,p.z)
	for d in liste:
		if pied.distance_squared_to(d.centre)>d.rayon*d.rayon: continue
		var point:Vector2=pied-d.centre
		var h:=_cote(d,point)
		if not is_finite(h) or h>p.y+.593: return ""
		# La chaussée reste sous le pied, sans projeter le sol de la plaine.
		var q:=(point-Vector2(d.porte[0],d.porte[2])).rotated(-d.porte[3])
		if Vector2((q.x-.374)/1.561,q.y/1.49).length_squared()<.916: return "pierre"
		if _sentier(point,d.bretelle,.556) or _sentier(pied,d.chemin,.47): return "terre"
		return "herbe"
	return ""

func _sentier(p:Vector2,ligne:Array,rayon:float) -> bool:
	var a:=Vector2(ligne[0][0],ligne[0][1])
	for i in range(1,ligne.size()):
		var b:=Vector2(ligne[i][0],ligne[i][1])
		if p.distance_squared_to(Geometry2D.get_closest_point_to_segment(p,a,b))<=rayon*rayon:
			return true
		a=b
	return false

func nom(p: Vector3) -> String:
	var q:=Vector2(p.x,p.z)
	for d in liste:
		if q.distance_squared_to(d.centre)>d.rayon*d.rayon: continue
		var h:=_cote(d,q-d.centre)
		if p.y>=h-.593 and p.y<h+22.: return d.titre
	return ""

func bord_franchi(p: Vector3) -> bool:
	if p.y<49.: return false
	var q:=Vector2(p.x,p.z)
	for d in liste:
		if q.distance_squared_to(d.centre)>d.rayon*d.rayon: continue
		var s:Vector2=q-d.centre
		# La barre suit la crête. Ne pas déposer le marcheur dans les
		# derniers décimètres de roche à l'extérieur de la rampe.
		var h:=_cote(d,s)
		return is_finite(h) and p.y>=h-.22 and not Geometry2D.is_point_in_polygon(s,d.contour)
	return false

func _distance_appui(_d: Dictionary, pied: Vector3, distance: float) -> float:
	return distance if pied.y>47. else INF

func _coque(b: Node3D, faces: PackedVector3Array, couche: int) -> void:
	var forme:=ConcavePolygonShape3D.new()
	forme.set_faces(faces)
	forme.backface_collision=true
	var c:=CollisionShape3D.new()
	c.shape=forme
	var corps_sol:=StaticBody3D.new()
	corps_sol.collision_mask=0
	corps_sol.collision_layer=couche
	corps_sol.add_child(c)
	b.add_child(corps_sol)

func _completer_appui(d: Dictionary,b: Node3D) -> void:
	_coque(b,d.triangles,1)
	var murs:PackedVector3Array=d.pierre.duplicate()
	for j in d.garde.size():
		var q:Array=d.garde[j]
		var r:Array=d.garde[(j+1)%d.garde.size()]
		var a:=Vector3(q[0],q[1]-.96,q[2])
		var e:=Vector3(r[0],r[1]-.96,r[2])
		var h:=Vector3.UP*2.045
		murs.append_array(PackedVector3Array([a,a+h,e,e,e+h,a+h]))
	_coque(b,murs,2)
	var tiges:=StaticBody3D.new()
	tiges.name="Futaie"
	tiges.collision_layer=2
	tiges.collision_mask=0
	for a in d.arbres:
		var p:Vector3=d.ile.basis*Vector3(a[0],a[1],a[2])
		monde._cylindre(tiges,p+Vector3.UP*(.5*a[8]-.11),a[7],a[8]+.22)
	# Le contrôle de capsule interroge aussi l'intérieur des fûts et piliers
	# lors d'une pose verticale. Une coque de triangles seule serait creuse.
	for q in d.cloches:
		var r:=float(q[3])*minf(d.ile.scale.x,d.ile.scale.z)
		var h:=float(q[4])-float(q[1])+3.
		monde._cylindre(tiges,Vector3(q[0],q[1]-3.+.5*h,q[2]),r,h)
	for q in d.piliers:
		monde._cylindre(tiges,Vector3(q[0],.5*(q[1]+q[3]),q[2]),.29,q[3]-q[1])
	b.add_child(tiges)

func _habiller(d: Dictionary,obj: MeshInstance3D) -> void:
	obj.material_override=monde.enduit
	monde.plateau.tables.planter(d,obj)
	dernier=Vector3.INF

func regler(o: Dictionary) -> void:
	super.regler(o)
	_herbes(graminees,_relief)
	_retirer_tapis(liste)
	dernier=Vector3.INF

func suivre(oeil: Vector3,pied: Vector3,force:=false) -> void:
	var haut:=pied.y>47.
	# La pose juste en dessous d'une île peut conserver exactement le même XZ.
	super.suivre(oeil,pied,force or haut!=au_dessus)
	if haut or au_dessus:
		for m:ShaderMaterial in graminees.values(): m.set_shader_parameter("marcheur",pied)
	au_dessus=haut
	if not force and dernier.distance_squared_to(oeil)<9.: return
	dernier=oeil
	var terrasses:Node3D=monde.plateau.tables
	for d in liste:
		if not objets.has(d.id):
			d.touffes.clear()
			continue
		var vue:Vector3=oeil-d.position
		_gazon(d,vue,graminees)
		var dans_portee:bool=vue.length()<d.rayon+terrasses.fleurs_moyennes+23.
		if not dans_portee and not d.get("proche",false): continue
		d.proche=dans_portee
		terrasses.bosquets(d,objets[d.id],vue)

func bilan() -> Dictionary:
	var chiffres:=super.bilan()
	chiffres.arbres=arbres
	chiffres.massifs=massifs
	chiffres.touffes=0
	for d in liste: chiffres.touffes+=d.touffes.size()
	chiffres.octets_sol=COTE*COTE*4
	return chiffres
