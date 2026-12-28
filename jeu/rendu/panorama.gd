extends Node3D

const Portees = preload("res://rendu/portees.gd")

# Les motifs éloignés ont une profondeur et deux faces visibles depuis une caméra aérienne.
var environnement := Environment.new()
var soleil := DirectionalLight3D.new()
var ciel := ShaderMaterial.new()
var eau := preload("res://rendu/fontaine.gd").new()
var cretes := ShaderMaterial.new()
var futaie := ShaderMaterial.new()
var bosquets: Array[MultiMeshInstance3D] = []
var pieds: Array=[]
# Les hautes futaies partagent leurs deux modèles allégés. La porosité
# des rameaux et les couleurs des planches diffèrent selon l'essence.
const TONS_FUTAIE={
	"Chene":Vector3(.746,.583,.724), "Hetre":Vector3(.703,.635,.831),
	"Erable":Vector3(.875,.548,.607), "Charme":Vector3(.499,.589,.754)}
const FONDUS:=Vector2(7.7,17.49)
# Conserver les quatre positions en plan du premier essai. À 1:1, leur
# profil entier et les arbres passent sous la sous-face de la dalle.
const BALCONS={
	1:Vector3(.746,.394,64.7),5:Vector3(.581,.356,62.5),
	9:Vector3(.824,.418,65.),11:Vector3(.516,.327,66.6)}
const ILES = [1,5,9,11]
var balcons: Array[MeshInstance3D] = []
var jardins: Dictionary = {}
var lointain := ShaderMaterial.new()
var bruit: Texture2D
var ombre_actuelle := -1
var reflets:Array[ReflectionProbe]=[]
var heure_reflets:=-1.

var lanternes: Array[OmniLight3D] = []

func _masse_nuageuse() -> void:
	const COTE:=192
	const HAUTEUR:=64
	const COUPE:=COTE*COTE*4
	var donnees:=FileAccess.get_file_as_bytes("res://monde/nuees.bin").decompress(HAUTEUR*COUPE,FileAccess.COMPRESSION_DEFLATE)
	if donnees.size()!=HAUTEUR*COUPE:
		push_error("Volume du ciel illisible")
		return
	var strates:Array[Image]=[]
	for i in HAUTEUR:
		var plan:=Image.create_from_data(COTE,COTE,false,Image.FORMAT_RGBA8,donnees.slice(i*COUPE,(i+1)*COUPE))
		strates.append(plan)
	var volume:=ImageTexture3D.new()
	if volume.create(Image.FORMAT_RGBA8,COTE,COTE,HAUTEUR,false,strates)!=OK:
		push_error("Création du volume du ciel impossible")
		return
	ciel.set_shader_parameter("bancs",volume)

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
	_masse_nuageuse()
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
	_lanternes(points)

func _lanternes(points: Array) -> void:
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

func _eclairage_local(o: Dictionary, detail: float, soir: float) -> void:
	for lampe in lanternes:
		lampe.visible = soir > .01 and o.ombres > 0
		lampe.light_energy = soir*2.12
		lampe.distance_fade_begin = maxf([10.,13.,20.,29.,39.][o.ombres],detail)

func retirer_village() -> void:
	for lampe in lanternes: lampe.free()
	lanternes.clear()
	_reflets(0,heure_reflets)
	eau.retirer()

func restaurer_village(points: Array, o: Dictionary) -> void:
	_lanternes(points)
	_eclairage_local(o,Portees.detail(o),o.soir)
	eau.restaurer()
	eau.regler(o,soleil.global_basis.z)
	if RenderingServer.get_current_rendering_method()=="forward_plus":
		_reflets(Portees.niveau(o),o.soir)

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
	_reflets(niveau if complet and eau.gouttes!=null else 0,soir)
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

func _cascades(ombres: int, detail: float, horizon: float) -> void:
	var nominale: float=[0.,42.,61.,123.,184.][ombres]
	var debut:=.19 if ombres==2 else .08
	soleil.directional_shadow_mode=DirectionalLight3D.SHADOW_PARALLEL_2_SPLITS if ombres<3 else DirectionalLight3D.SHADOW_PARALLEL_4_SPLITS
	soleil.directional_shadow_split_1=debut
	soleil.directional_shadow_split_2=.23
	soleil.directional_shadow_split_3=.52
	soleil.directional_shadow_fade_start=.8
	soleil.directional_shadow_max_distance=nominale
	if ombres==0 or detail<=0.: return
	# Allonger en priorité les cascades lointaines. La taille de l’atlas est
	# finie, garder au premier plan les deux premiers seuils en mètres.
	var portee:=maxf(nominale,minf(horizon,detail*1.12))
	soleil.directional_shadow_fade_start=1. if portee>=horizon else .9
	if portee<=nominale: return
	soleil.directional_shadow_mode=DirectionalLight3D.SHADOW_PARALLEL_4_SPLITS
	soleil.directional_shadow_max_distance=portee
	soleil.directional_shadow_split_1=debut*nominale/portee
	soleil.directional_shadow_split_2=.23*nominale/portee
	soleil.directional_shadow_split_3=maxf(.52*nominale,sqrt(.23*nominale*portee))/portee

