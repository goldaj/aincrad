extends Node3D

# Les motifs éloignés ont une profondeur et deux faces visibles depuis une caméra aérienne.
var environnement := Environment.new()
var soleil := DirectionalLight3D.new()
var ciel := ShaderMaterial.new()
var eau := ShaderMaterial.new()
var lointain := ShaderMaterial.new()
var bruit: Texture2D
var ombre_actuelle := -1

var lanternes: Array[OmniLight3D] = []

func construire(profil: Dictionary, points: Array) -> void:
	var generateur := FastNoiseLite.new()
	generateur.seed = 43057
	generateur.frequency = 0.012
	generateur.fractal_octaves = 5
	generateur.fractal_gain = 0.51
	var texture := generateur.get_seamless_image(512, 512)
	texture.generate_mipmaps()
	bruit = ImageTexture.create_from_image(texture)
	ciel.shader = preload("res://rendu/ciel.gdshader")
	ciel.set_shader_parameter("bruit", bruit)
	ciel.set_shader_parameter("cumuls",preload("res://art/nuages.png"))
	eau.shader = preload("res://rendu/eau.gdshader")
	eau.set_shader_parameter("bruit", bruit)
	lointain.shader = preload("res://rendu/lointain.gdshader")
	var fond := Sky.new()
	fond.sky_material = ciel
	fond.radiance_size = Sky.RADIANCE_SIZE_32
	environnement.background_mode = Environment.BG_SKY
	environnement.sky = fond
	environnement.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	environnement.ambient_light_sky_contribution = 0.0
	environnement.reflected_light_source = Environment.REFLECTION_SOURCE_DISABLED
	environnement.tonemap_mode = Environment.TONE_MAPPER_LINEAR
	environnement.fog_enabled = true
	environnement.fog_mode = Environment.FOG_MODE_DEPTH
	environnement.fog_sky_affect = 0.0
	environnement.fog_density = 1.0
	environnement.fog_depth_begin = 3.0
	environnement.fog_depth_curve = 0.84
	var monde := WorldEnvironment.new()
	monde.environment = environnement
	add_child(monde)
	soleil.name = "Soleil"
	soleil.shadow_bias = 0.037
	soleil.shadow_normal_bias = 1.35
	soleil.directional_shadow_split_1 = 0.08
	soleil.directional_shadow_split_2 = 0.23
	soleil.directional_shadow_split_3 = 0.52
	soleil.directional_shadow_blend_splits = true
	soleil.shadow_opacity = 0.96
	add_child(soleil)
	_hauteurs()
	_fontaine(profil)
	for point in points:
		var lumiere := OmniLight3D.new()
		lumiere.name = "Lanterne_%02d"%lanternes.size()
		lumiere.position = Vector3(point[0],point[1]-.165,point[2])
		lumiere.light_color = Color("ffac56")
		lumiere.omni_range = 5.85*sqrt(float(point[3]))
		lumiere.omni_attenuation = 1.61
		lumiere.distance_fade_enabled = true
		lumiere.distance_fade_begin = 29.
		lumiere.distance_fade_length = 14.
		lumiere.shadow_enabled = false
		lumiere.visible = false
		add_child(lumiere)
		lanternes.append(lumiere)

