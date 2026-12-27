extends Node3D

# Les motifs éloignés ont une profondeur et deux faces visibles depuis une caméra aérienne.
var environnement := Environment.new()
var soleil := DirectionalLight3D.new()
var ciel := ShaderMaterial.new()
var eau := preload("res://rendu/fontaine.gd").new()
var cretes := ShaderMaterial.new()
var futaie := ShaderMaterial.new()
var bosquets: Array[MultiMeshInstance3D] = []
var pieds: Array=[]
# Identifiants dans la première étude. Les points 1 et 5 restent visitables
# aux positions testées en vol. La grande arche 9 et le bosquet 11 ferment l'ouest.
const ILES = [1,5,9,11]
var balcons: Array[MeshInstance3D] = []
var lointain := ShaderMaterial.new()
var bruit: Texture2D
var ombre_actuelle := -1
var reflets:Array[ReflectionProbe]=[]
var heure_reflets:=-1.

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
	lointain.shader = preload("res://rendu/lointain.gdshader")
	lointain.set_shader_parameter("bruit",bruit)
	cretes.shader=preload("res://rendu/cretes.gdshader")
	cretes.set_shader_parameter("bruit",bruit)
	futaie.shader=preload("res://rendu/futaie.gdshader")
	futaie.set_shader_parameter("ecorce",preload("res://art/surfaces/ecorce/albedo.jpg"))
	futaie.set_shader_parameter("feuillage",preload("res://art/feuillage.png"))
	futaie.set_shader_parameter("ramures",preload("res://art/ramures.png"))
	var fond := Sky.new()
	fond.sky_material = ciel
	fond.radiance_size = Sky.RADIANCE_SIZE_64
	fond.process_mode=Sky.PROCESS_MODE_INCREMENTAL
	environnement.background_mode = Environment.BG_SKY
	environnement.sky = fond
	environnement.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	environnement.ambient_light_sky_contribution = 0.0
	environnement.reflected_light_source = Environment.REFLECTION_SOURCE_SKY
	environnement.tonemap_mode = Environment.TONE_MAPPER_AGX
	environnement.tonemap_agx_contrast = 1.36
	environnement.tonemap_agx_white = 3.604
	environnement.tonemap_exposure = 1.444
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
	add_child(eau)
	eau.initialiser(profil,bruit)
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

func _reflets(niveau:int, soir:float) -> void:
	# La capture de chaque face n'est demandée qu'à l'entrée du profil et lors du
	# changement de lumière. Aucune mise à jour continue en fonction du regard.
	if not is_equal_approx(soir,heure_reflets):
		for probe in reflets:
			probe.queue_free()
		reflets.clear()
		heure_reflets=soir
	var lignes:=[ # centre de la boîte, taille, décalage d'observation, intensité
		[Vector3(-3.55,5.55,1.56),Vector3(32.,10.,22.),Vector3(0.,-.97,.51),.927],
		[Vector3(21.33,4.78,-2.61),Vector3(16.,7.,8.88),Vector3(-1.89,-1.03,1.96),1.079],
		[Vector3(-18.34,4.88,5.68),Vector3(8.35,7.,19.),Vector3(2.,-1.11,-.68),.913],
		[Vector3(-37.067,5.53,-18.48),Vector3(23.,10.,16.),Vector3(1.,-1.6,2.2),.881],
	]
	var n:int=[0,0,0,2,4][niveau]
	while reflets.size()>n:
		var r:ReflectionProbe=reflets.pop_back()
		r.queue_free()
	while reflets.size()<n:
		var ligne:Array=lignes[reflets.size()]
		var r:=ReflectionProbe.new()
		r.name="Reflet_%d"%reflets.size()
		r.update_mode=ReflectionProbe.UPDATE_ONCE
		r.position=ligne[0]
		r.size=ligne[1]
		r.origin_offset=ligne[2]
		r.intensity=ligne[3]
		r.max_distance=68.
		r.box_projection=true
		r.blend_distance=1.782
		r.ambient_mode=ReflectionProbe.AMBIENT_DISABLED
		r.enable_shadows=true
		add_child(r)
		reflets.append(r)