func au_dessus_du_plateau(oeil: Vector3, centre: Vector2) -> void:
	# En survol lointain, ne pas accumuler 9 km de brume de plaine.
	var densite:=1.
	if environnement.fog_depth_end>=Portees.SANS_LIMITE:
		var lateral:=Vector2(oeil.x,oeil.z).distance_to(centre)
		densite-=.86*maxf(smoothstep(400.,2800.,absf(oeil.y)),smoothstep(14000.,22500.,lateral))
	if not is_equal_approx(environnement.fog_density,densite):
		environnement.fog_density=densite

func regler(o: Dictionary) -> void:
	var detail:=Portees.detail(o)
	_lumiere_diffuse(Portees.niveau(o),o.soir)
	var soir: float = o.soir
	_eclairage_local(o,detail,soir)
	var dir := Vector3(-.767,.771,.516).normalized().lerp(Vector3(-0.85,0.245,-0.41).normalized(),soir).normalized()
	soleil.look_at(soleil.global_position-dir)
	soleil.light_color = Color("ffedce").lerp(Color("ffb563"),soir)
	soleil.light_energy = lerpf(1.517,1.263,soir)
	soleil.light_angular_distance = .883 if o.ombres>=4 and RenderingServer.get_current_rendering_method()=="forward_plus" else .0
	soleil.shadow_enabled = o.ombres != 0
	_cascades(o.ombres,detail,o.horizon)
	if o.ombres != ombre_actuelle:
		ombre_actuelle = o.ombres
		RenderingServer.directional_shadow_atlas_set_size([1024,2048,2048,4096,8192][o.ombres], true)
	environnement.ambient_light_color = Color("abcaff").lerp(Color("bec3fc"),soir)
	environnement.ambient_light_energy = lerpf(.411,.382,soir)
	environnement.fog_light_color = Color("ccebf6").lerp(Color("ffc18c"),soir)
	environnement.fog_depth_end = float(o.horizon)
	environnement.fog_sun_scatter = lerpf(.026,.096,soir)
	ciel.set_shader_parameter("strates_nues",[30,49,82,102,148][Portees.niveau(o)])
	for m in [ciel,lointain,cretes,futaie]:
		m.set_shader_parameter("soleil",dir)
	for m in [lointain,cretes,futaie]:
		m.set_shader_parameter("limite",float(o.horizon))
	lointain.set_shader_parameter("plein_detail",Portees.portee_shader(detail))
	futaie.set_shader_parameter("plein_detail",Portees.portee_shader(detail))
	futaie.set_shader_parameter("vent",o.vent)
	var distances: Array=[.0,[48.,57.,78.,111.,157.][o.vegetation],[157.,189.,286.,367.,564.][o.vegetation],3450.]
	if detail>0.:
		# Une même borne de 70 × 44 × 70 m pour les trois modèles de la canopée.
		distances[1]=maxf(distances[1],detail+120.)
		distances[2]=maxf(distances[2],distances[1]+94.)
	distances[3]=maxf(3450.,maxf(float(o.horizon)+120.,distances[2]+1.))
	var passages:=Vector2(distances[1],distances[2]) if detail!=Portees.SANS_LIMITE else Vector2(1.e15,1.e15)
	futaie.set_shader_parameter("portees_bois",passages)
	futaie.set_shader_parameter("fondus",FONDUS)
	for arbres in bosquets:
		var niv: int=arbres.get_meta("niveau")
		# Les îlots du panorama restent visibles derrière un horizon fini.
		# Seul le plein détail sans limite remplace aussi leurs deux relais.
		arbres.visible=niv==0 or detail!=Portees.SANS_LIMITE
		# Les bornes natives s'appliquent au centre de la boîte. Inclure
		# chaque houppier dans les deux lots pendant le fondu individuel.
		var ecart:float=arbres.get_meta("deport")
		var avant:=.0 if niv==0 else ecart+FONDUS[niv-1]
		var apres:=.0 if niv==2 else ecart+FONDUS[niv]
		arbres.visibility_range_begin=maxf(.0,distances[niv]-avant)
		arbres.visibility_range_end=Portees.fin_visible(distances[niv+1]+apres)
	for ile in balcons:
		ile.lod_bias=[.64,.77,1.26,1.86,3.8][Portees.niveau(o)]
	eau.regler(o,dir)
	for m in [ciel,lointain,cretes,futaie]:
		m.set_shader_parameter("soir", soir)

