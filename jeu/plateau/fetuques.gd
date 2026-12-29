extends RefCounted
## Petits prés à densité métrique. Les cases de six mètres ne conservent
## que les brins du voisinage. La hauteur de la pointe pilote la flexion.

const SOURCE:="res://monde/fetuques.bin"
const ENTETE:=24
const MARGE:=5.8
var f: FileAccess
var cases: Array[Dictionary]=[]
var modele: ArrayMesh
var mat: ShaderMaterial
var portee:=0.
var abondance:=1.
var dernier:=Vector3.INF
var invalide:=false

func _indexer(parent:Node3D) -> void:
	f=FileAccess.open(SOURCE,FileAccess.READ)
	if not f or f.get_buffer(4).get_string_from_ascii()!="PRE1":
		invalide=true
		parent._erreur("index du pré")
		return
	var n:=f.get_32()
	var pos:=8+ENTETE*n
	if n<=0 or pos>f.get_length():
		parent._erreur("nombre de cases du pré")
		invalide=true
		return
	for i in n:
		var x:=f.get_float()
		var z:=f.get_float()
		var bas:=f.get_float()
		var haut:=f.get_float()
		var pieds:=f.get_32()
		var taille:=f.get_32()
		if pieds<=0 or pieds>50000 or taille<=0 or bas>haut:
			parent._erreur("case du pré "+str(i))
			invalide=true
			return
		cases.append({"centre":Vector3(x,.5*(haut+bas),z),"marge":MARGE+.5*(haut-bas),
			"taille":taille,"effectif":pieds,"octet":pos,"objet":null})
		pos+=taille
	if pos!=f.get_length():
		parent._erreur("longueur des prairies")
		invalide=true

# Une section large au pied, deux lèvres et une pointe qui déverse.
# La largeur à mi-hauteur varie pour séparer les lames des arcs plus fins.
func _touffe() -> ArrayMesh:
	var sommets:=PackedVector3Array()
	var uv:=PackedVector2Array()
	var ind:=PackedInt32Array()
	for i in 7:
		var a:=2.39996*i
		var rayon:=Vector3(cos(a),0.,sin(a))
		var cote:=Vector3(-sin(a),0.,cos(a))
		var h:=.645+.42*absf(sin(i*1.871+.314))
		var base:=rayon*(.372-.053*i)
		var sommet:=base+Vector3.UP*h+rayon*(.462-.069*i)
		var milieu:=base*.447+sommet*.553+Vector3.UP*.121-rayon*.07
		var l:=.029+.017*absf(cos(i*1.093))
		var v:=sommets.size()
		sommets.append_array(PackedVector3Array([base-cote*l,base+cote*l,milieu-cote*l*.843,
				milieu+cote*l*.843,sommet]))
		uv.append_array(PackedVector2Array([Vector2(0.,0.),Vector2(1.,0.),
				Vector2(0.,.584),Vector2(1.,.584),Vector2(.5,1.)]))
		ind.append_array(PackedInt32Array([v,v+1,v+2,v+2,v+1,v+3,v+2,v+3,v+4]))
	var tableaux:=[]
	tableaux.resize(Mesh.ARRAY_MAX)
	tableaux[Mesh.ARRAY_VERTEX]=sommets
	tableaux[Mesh.ARRAY_TEX_UV]=uv
	tableaux[Mesh.ARRAY_INDEX]=ind
	var feuille:=ArrayMesh.new()
	feuille.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,tableaux)
	return feuille

func _charger(parent:Node3D,d:Dictionary) -> void:
	f.seek(d.octet)
	var brut:=f.get_buffer(d.taille).decompress(d.effectif*64,FileAccess.COMPRESSION_DEFLATE)
	if brut.size()!=d.effectif*64:
		invalide=true
		parent._erreur("fétuques tronquées")
		return
	if modele==null: modele=_touffe()
	var lot:=MultiMesh.new()
	lot.transform_format=MultiMesh.TRANSFORM_3D
	lot.use_custom_data=true
	lot.mesh=modele
	lot.instance_count=d.effectif
	lot.buffer=brut.to_float32_array()
	lot.visible_instance_count=ceili(d.effectif*abondance)
	var couverture:=MultiMeshInstance3D.new()
	couverture.multimesh=lot
	couverture.material_override=mat
	couverture.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	couverture.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	couverture.extra_cull_margin=.619
	d.objet=couverture
	parent.add_child(couverture)

func regler(o:Dictionary,vue:float,source:Vector3) -> void:
	portee=vue
	abondance=[.366,.53,.772,.914,1.][int(o.vegetation)]
	if mat==null:
		mat=ShaderMaterial.new()
		mat.shader=preload("res://plateau/fetuques.gdshader")
	mat.set_shader_parameter("portee",vue)
	mat.set_shader_parameter("vent",float(o.vent))
	mat.set_shader_parameter("soir",float(o.soir))
	mat.set_shader_parameter("limite",float(o.horizon))
	mat.set_shader_parameter("soleil",source)
	for d in cases:
		if d.objet: d.objet.multimesh.visible_instance_count=ceili(d.effectif*abondance)
	dernier=Vector3.INF

func suivre(parent:Node3D,oeil:Vector3,pied:Vector3,force:bool) -> void:
	if invalide or not mat: return
	mat.set_shader_parameter("pied",pied)
	if not force and oeil.distance_squared_to(dernier)<2.25:return
	if f==null:
		_indexer(parent)
		if invalide:return
	dernier=oeil
	for d in cases:
		var proche:=oeil.distance_squared_to(d.centre)
		var limite:float=d.marge+portee
		if proche<limite*limite and not d.objet:
			_charger(parent,d)
		elif proche>(limite+4.)*(limite+4.) and d.objet:
			d.objet.free()
			d.objet=null