func _lumiere_diffuse(niveau: int, soir: float) -> void:
	var complet := RenderingServer.get_current_rendering_method() == "forward_plus"
	# La douceur et les ombres d'angle suivent la qualité. Aucun filtrage variable
	# dans les yeux du casque, même sur une machine capable de lancer le mode PC.
	var e := environnement
	_reflets(niveau if complet else 0,soir)
	# L'ombre de contact est commune. Les rebonds en volume sont réservés au
	# dernier profil de bureau et aux éléments fixes du terrain et des bâtiments.
	e.sdfgi_enabled = complet and niveau >= 4
	e.sdfgi_read_sky_light = true
	e.sdfgi_energy = .993
	e.sdfgi_cascades = 3
	e.sdfgi_min_cell_size = .19
	e.sdfgi_use_occlusion = true
	e.ssr_enabled = complet and niveau>=4
	e.ssr_max_steps=64
	e.ssr_depth_tolerance=.093
	e.ssao_enabled = complet and niveau >= 1
	e.ssao_radius = 1.26
	e.ssao_intensity = 2.95
	e.ssao_power = 2.168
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
	e.glow_intensity = lerpf(.348,.436,soir)
	e.glow_strength = .92
	e.glow_bloom = .024
	e.glow_hdr_threshold = .894
	e.glow_hdr_scale = 1.55
	e.adjustment_enabled = true
	e.adjustment_brightness = .994
	e.adjustment_contrast = 1.064
	e.adjustment_saturation = lerpf(1.27,1.097,soir)
	e.volumetric_fog_enabled = complet and niveau >= 3
	e.volumetric_fog_length = 97.
	e.volumetric_fog_detail_spread = 1.61
	e.volumetric_fog_density = lerpf(.0011,.00241,soir)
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
	var dir := Vector3(-.767,.771,.516).normalized().lerp(Vector3(-0.85,0.245,-0.41).normalized(),soir).normalized()
	soleil.look_at(soleil.global_position-dir)
	soleil.light_color = Color("ffedce").lerp(Color("ffb563"),soir)
	soleil.light_energy = lerpf(1.517,1.263,soir)
	soleil.light_angular_distance = .883 if o.ombres>=4 and RenderingServer.get_current_rendering_method()=="forward_plus" else .0
	soleil.shadow_enabled = o.ombres != 0
	soleil.directional_shadow_mode = DirectionalLight3D.SHADOW_PARALLEL_2_SPLITS if o.ombres < 3 else DirectionalLight3D.SHADOW_PARALLEL_4_SPLITS
	soleil.directional_shadow_split_1 = .19 if o.ombres==2 else .08
	soleil.directional_shadow_max_distance = [0.0,42.0,61.0,123.0,184.0][o.ombres]
	if o.ombres != ombre_actuelle:
		ombre_actuelle = o.ombres
		RenderingServer.directional_shadow_atlas_set_size([1024,2048,2048,4096,8192][o.ombres], true)
	environnement.ambient_light_color = Color("abcaff").lerp(Color("bec3fc"),soir)
	environnement.ambient_light_energy = lerpf(.411,.382,soir)
	environnement.fog_light_color = Color("ccebf6").lerp(Color("ffc18c"),soir)
	environnement.fog_depth_end = float(o.horizon)
	environnement.fog_sun_scatter = lerpf(.026,.096,soir)
	for m in [ciel,lointain,cretes,futaie]:
		m.set_shader_parameter("soleil",dir)
	cretes.set_shader_parameter("limite",float(o.horizon))
	futaie.set_shader_parameter("vent",o.vent)
	var distances: Array=[.0,[48.,57.,78.,111.,157.][o.vegetation],[157.,189.,286.,367.,564.][o.vegetation],3450.]
	for arbres in bosquets:
		var niv: int=arbres.get_meta("niveau")
		arbres.visibility_range_begin=distances[niv]
		arbres.visibility_range_end=distances[niv+1]
	for ile in balcons:
		ile.lod_bias=[.64,.77,1.26,1.86,3.8][o.qualite]
	eau.regler(o,dir)
	for m in [ciel,lointain,cretes,futaie]:
		m.set_shader_parameter("soir", soir)

func _plantation(ile: MeshInstance3D, couronne: Mesh, groupe: Array, niveau: int, centre: Vector2i) -> void:
	var arbres:=MultiMeshInstance3D.new()
	var lot:=MultiMesh.new()
	lot.transform_format=MultiMesh.TRANSFORM_3D
	lot.mesh=couronne
	lot.instance_count=groupe.size()
	arbres.multimesh=lot
	arbres.material_override=futaie
	arbres.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if niveau<2 else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	arbres.set_meta("niveau",niveau)
	# Même enveloppe pour les trois distances. En rase-mottes, la lisière
	# la plus proche reste détaillée, même si le centre de l'îlot est loin.
	arbres.custom_aabb=AABB(Vector3(centre.x*48.-11.,-2.,centre.y*48.-11.),Vector3(70.,44.,70.))
	for j in groupe.size():
		var a: Array=groupe[j]
		var rayon: float=a[3]
		var b:=Basis(Vector3.UP,a[4]).scaled(Vector3(rayon,rayon*a[5],rayon))
		var pied:=Transform3D(b,Vector3(a[0],a[1],a[2]))
		lot.set_instance_transform(j,pied)
		if niveau==0: pieds.append([couronne,ile.global_transform*pied])
	ile.add_child(arbres)
	bosquets.append(arbres)

func hauteurs(modeles: Dictionary,semis: Array) -> void:
	var montagnes:=MeshInstance3D.new()
	montagnes.name="Cretes"
	montagnes.mesh=modeles["Horizon"]
	montagnes.material_override=cretes
	montagnes.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(montagnes)
	# Repères d'horizon sans collision. Les vues proches restent accessibles en vol.
	var rng:=RandomNumberGenerator.new()
	rng.seed=5098
	for i in range(13):
		var angle:=i*TAU/13 + rng.randf_range(-.154,.159)
		var d:=rng.randf_range(938.,1843.)
		var rayon:=rng.randf_range(82.,185.)
		var facteur:=rng.randf_range(.706,1.19)
		var altitude:=maxf(rayon*facteur*.85+82.,d*rng.randf_range(.113,.258))
		var etirement:=rng.randf_range(.809,1.19)
		if i not in ILES: continue
		var ile:=MeshInstance3D.new()
		ile.position=Vector3(sin(angle)*d,altitude,-cos(angle)*d)
		ile.name="Balcon_celeste_%02d"%i
		var type:=i%3
		ile.mesh=modeles["Balcon%d"%type]
		ile.material_override=lointain
		ile.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON
		ile.rotation.y=i*2.399
		ile.scale=Vector3(1.,facteur,etirement)*rayon*.01
		add_child(ile)
		balcons.append(ile)
		var groupes: Dictionary={}
		for p in semis[type]:
			var cellule:=Vector2i(floori(p[0]/48.),floori(p[2]/48.))
			if not groupes.has(cellule): groupes[cellule]=[]
			groupes[cellule].append(p)
		for cellule: Vector2i in groupes:
			var groupe: Array=groupes[cellule]
			_plantation(ile,modeles["Loin"],groupe,2,cellule)
			_plantation(ile,modeles["Bois"],groupe,1,cellule)
			_plantation(ile,modeles["Hetre" if i%2==0 else "Chene"],groupe,0,cellule)
