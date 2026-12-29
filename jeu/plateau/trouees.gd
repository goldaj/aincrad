extends RefCounted
## Petites trouées du vieux bois du 001. Chaque groupe ne conserve que
## deux maillages près de la piste, indépendamment du nombre de rais.

# Coordonnées du pied en X et Z, demi-largeur et énergie relative.
const ENTREES := [
	Vector4(2827.3,-3817.4,2.4,.136), Vector4(2832.9,-3822.7,1.3,.19),
	Vector4(2830.6,-3831.9,3.8,.15), Vector4(2835.7,-3843.1,2.1,.194),
	Vector4(2847.4,-3858.6,2.5,.204), Vector4(2840.1,-3866.9,1.7,.257),
	Vector4(2847.2,-3870.7,3.6,.176), Vector4(2844.3,-3877.1,1.8,.197),
]
const CHEMIN := [
	Vector4(2851.1,-3894.7,2.74,.178), Vector4(2857.4,-3901.2,1.36,.162),
	Vector4(2855.1,-3904.9,2.943,.214), Vector4(2867.2,-3908.1,1.69,.129),
	Vector4(2858.3,-3912.6,1.66,.214), Vector4(2853.7,-3916.5,1.894,.103),
	Vector4(2866.7,-3915.6,1.217,.025), Vector4(2865.01,-3916.7,.47,.039),
	Vector4(2862.6,-3918.2,1.715,.057), Vector4(2858.67,-3921.4,1.526,.101),
	Vector4(2868.2,-3924.3,1.857,.227), Vector4(2878.3,-3922.8,2.73,.251),
	Vector4(2856.1,-3924.25,2.541,.088), Vector4(2851.2,-3926.3,2.57,.196),
	Vector4(2863.36,-3919.512,1.613,.182), Vector4(2861.625,-3920.094,.63,.156),
	Vector4(2862.874,-3916.908,.87,.017), Vector4(2864.544,-3918.856,.626,.071),
	Vector4(2856.3,-3938.4,2.2,.118), Vector4(2864.7,-3942.3,2.86,.221),
	Vector4(2853.1,-3946.41,2.38,.191), Vector4(2857.35,-3953.73,2.7,.223)
]
const LISIERE := [
	Vector4(2854.13,-3970.23,1.611,.179), Vector4(2852.1,-3976.8,3.67,.127),
	Vector4(2849.2,-3987.93,2.27,.21), Vector4(2840.92,-4010.1,1.76,.152),
	Vector4(2833.4,-4025.3,3.3,.171), Vector4(2832.74,-4042.4,1.96,.204)
]
const Rameaux := preload("res://plateau/rameaux.gd")
const GROUPES := [ENTREES,CHEMIN,LISIERE]
const CENTRES := [Vector2(2839.,-3849.),Vector2(2862.,-3926.),Vector2(2843.,-4006.)]
var actifs: Dictionary={}
var dernier:=Vector3.INF
var materiau: ShaderMaterial
var pollen: ShaderMaterial
var soleil:=Vector3.UP
var heure:=0.
var vent:=1.

func regler(axe:Vector3,o:Dictionary) -> void:
	soleil=axe.normalized()
	heure=o.soir
	vent=o.vent
	for objet:Node3D in actifs.values(): objet.queue_free()
	actifs.clear()
	for mat in [materiau,pollen]:
		if mat:
			mat.set_shader_parameter("soir",heure)
			mat.set_shader_parameter("vent",vent)
	dernier=Vector3.INF

func _lot(objet:Node3D,modele:Mesh,mat:ShaderMaterial,n:int) -> MultiMesh:
	var lot:=MultiMesh.new()
	lot.transform_format=MultiMesh.TRANSFORM_3D
	lot.use_custom_data=true
	lot.mesh=modele
	lot.instance_count=n
	var corps:=MultiMeshInstance3D.new()
	corps.multimesh=lot
	corps.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	corps.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	corps.material_override=mat
	corps.extra_cull_margin=1.5
	objet.add_child(corps)
	return lot

func _creer(parent:Node3D,monde:Node3D,id:int) -> void:
	if not materiau:
		materiau=ShaderMaterial.new()
		materiau.shader=preload("res://plateau/clairiere.gdshader")
		materiau.render_priority=3
		pollen=ShaderMaterial.new()
		pollen.shader=preload("res://plateau/pollen.gdshader")
		pollen.render_priority=4
		for mat in [materiau,pollen]:
			mat.set_shader_parameter("soir",heure)
			mat.set_shader_parameter("vent",vent)
	var groupe:=Node3D.new()
	groupe.name="Jours"+str(id)
	parent.add_child(groupe)
	actifs[id]=groupe
	if id==1:
		var peau:ShaderMaterial=parent.matieres[parent.ARBRE]
		var rive:=Vector3(.676,0.,-.737)
		for t:Array in parent.info.get("fourches",[]):
			Rameaux.fourche(groupe,monde,peau,Vector2(t[0],t[1]),rive.rotated(Vector3.UP,1.31 if int(t[6])==647 else 0.)*float(t[2]),t[3],t[4],t[5],int(t[6]))
	var points:Array=GROUPES[id]
	var boite:=BoxMesh.new()
	boite.size=Vector3.ONE*2.
	var rais:=_lot(groupe,boite,materiau,points.size())
	var grille:=QuadMesh.new()
	var nb:=12
	var grains:=_lot(groupe,grille,pollen,points.size()*nb)
	var graine:=RandomNumberGenerator.new()
	graine.seed=90150+id
	var u:=soleil.cross(Vector3.UP).normalized()
	var axes:=Basis(u,soleil,u.cross(soleil))
	for i in points.size():
		var a:Vector4=points[i]
		var pied:=Vector3(a.x,0.,a.y)
		pied.y=monde.altitude(pied)
		var longueur:=graine.randf_range(10.3,14.4)
		var centre:=pied+soleil*longueur*.484
		var taille:=Vector3(a.z,longueur,a.z*.713)
		rais.set_instance_transform(i,Transform3D(axes.scaled_local(taille),centre))
		rais.set_instance_custom_data(i,Color(graine.randf(),a.w,0.,0.))
		for j in nb:
			var p:=pied+soleil*graine.randf_range(.8,8.35)
			p+=Vector3(graine.randf_range(-.8,.8),graine.randf_range(.06,1.16),graine.randf_range(-.8,.8))*a.z
			grains.set_instance_transform(i*nb+j,Transform3D(Basis.IDENTITY,p))
			grains.set_instance_custom_data(i*nb+j,Color(graine.randf(),graine.randf(),graine.randf(),graine.randf()))

func suivre(parent:Node3D,monde:Node3D,oeil:Vector3,force:bool) -> void:
	if not force and oeil.distance_squared_to(dernier)<4.: return
	dernier=oeil
	var ici:=Vector2(oeil.x,oeil.z)
	for i in CENTRES.size():
		var dist:float=ici.distance_squared_to(CENTRES[i])
		if dist<14884. and oeil.y<129. and not actifs.has(i):
			_creer(parent,monde,i)
		elif (dist>18496. or oeil.y>141.) and actifs.has(i):
			actifs[i].queue_free()
			actifs.erase(i)
