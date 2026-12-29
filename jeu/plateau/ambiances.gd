extends Node3D
## Voiles du premier plateau. Chaque région se retire avant la suivante.
## Les volumes restent en place lors d'un mouvement de tête.

class Voile:
	var source: ShaderMaterial
	var surface: MeshInstance3D
	var centre: Vector2
	var rayon2: float
	var hauteur: float
	var seuil: float
	var plancher: float

var voiles: Array[Voile]
var soir: float

func _poser(nom:String, shader:Shader, centre:Vector2, rayon:float, hauteur:=99., seuil:=-1., plancher:=-1.) -> void:
	var v:=Voile.new()
	v.centre=centre
	v.rayon2=rayon*rayon
	v.hauteur=hauteur
	v.seuil=seuil
	v.plancher=plancher
	v.source=ShaderMaterial.new()
	v.source.shader=shader
	v.source.render_priority=1
	v.surface=MeshInstance3D.new()
	v.surface.name=nom
	v.surface.position=Vector3(centre.x,46.,centre.y)
	v.surface.material_override=v.source
	v.surface.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	v.surface.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	v.surface.extra_cull_margin=rayon+92.
	var plan:=QuadMesh.new()
	plan.size=Vector2(2.,2.)
	v.surface.mesh=plan
	v.surface.visible=false
	add_child(v.surface)
	voiles.append(v)

func creer(bruit:Texture2D) -> void:
	_poser("LueursOuest",preload("res://plateau/contrejour.gdshader"),Vector2(-811.,1760.),659.,94.,.627)
	_poser("Forum",preload("res://plateau/forum.gdshader"),Vector2(2834.,3008.),460.,218.)
	_poser("Halle",preload("res://plateau/bazar.gdshader"),Vector2(2875.83,3536.),61.,43.)
	_poser("Allee",preload("res://plateau/allee.gdshader"),Vector2(3832.,3831.),113.,64.,-1.,-3.)
	_poser("Tilleul",preload("res://plateau/tilleul_air.gdshader"),Vector2(3038.,-3291.),68.,35.)
	_poser("Futaie",preload("res://plateau/penombre.gdshader"),Vector2(2860.,-3919.),73.,22.)
	_poser("Graminees",preload("res://plateau/pres.gdshader"),Vector2(-164.,1761.),264.,58.,-1.,-9.)
	_poser("HauteursDeLaCite",preload("res://plateau/lanternes.gdshader"),Vector2(2834.,5568.),3160.,2390.,-1.,218.)
	for v in voiles:
		v.source.set_shader_parameter("bruit",bruit)

func regler(o:Dictionary, soleil:Vector3) -> void:
	soir=o.soir
	for v in voiles:
		v.source.set_shader_parameter("limite",float(o.horizon))
		v.source.set_shader_parameter("soir",soir)
		v.source.set_shader_parameter("soleil",soleil)

func suivre(oeil:Vector3) -> void:
	var point:=Vector2(oeil.x,oeil.z)
	for v in voiles:
		v.surface.visible=soir>v.seuil and oeil.y>v.plancher and oeil.y<v.hauteur and point.distance_squared_to(v.centre)<v.rayon2