func _lumiere_diffuse(niveau: int, soir: float) -> void:
	var complet := RenderingServer.get_current_rendering_method() == "forward_plus"
	# La douceur et les ombres d'angle suivent la qualité. Aucun filtrage variable
	# dans les yeux du casque, même sur une machine capable de lancer le mode PC.
	var e := environnement
	e.ssao_enabled = complet and niveau >= 1
	e.ssao_radius = 1.26
	e.ssao_intensity = 2.92
	e.ssao_power = 1.78
	e.ssao_detail = .76
	e.ssao_light_affect = .66
	e.ssao_sharpness = .83
	e.ssil_enabled = complet and niveau >= 3
	e.ssil_radius = 2.83
	e.ssil_intensity = 1.08
	e.ssil_sharpness = .87
	e.glow_enabled = complet and niveau >= 2
	e.glow_blend_mode = Environment.GLOW_BLEND_MODE_ADDITIVE
	e.glow_normalized = true
	e.glow_intensity = lerpf(.378,.557,soir)
	e.glow_strength = .92
	e.glow_bloom = .032
	e.glow_hdr_threshold = .894
	e.glow_hdr_scale = 1.55
	e.adjustment_enabled = true
	e.adjustment_brightness = 1.02
	e.adjustment_contrast = 1.033
	e.adjustment_saturation = .974
	e.volumetric_fog_enabled = complet and niveau >= 3
	e.volumetric_fog_length = 97.
	e.volumetric_fog_detail_spread = 1.61
	e.volumetric_fog_density = lerpf(.0013,.00265,soir)
	e.volumetric_fog_albedo = Color("ccefff").lerp(Color("ffd8a9"),soir)
	e.volumetric_fog_ambient_inject = .28
	e.volumetric_fog_anisotropy = .666
	e.volumetric_fog_sky_affect = .046

func regler(o: Dictionary) -> void:
	_lumiere_diffuse(o.qualite,o.soir)
	var soir: float = o.soir
	for lampe in lanternes:
		lampe.visible = soir > .01 and o.ombres > 0
		lampe.light_energy = soir*2.12
		lampe.distance_fade_begin = [10.,13.,20.,29.,39.][o.ombres]
	var dir := Vector3(-0.87,0.76,0.38).normalized().lerp(Vector3(-0.85,0.245,-0.41).normalized(),soir).normalized()
	soleil.look_at(soleil.global_position-dir)
	soleil.light_color = Color("fff3db").lerp(Color("ffb563"),soir)
	soleil.light_energy = lerpf(1.15,1.14,soir)
	soleil.shadow_enabled = o.ombres != 0
	soleil.directional_shadow_mode = DirectionalLight3D.SHADOW_PARALLEL_2_SPLITS if o.ombres < 3 else DirectionalLight3D.SHADOW_PARALLEL_4_SPLITS
	soleil.directional_shadow_max_distance = [0.0,42.0,72.0,123.0,184.0][o.ombres]
	if o.ombres != ombre_actuelle:
		ombre_actuelle = o.ombres
		RenderingServer.directional_shadow_atlas_set_size([1024,2048,3072,4096,8192][o.ombres], true)
	environnement.ambient_light_color = Color("b7d3ff").lerp(Color("bec3fc"),soir)
	environnement.ambient_light_energy = lerpf(0.432,0.347,soir)
	environnement.fog_light_color = Color("ccebf6").lerp(Color("ffc18c"),soir)
	environnement.fog_depth_end = float(o.horizon)
	environnement.fog_sun_scatter = lerpf(.026,.096,soir)
	ciel.set_shader_parameter("soleil", dir)
	for m in [ciel,eau,lointain]:
		m.set_shader_parameter("soir", soir)

func _surface(nom: String, st: SurfaceTool, materiau: Material, p: Vector3) -> void:
	var noeud := MeshInstance3D.new()
	noeud.name = nom
	noeud.mesh = st.commit()
	noeud.material_override = materiau
	noeud.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	noeud.position = p
	add_child(noeud)

func _quad(st: SurfaceTool, a: Vector3, b: Vector3, c: Vector3, d: Vector3, ton: Color) -> void:
	st.set_color(ton)
	for v in [a,b,c,a,c,d]:
		st.add_vertex(v)

