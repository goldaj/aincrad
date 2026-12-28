extends Node3D

const Portees = preload("res://rendu/portees.gd")
## L'origine est le pied de l'âtre Blender. Les mouvements restent communs aux deux yeux.

var feu:=MultiMeshInstance3D.new()
var escarbilles:=MultiMeshInstance3D.new()
var volutes:=MultiMeshInstance3D.new()
var lumiere:=OmniLight3D.new()
var retour:=OmniLight3D.new()
var t:=0.
var base:=1.

func installer(bruit:Texture2D) -> void:
	name="Feu"
	lumiere.name="Charbons"
	lumiere.position=Vector3(.021,1.33,-.28)
	lumiere.light_color=Color("ff7e2e")
	lumiere.omni_range=2.77
	lumiere.omni_attenuation=1.376
	lumiere.shadow_bias=.046
	lumiere.shadow_normal_bias=.904
	lumiere.distance_fade_enabled=true
	lumiere.distance_fade_length=6.
	lumiere.distance_fade_shadow=14.
	lumiere.light_bake_mode=Light3D.BAKE_DISABLED
	add_child(lumiere)
	# Sous l'appentis le champ de distance perd une partie du retour du ciel.
	retour.name="Ouverture"
	retour.light_color=Color("cee3ff")
	retour.position=Vector3(-1.69,1.99,-2.564)
	retour.light_bake_mode=Light3D.BAKE_DISABLED
	retour.light_specular=.384
	retour.omni_range=3.967
	retour.omni_attenuation=1.054
	retour.distance_fade_enabled=true
	retour.distance_fade_begin=22.
	retour.distance_fade_length=7.
	add_child(retour)
	grappe(feu,"Flammes",0,25,bruit)
	grappe(escarbilles,"Escarbilles",1,95,bruit)
	grappe(volutes,"Tirage",2,27,bruit)
	for lot in [feu,escarbilles,volutes]: add_child(lot)

static func grappe(objet: MultiMeshInstance3D,nom: String,type:int,nombre:int,bruit:Texture2D) -> void:
	objet.name=nom
	var sphere:=SphereMesh.new()
	sphere.radius=.5
	sphere.height=1.
	sphere.radial_segments=[12,5,10][type]
	sphere.rings=[14,2,7][type]
	var lot:=MultiMesh.new()
	lot.mesh=sphere
	lot.transform_format=MultiMesh.TRANSFORM_3D
	lot.use_custom_data=true
	lot.instance_count=nombre
	var rng:=RandomNumberGenerator.new()
	rng.seed=17797+type*731
	for i in nombre:
		var azimut:=2.399963*i
		# La répartition s'étend sur toute la cuvette même avec peu de particules.
		var r:=.045+.32*sqrt(fposmod(.41421356*i,1.))
		var p:=Vector3(cos(azimut)*r,.965,-.133+sin(azimut)*r*.78)
		if type==2:
			p=Vector3(cos(azimut)*r*.57,6.124,sin(azimut)*r*.57)
		lot.set_instance_transform(i,Transform3D(Basis.IDENTITY,p))
		lot.set_instance_custom_data(i,Color(rng.randf(),rng.randf(),rng.randf(),r))
	objet.multimesh=lot
	var mat:=ShaderMaterial.new()
	mat.shader=preload("res://rendu/foyer.gdshader")
	mat.set_shader_parameter("bruit",bruit)
	mat.set_shader_parameter("famille",type)
	mat.render_priority=3 if type==1 else 1
	objet.material_override=mat
	objet.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	objet.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	objet.custom_aabb=AABB(Vector3(-1.,.839,-1.35),Vector3(2.,1.61,2.1))
	if type==2:
		objet.custom_aabb=AABB(Vector3(-2.,5.8,-1.71),Vector3(13.,6.1,7.2))

func regler(o:Dictionary) -> void:
	var q:=Portees.niveau(o)
	var detail:=Portees.detail(o)
	retour.visible=q>=4 and RenderingServer.get_current_rendering_method()=="forward_plus"
	retour.light_energy=lerpf(.577,.211,o.soir)
	lumiere.distance_fade_begin=maxf([8.,12.,16.,22.,37.][q],detail)
	lumiere.distance_fade_shadow=maxf(14.,detail)
	retour.distance_fade_begin=maxf(22.,detail)
	lumiere.shadow_enabled=o.ombres>=2
	lumiere.shadow_opacity=.84
	base=lerpf(2.09,1.91,o.soir)
	lumiere.light_energy=base
	var groupes:=[feu,escarbilles,volutes]
	var n:=[[7,11,15,21,25],[8,21,44,71,95],[5,8,13,19,27]]
	for i in groupes.size():
		var g:MultiMeshInstance3D=groupes[i]
		g.multimesh.visible_instance_count=n[i][q]
		g.visibility_range_end=Portees.fin_visible(maxf([29.,38.,61.,94.,126.][q]*(2.73 if i==2 else 1.),detail+13.))
		g.visibility_range_end_margin=3.857
		g.material_override.set_shader_parameter("vent",o.vent)
		g.material_override.set_shader_parameter("soir",o.soir)
		g.material_override.set_shader_parameter("densite",sqrt(1.*n[i][2]/n[i][q]))

func _process(delta:float) -> void:
	t=fposmod(t+delta,3600.)
	var danse:=sin(11.9*t+.42*sin(t*4.662))*.121+.052*sin(24.11*t)+.06*cos(3.887*t)
	lumiere.light_energy=base*(1.+danse)