func _plantation(ile: MeshInstance3D, couronne: Mesh, groupe: Array, niveau: int, centre: Vector2i) -> void:
	var arbres:=MultiMeshInstance3D.new()
	var lot:=MultiMesh.new()
	lot.transform_format=MultiMesh.TRANSFORM_3D
	lot.mesh=couronne
	lot.use_custom_data=true
	lot.instance_count=groupe.size()
	arbres.multimesh=lot
	arbres.material_override=futaie
	arbres.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if niveau<2 else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	arbres.set_meta("niveau",niveau)
	# Même enveloppe pour les trois distances. En rase-mottes, la lisière
	# la plus proche reste détaillée, même si le centre de l'îlot est loin.
	arbres.custom_aabb=AABB(Vector3(centre.x*48.-11.,-2.,centre.y*48.-11.),Vector3(70.,44.,70.))
	var pivot:=ile.global_transform*arbres.custom_aabb.get_center()
	var ecart:=.0
	for j in groupe.size():
		var a: Array=groupe[j]
		var rayon: float=a[3]
		var reprise:=minf(1.62,ile.scale.x/ile.scale.y)
		var b:=Basis(Vector3.UP,a[4]).scaled(Vector3(rayon,rayon*a[5]*reprise,rayon))
		var pied:=Transform3D(b,Vector3(a[0],a[1],a[2]))
		lot.set_instance_transform(j,pied)
		var pose_monde:=ile.global_transform*pied
		ecart=maxf(ecart,pivot.distance_to(pose_monde*Vector3(0.,2.,0.)))
		var ton:Vector3=TONS_FUTAIE[a[6]]
		if niveau==0: ton=Vector3.ONE
		if niveau==2: ton=ton.lerp(Vector3.ONE,.31)
		lot.set_instance_custom_data(j,Color(ton.x,ton.y,ton.z,float(niveau)))
		if niveau==0: pieds.append([a[6],pose_monde])
	arbres.set_meta("deport",ecart+.06)
	ile.add_child(arbres)
	bosquets.append(arbres)

func hauteurs(modeles: Dictionary,semis: Dictionary) -> void:
	# Le panorama fermé du pilote masquerait les autres régions du plateau.
	if not FileAccess.file_exists("res://monde/plateau.json"):
		var montagnes:=MeshInstance3D.new()
		montagnes.name="Cretes"
		montagnes.mesh=modeles["Horizon"]
		montagnes.material_override=cretes
		montagnes.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
		add_child(montagnes)
	# Le jeu reprend le tirage d'Horunka. Les appuis et les massifs proches
	# sont ajoutés par le plateau à l'approche du lieu.
	for cle in semis.sites:
		var jardin:Dictionary=semis.sites[cle]
		jardin.id=cle
		jardins[int(jardin.indice)]=jardin
	var rng:=RandomNumberGenerator.new()
	rng.seed=5098
	for i in range(13):
		var angle:=i*TAU/13 + rng.randf_range(-.154,.159)
		var d:=rng.randf_range(938.,1843.)
		rng.randf_range(82.,185.)
		rng.randf_range(.706,1.19)
		rng.randf_range(.113,.258) # Ancien tirage de hauteur. Ne pas décaler les suivants.
		var etirement:=rng.randf_range(.809,1.19)
		if i not in ILES: continue
		var ile:=MeshInstance3D.new()
		var volume:Vector3=BALCONS[i]
		ile.position=Vector3(sin(angle)*d,volume.z,-cos(angle)*d)
		ile.name="Balcon_celeste_%02d"%i
		var type:=i%3
		ile.mesh=modeles["Balcon%d"%type]
		ile.material_override=lointain
		ile.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON
		ile.rotation.y=i*2.399
		ile.scale=Vector3(volume.x,volume.y,etirement*volume.x)
		add_child(ile)
		balcons.append(ile)
		var parc:Dictionary=jardins[i]
		parc.ile=ile
		var groupes: Dictionary={}
		for p in parc.arbres:
			var cellule:=Vector2i(floori(p[0]/48.),floori(p[2]/48.))
			if not groupes.has(cellule): groupes[cellule]=[]
			groupes[cellule].append(p)
		for cellule: Vector2i in groupes:
			var groupe: Array=groupes[cellule]
			_plantation(ile,modeles["Loin"],groupe,2,cellule)
			_plantation(ile,modeles["Bois"],groupe,1,cellule)
			var essences:Dictionary={}
			for a in groupe:
				if not essences.has(a[6]): essences[a[6]]=[]
				essences[a[6]].append(a)
			for nom in essences:
				_plantation(ile,modeles[nom],essences[nom],0,cellule)