func _hauteurs() -> void:
	# Signe graphique du ciel des plaines. Aucun point d'intérêt jouable à cet endroit.
	var rng := RandomNumberGenerator.new()
	rng.seed = 5098
	for i in range(13):
		var angle := i*TAU/13 + rng.randf_range(-.172,.163)
		var distance := rng.randf_range(904.0,1878.0)
		var rayon := rng.randf_range(73.0,201.0)
		var facteur := rng.randf_range(.625,1.19)
		var haut_lieu := maxf(rayon*facteur*.84+51.,distance*rng.randf_range(.116,.238))
		var p := Vector3(sin(angle)*distance, haut_lieu, -cos(angle)*distance)
		var st := SurfaceTool.new()
		st.begin(Mesh.PRIMITIVE_TRIANGLES)
		var niveaux := [Vector2(1,0),Vector2(.993,-.019),Vector2(.681,-.066),Vector2(.402,-.124),
						Vector2(.215,-.196),Vector2(.074,-.327),Vector2(.034,-.493),Vector2(.004,-.818)]
		for k in niveaux.size():
			niveaux[k].y *= facteur
		for j in range(44):
			var u := Vector3(cos(j*TAU/44),0,sin(j*TAU/44))
			var v := Vector3(cos((j+1)*TAU/44),0,sin((j+1)*TAU/44))
			var lumiere := .72-.48*u.x+.08*cos(4.0*j)
			_quad(st,Vector3.ZERO,u*rayon,v*rayon,Vector3.ZERO,Color(.165,.318,.146))
			for k in range(niveaux.size()-1):
				var t: Vector2 = niveaux[k]
				var q: Vector2 = niveaux[k+1]
				var a := (u*t.x+Vector3.UP*t.y)*rayon
				var b := (v*t.x+Vector3.UP*t.y)*rayon
				var c := (v*q.x+Vector3.UP*q.y)*rayon
				var d := (u*q.x+Vector3.UP*q.y)*rayon
				var ton := Color(.027,.083,.162).lerp(Color(.147,.373,.404), float(k)/6.0)
				if k == 0:
					ton = Color(.233,.428,.178)
				_quad(st,a,b,c,d,ton*lumiere)
		# Les houppiers et les petits pinacles dépassent du rebord, même vus de dessous.
		for j in range(164):
			var a := rng.randf_range(0, TAU)
			var r := sqrt(rng.randf())*.95
			var centre := Vector3(cos(a),0,sin(a))*r*rayon
			var tour := j%9 == 0
			var haut := (0.072 + pow(rng.randf(),3.4)*.249)*(1.0-.62*r)*rayon
			var taille := rng.randf_range(.018,.056)*rayon*(.56 if tour else 1.0)
			if tour: haut *= 1.24
			for k in range(5):
				var u := Vector3(cos(k*TAU/5.0),0,sin(k*TAU/5.0))*taille
				var v := u.rotated(Vector3.UP,TAU/5.0)
				var h := Vector3.UP*haut
				var ton := Color(.347,.384,.319) if tour else Color(.116,.265,.123)
				var e := .94 if tour else .28
				_quad(st,centre+u,centre+v,centre+v*e+h,centre+u*e+h,ton*(.57+.239*k))
				_quad(st,centre+u*e+h,centre+v*e+h,centre+h*1.16,centre+h*1.16,ton*.8)
		_surface("Balcon_celeste_%02d"%i,st,lointain,p)

func _fontaine(profil: Dictionary) -> void:
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	st.set_normal(Vector3.UP)
	for i in range(48):
		var a := Vector3(cos(i*TAU/48),0,sin(i*TAU/48))
		var b := Vector3(cos((i+1)*TAU/48),0,sin((i+1)*TAU/48))
		for g: Vector2 in [Vector2(2.536,.657),Vector2(.972,1.933)]:
			var p := Vector3.UP*g.y
			_quad(st,p,p+a*g.x,p+b*g.x,p,Color.WHITE)
	for i in range(8):
		var u := Vector3(cos(i*TAU/8),0,sin(i*TAU/8))
		var v := u.cross(Vector3.UP)
		for j in range(10):
			var t := j*.1
			var q := (j+1)*.1
			var a := u*(1.16+.495*t)+Vector3.UP*(1.898+.085*t-1.339*t*t)
			var b := u*(1.16+.495*q)+Vector3.UP*(1.898+.085*q-1.339*q*q)
			for k in range(6):
				var c := (v*cos(k*TAU/6)+u*sin(k*TAU/6))*.04
				var d := (v*cos((k+1)*TAU/6)+u*sin((k+1)*TAU/6))*.04
				_quad(st,a+c,a+d,b+d,b+c,Color.WHITE)
	_surface("Eau",st,eau,Vector3(profil.eau[0],profil.sol,profil.eau[1]))
