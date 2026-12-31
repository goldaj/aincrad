extends SceneTree
## Épreuve ciblée du bâti, à lancer sur une copie de travail avec Godot 4.8.
## Le déplacement appelle marche.gd et les secteurs du jeu sans lire d'entrée.
const Bati = preload("res://plateau/bati.gd")
const Monde = preload("res://paysage.gd")
const Marche = preload("res://marche.gd")
const Preferences = preload("res://preferences.gd")
const ORIGINE := Vector3(2834.,0.,-218.)
var pas_physique := 1./Engine.physics_ticks_per_second
var village := Monde.new()
var joueur := Marche.new()
var options := Preferences.BASE.duplicate()
var bati: Bati
var fautes := PackedStringArray()
var controles:=0

func _initialize() -> void:
	_demarrer.call_deferred()

func _verifier(condition: bool,etape: String) -> void:
	controles+=1
	if not condition:
		fautes.append(etape)
		print("ÉCHEC · ",etape)

func _sol(x: float,z: float) -> Vector3:
	var p:=ORIGINE+Vector3(x,0.,z)
	return p+Vector3.UP*village.altitude(p)

func _demarrer() -> void:
	var captures:=""
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--rendus-bati="): captures=arg.trim_prefix("--rendus-bati=")
	if not captures.is_empty():
		var profil:=Preferences.new(true)
		profil.qualite(2)
		profil.appliquer(root,false,true)
	root.add_child(village)
	village.construire()
	village.set_process(false)
	for module in village.plateau.milieux:
		if module is Bati: bati=module
	if not bati:
		bati=Bati.new()
		village.plateau.add_child(bati)
		bati.initialiser(village)
		village.plateau.milieux.append(bati)
	village.regler(options)
	root.add_child(joueur)
	joueur.installer(village,options,false)
	await physics_frame
	if bati.erreurs or village.plateau.erreurs:
		push_error("Chargement de la zone impossible")
		quit(1)
		return
	if not captures.is_empty():
		await _images(captures)
	elif "--theatre" in OS.get_cmdline_user_args():
		await _gradins()
	else:
		await _chargements()
		_repliques()
		await _transitions()
		await _gradins()
		await _perron()
		await _passages()
	_verifier(bati.erreurs==0,"aucune erreur de lecture")
	print("BILAN BÂTI ",JSON.stringify(bati.bilan()))
	print("BILAN ÉCHECS ",JSON.stringify(fautes))
	joueur.queue_free()
	village.queue_free()
	await process_frame
	await process_frame
	quit(0 if fautes.is_empty() else 1)

func _images(dossier: String) -> void:
	# Pose de l'œil et point visé en coordonnées V2 sur le sol local.
	var poses:={
		"01_pno":[-2169.,2216.,1.67,-2106.,2277.,24.],
		"02_galerie":[-2103.,2274.,1.67,-2077.,2315.,3.],
		"03_grand_axe":[-833.,2883.,1.67,-824.,2898.,3.],
		"04_horloge":[28.,3344.,1.67,0.,3280.,21.],
		"05_portail":[-6.,3299.,1.67,0.,3280.,7.],
		"06_palais":[42.,3138.,1.67,0.,2887.,27.],
		"07_marche":[19.,3661.,1.67,33.,3658.,2.],
		"08_cathedrale":[-483.,2916.,1.67,-485.,2800.,24.],
		"09_eglise":[1003.,4066.,1.67,998.,4020.,10.],
		"10_envol":[-247.,3870.,164.,28.,3370.,11.],
		"11_tolbana":[192.,-3054.,1.67,204.,-3073.,5.],
		"12_gradins":[151.,-3128.,1.67,152.,-3144.,2.],
		"13_scene":[154.,-3146.,4.7,152.,-3118.,3.2],
		"14_moulin":[164.,-3084.,1.67,177.,-3105.,11.],
		"15_vallee":[107.,-3004.,47.,196.,-3100.,3.],
		"16_ferme":[421.,-3097.,1.67,429.,-3117.,3.],
		"17_medai":[842.,-448.,1.67,849.,-459.,3.],
		"18_rezeru":[-4051.,2711.,1.67,-4087.,2736.,2.],
		"19_vestiges":[-1601.,-1818.,1.67,-1605.,-1853.,6.],
		"20_laby":[-98.,-3990.,1.67,-83.,-4283.,37.],
		"21_battants":[-82.,-4109.,1.67,-83.,-4133.,10.],
		"22_pne":[1782.763,1960.516,1.67,1810.,1996.,8.],
		"23_rebord":[-1.,4983.,1.67,18.,4996.,1.],
		"24_fontaine":[206.,-3066.,1.67,204.,-3073.,1.6],
		"25_moulin":[162.7,-3087.5,1.67,177.,-3105.,11.],
		"26_palais":[4.,3042.,1.67,0.,2984.,14.],
		"27_peche":[-3343.,2901.,1.67,-3349.,2892.,2.8],
		"28_hangars":[1788.,599.,1.67,1771.,592.5,2.4],
		"29_portique":[200.,-3192.,1.67,200.,-3177.,4.7],
		"30_porte_bois":[-4014.,2689.,1.67,-4032.,2700.,4.],
		"31_tol_pont":[221.,-3083.,1.67,263.,-3083.,1.73],
		"32_tolbana":[205.,-3083.,1.67,261.,-3084.,2.4],
		"33_place_cite":[-10.,3378.,1.67,0.,3280.,12.],
		"34_tol_retour":[259.,-3083.,1.67,208.,-3084.,3.],
		"35_arcades":[-136.,3410.,1.67,-200.,3380.,5.],
		"36_medai":[825.,-450.,1.67,849.,-459.,2.],
		"37_perron":[263.,-3086.,1.67,264.,-3100.,5.],
		"38_tourelle":[262.,-3083.,1.67,273.,-3072.,5.],
		"39_palier":[261.63,-3101.1,5.25,218.,-3083.,2.],
		"40_ferme":[390.,-3097.,1.67,418.,-3112.,4.5],
		"41_pignons":[286.,-3067.,1.67,267.,-3100.,5.],
		"42_torrent":[240.,-3055.,12.7,240.,-3107.,10.],
		"43_astrale":[74.,3196.,1.67,9.,3280.,18.],
		"44_rue":[831.,-437.,1.67,816.,-467.,4.],
		"45_medai_haut":[872.,-386.,32.,816.,-463.,2.],
		"46_tour_est":[-15.,-4136.4,1.67,-36.,-4145.,3.3],
		"47_tour_ouest":[-249.,-4296.,1.67,-229.,-4271.,4.7],
		"48_tour_nord":[-82.,-4446.,1.67,-81.,-4431.,5.3],
		"49_marche_toiles":[27.,3637.,1.67,39.,3637.,1.9],
		"50_marche_pain":[28.,3651.,1.67,38.,3651.,1.7],
		"51_pavement":[-17.,3336.,28.,0.,3280.,0.],
		"52_fanal":[4.,3354.,1.67,14.,3329.,5.],
		"53_galerie":[79.,3097.,1.67,63.,3068.,5.6],
		"54_boulevard":[-1829.,2410.,1.67,-1909.,2369.,9.2],
		"55_verriere":[41.,3037.,1.67,0.,3027.,13.],
		"68_terrasse":[198.4,-3053.,1.67,204.,-3073.,2.14],
		"69_table":[192.1,-3060.,1.67,194.65,-3062.27,.867],
		"70_parasol":[207.54,-3060.,1.67,210.7,-3062.,1.42],
		"71_tilleul":[204.,-3081.,1.67,192.,-3073.,2.95],
		"72_vitrine":[844.93,-451.25,1.67,844.27,-454.3,1.812],
		"73_balance":[853.8,-452.4,1.67,854.17,-455.1,1.609],
		"74_venelle":[828.,-443.,1.67,844.,-455.,1.17],
		"75_medai_rue":[831.,-449.,1.67,813.,-444.,1.761],
		"76_parvis":[-4076.1,2729.2,1.67,-4048.,2713.,3.8],
		"77_revers":[-4101.,2745.,1.67,-4126.,2776.,3.47],
		"78_passage":[-4082.,2734.,1.67,-4076.,2754.,4.31],
		"79_passage":[-4082.,2734.,1.67,-4103.,2722.,4.22],
		"80_grenier":[-4112.,2761.,1.67,-4103.,2778.,4.381],
		"81_falaise":[-4112.,2761.,1.67,-4133.,2743.,3.652],
		"82_haut":[-4068.,2728.,35.,-4072.,2726.,0.],
		"83_cloche":[-4056.,2711.,1.67,-4037.,2725.,5.362],
		"84_lauzes":[-4056.,2711.,1.67,-4057.,2694.,4.3],
		"85_pignon":[-4071.,2728.,1.67,-4052.,2750.,4.3],
		"86_cave":[-4071.,2728.,1.67,-4087.,2701.,4.3],
		"87_pave":[-4100.,2720.,1.67,-4103.6,2716.,2.1],
		"88_armurerie":[-204.,3634.47,1.67,-202.,3628.,2.08],
		"89_auberge":[-145.,3532.,1.67,-139.,3517.,4.18],
		"90_occasion":[1074.,3608.,1.67,1086.,3613.,2.82],
		"91_premiere":[-1843.,2374.,1.67,-1847.,2363.,2.68],
		"92_deuxieme":[-1805.24,2394.,1.67,-1810.,2383.,2.74],
		"93_visavis":[-1751.,2435.,1.67,-1746.,2418.,3.18],
		"94_ruelle":[-1792.,2456.,1.67,-1800.,2470.,3.81],
		"95_fanaux":[-1816.,2413.,1.67,-1760.,2440.,2.31],
		"96_commerce":[-1747.,2464.,1.67,-1752.,2476.,1.76],
		"97_puits":[356.,3028.,1.67,345.,3021.,1.33],
		"98_porte_nord":[0.,1647.,1.67,0.,1356.,5.72],
		"99_vue_sud":[0.,3674.,1.67,0.,3280.,5.44],
		"100_cadran":[-1852.5896,2366.8509,1.67,-1850.5045,2363.0968,1.676],
		"101_pain":[-1814.9233,2387.4778,1.67,-1812.9538,2383.6618,1.676],
		"102_drap":[-1751.9036,2422.4112,1.67,-1749.9556,2418.5843,1.676],
		"103_poterie":[-1793.1876,2469.8253,1.67,-1796.9596,2471.8777,1.676],
		"104_livres":[-1745.617,2475.9758,1.67,-1749.4046,2477.9991,1.676],
		"105_armes":[-207,3632.12,1.67,-205,3628.32,1.676],
		"106_auberge":[-144,3520.12,1.67,-142,3516.32,1.676],
		"107_occasion":[1083.38,3608,1.67,1087.18,3610,1.676],
		"108_E03937_lateral":[-1851.019,2365.21,1.67,-1830.,2365.,1.915],
		"109_E04059_pain":[-1804.2,2386.73,1.67,-1804.,2383.44,1.598],
		"110_Auberge_entree":[-138.,3523.,1.67,-139.,3516.,2.64],
		"111_Occasion_acces":[1083.,3623.,1.67,1087.3,3619.3,1.624],
		"112_Armes_pignon":[-201.,3651.,1.67,-202.,3628.,4.133],
		"113_Armes_ecus":[-195.,3631.8,1.67,-196.,3628.,1.801],
		"114_fanaux":[-1837.,2396.,1.67,-1723.,2459.,7.723],
		"115_occasion_arriere":[1109.,3615.,1.67,1102.85,3613.,1.872],
		"116_marche_toiles":[16.,3650.,1.67,38.,3647.,3.174],
		"117_marche_couvertures":[22.,3662.,8.248,36.,3658.,2.893],
		"118_auberge_cour":[-119.,3531.1,1.67,-139.,3516.,4.18],
		"119_horloger":[-1843.,2365.,1.67,-1847.,2363.2,1.821],
		"120_fournil":[-1808.111,2386.27,1.67,-1804.2,2383.44,2.184],
		"121_fruits":[-1651.13,2461.48,1.67,-1644.44,2454.74,2.717],
		"122_cuivres":[-1723.97,2486.46,1.67,-1733.08,2490.50,2.717],
		"123_epices":[-1889.77,2346.20,1.67,-1891.62,2336.80,2.717],
		"124_tete_ouest":[206.,-3083.,1.67,217.,-3083.,.84],
		"125_tete_est":[274.,-3083.,1.67,263.,-3083.,.84],
		"126_cote_ouest":[209.,-3087.5,1.67,216.,-3081.,.52],
		"127_cote_est":[272.,-3087.5,1.67,264.,-3081.,.52],
		"128_pile_ouest":[219.,-3083.,1.91,212.,-3083.,.47],
		"129_pile_est":[261.,-3083.,1.91,268.,-3083.,.47],
		"130_cour_ouest":[210.,-3083.,11.,216.,-3082.,.36],
		"131_cour_est":[270.,-3083.,11.,264.,-3082.,.36],
		"132_marche_ouest":[214.,-3083.,1.67,217.,-3083.,.52],
		"133_marche_est":[266.,-3083.,1.67,263.,-3083.,.52],
		"134_pne_depart":[1810.28,1996.12,1.67,1711.,1727.,1.67],
		"135_pne_sortie":[1794.,1974.99,1.67,1782.63,1960.47,3.8],
		"136_pne_entree":[1782.63,1960.47,1.67,1794.,1974.99,3.4],
		"137_pne_intrados":[1809.81,1984.09,1.67,1794.,1974.99,4.],
		"138_pne_plaine":[1827.34,1981.66,1.67,1800.29,1959.45,4.5],
		"139_pne_retour":[1797.67,2005.18,1.67,1810.28,1996.12,5.],
		"140_pne_aval":[1780.06,2014.01,1.67,1805.,2019.,4.],
		"141_pne_amont":[1804.13,1940.60,1.67,1812.,1971.,3.5],
		"142_pne_ciel":[1864.87,1929.67,67.,1807.,1980.,2.],
		"143_pne_profil":[1730.,1967.,52.,1802.,1968.,8.],
		"144_pne_oblique":[1821.,2059.,35.,1803.,2004.,4.],
		"145_pne_riviere":[1815.44,1942.,4.,1811.64,1972.,3.],
		"146_pne_canal":[1800.86,2052.,4.,1805.4,2019.,4.],
		"147_pne_claire":[1809.,1980.,1.67,1812.,1970.,3.3],
		"148_pne_egout":[1790.,2011.,1.67,1804.,2017.,3.2],
		"149_pne_alentours":[1897.35,1905.88,6.,1810.,1996.,27.],
		"150_palais_depart":[-203.8,2995.5,1.67,0.,2887.,1.67],
		"151_palais_ouest":[-178.,2947.,1.67,-161.,2905.,14.],
		"152_palais_est":[186.,2960.,3.5,0.,2887.,12.],
		"153_palais_amont":[-227.,2704.,55.,-40.,2862.,18.],
		"154_palais_plan":[148.,2939.,269.,-64.,2862.,15.],
		"155_palais_cour":[-232.,2988.,68.,-37.,2897.,22.],
		"156_palais_cour_est":[252.,2985.,84.,73.,2893.,22.],
		"157_palais_toits":[-183.,2781.,1.67,-153.,2857.,18.],
		"158_palais_entree":[-125.,3080.,1.67,-90.,2968.,14.],
		"159_palais_douves":[15.,2738.,1.67,-10.,2784.,16.],
		"160_rezeru_depart":[-4027.57,2696.68,1.67,-4072.,2726.,1.67],
		"161_rezeru_arche":[-4103.,2748.,1.67,-4125.,2763.,1.67],
		"162_rezeru_cour":[-4072.,2726.,1.67,-4027.57,2696.68,3.65],
		"163_rezeru_haut":[-4009.,2799.,52.,-4072.,2726.,4.8],
		"164_rezeru_vide":[-4145.,2775.,1.67,-4112.,2755.,3.1],
		"165_rezeru_basse":[-4098.,2744.,1.67,-4087.,2702.,2.9],
		"166_rezeru_place":[-4063.,2713.,1.67,-4085.,2750.,2.45],
		"167_rezeru_portail":[-4048.,2710.,1.67,-4026.,2696.,2.8],
		"168_rezeru_lateral":[-4105.,2675.,25.,-4089.,2746.,3.25],
		"169_rezeru_lisiere":[-4060.,2718.,1.67,-4083.,2735.,1.6],
		"170_sud_depart":[0.,4952.2,1.67,0.,5003.,1.67],
		"171_sud_promenade":[-45.,4991.,1.67,10.,4986.,1.4],
		"172_sud_dalle":[0.,5030.,45.,1.,4945.,18.],
		"173_sud_balcon":[0.,4992.,1.67,3.,4945.,6.],
		"174_sud_bord":[-5.,4987.,1.67,1.,4996.,1.16],
		"175_sud_oblique":[-88.,4905.,124.,18.,4987.,1.5],
		"176_sud_droite":[32.,4986.,1.67,4.,4974.,1.78],
		"177_sud_ciel":[0.,4987.,1.67,0.,4996.,1.25],
		"178_courtines":[-2069.,2223.,17.,-2172.,2260.,11.],
		"179_pn":[104.,1230.,73.,-25.,1345.,12.],
		"180_pno":[-2164.,2297.,86.,-2110.,2270.,12.],
		"181_pn_pied":[.11,1304.,1.67,-22.,1356.,19.],
		"182_pno_pied":[-2103.,2274.,1.67,-2178.,2236.,15.],
		"183_palais_vue":[15.,3158.,1.67,-16.,2910.,47.],
		"184_pne_envers":[1768.7,1943.,1.67,1791.2,1966.,6.],
		"185_pne_trompe":[1798.,1982.5,1.67,1787.,1967.,5.2],
		"186_balcon":[335.847,4371.016,1.67,358.926,4355.903,4.20],
		"187_jardiniere":[350.965,4360.553,1.67,354.811,4356.171,2.40],
		"188_brise":[369.300,4365.922,1.67,367.601,4358.498,3.80],
		"189_oculus":[385.311,4361.721,1.67,374.400,4354.653,3.00],
		"190_nervures":[370.013,4384.347,26.00,360.805,4351.163,5.00],
		"191_serre_porche":[357.494,4363.774,1.67,358.926,4355.903,2.65],
		"192_serre_vue":[356.426,4324.956,1.67,361.074,4344.097,4.00],
		"193_oratoire":[-397.,3232.,1.67,-400.,3205.,6.15],
		"194_vitrail":[-414.,3215.,1.67,-401.,3205.,3.1],
		"195_table":[-391.917,3208.481,1.67,-392.29,3202.47,1.44],
		"196_oratoire_rose":[-397.,3214.,1.67,-399.,3201.,6.47],
		"197_oratoire_flanc":[-374.,3189.,1.67,-388.,3176.,4.47],
		"198_oratoire_clocher":[-456.,3242.,46.,-399.,3180.,9.2],
		"199_oratoire_revers":[-434.,3124.,1.67,-399.,3179.,6.7],
		"200_palais_saillie":[-171.,2899.,1.67,-160.,2905.,5.2],
		"201_palais_angle":[164.,2871.,1.67,159.,2896.,4.],
		"202_balcon_face":[349.347,4384.5,1.67,361.,4351.,4.7],
		"203_galerie_detail":[1804.,1980.,1.67,1794.,1976.,3.8],
		"204_basilique":[471.0,3351.0,1.67,548.0,3362.0,16.64497],
		"205_transept":[491,3351,1.67,501,3356,5.01636],
		"206_transept_est":[614,3347,1.67,592,3348,8.16997],
		"207_chevet":[548,3289,1.67,545,3309,7.94594],
		"208_vestibule":[497.6,3358.2,1.67,501.5,3355.8,2.69402],
		"209_nef":[513,3371,1.67,530,3385,7.97307],
		"210_clocher":[486,3421,1.67,523,3416,12.68976],
		"211_grand_parvis":[566.0,3441.0,1.67,552.0,3427.0,6.46119],
		"212_palais":[132.0,3011.0,1.67,151.0,2977.0,11.57523],
		"213_croisement":[188,3005,1.67,145,2977,15.28230],
		"214_40_ouest":[1191.0,3811.0,1.67,1164.0,3811.0,4.37904],
		"215_pignon":[1177.5,3797,1.67,1172.3,3797,2.30757],
		"216_repetition":[-893.0,4167.0,1.67,-824.0,4219.0,9.00474],
		"217_enfilade":[-828,4216,1.67,-893,4167,9.36637],
		"218_ferme":[425.0,-3091.0,1.67,407.0,-3092.0,3.29689],
		"219_roues":[416,-3103,1.67,414.27,-3097.42,1.18988],
		"220_paille":[422,-3093,1.67,418.38,-3088.19,1.90490],
		"221_ferme_report":[421,-3104,1.67,407,-3092,3.52008],
		"222_charrette":[109.6,3696,1.67,119,3693,0.90673],
		"223_angle_fenetre":[1178,3798,1.67,1171.0,3803.0,2.41163]
	}
	var ident:=56
	for i in 3:
		var porte:=_porte(i)
		var c: Vector3=porte[0]
		var dir: Vector3=porte[1]
		for d in [376.,215.,147.,43.]:
			var o:=c-dir*float(d)
			poses["%02d_porte%d_%d"%[ident,i,d]]=[o.x,o.z,1.67,c.x,c.z,21. if d>50 else 9.]
			ident+=1
	var choix:=PackedStringArray()
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--vues-bati="): choix=arg.trim_prefix("--vues-bati=").split(",")
	DirAccess.make_dir_recursive_absolute(dossier)
	for id: String in poses:
		if not choix.is_empty() and not choix.has(id.get_slice("_",0)): continue
		var v: Array=poses[id]
		var sol:=_sol(v[0],v[1])
		var oeil:=sol+Vector3.UP*float(v[2])
		joueur.position=sol
		joueur.camera.global_position=oeil
		joueur.camera.look_at(_sol(v[3],v[4])+Vector3.UP*float(v[5]))
		village.plateau.suivre(oeil,sol,true)
		village.couvert.suivre(oeil,1./30.)
		for i in 4: await process_frame
		await RenderingServer.frame_post_draw
		var image:=root.get_texture().get_image()
		_verifier(image.save_png(dossier.path_join(id+".png"))==OK,id)
		print("VUE ",id," ",JSON.stringify(bati.bilan()))

func _portee_manuelle(oeil: Vector3,pied: Vector3,en_vol: bool) -> void:
	# Pose forcée à 120 m, plein détail jusqu’à l’horizon, sans marge de
	# maintien. Comparer toutes les enveloppes, y compris les secteurs absents.
	bati.suivre(oeil,pied,true)
	var banques:={}
	var differences:=0
	for i in bati.secteurs.size():
		var b: Array=bati.secteurs[i][1]
		var dx:=maxf(0.,maxf(float(b[0])-oeil.x,oeil.x-float(b[3])))
		var dy:=maxf(0.,maxf(float(b[1])-oeil.y,oeil.y-float(b[4])))
		var dz:=maxf(0.,maxf(float(b[2])-oeil.z,oeil.z-float(b[5])))
		var plan:=Vector2(dx,dz).length()
		if plan<=278.: # 120 + 158 m de préparation
			for cle in bati.ressources[int(bati.secteurs[i][3])]: banques[cle]=true
		var attendu:=-1
		if plan<=171.: # 120 + 45 m de fondu + le pas d’actualisation de 6 m
			attendu=0 if Vector3(dx,dy,dz).length()<=126. else 2
		var actuel:=int(bati.visibles[i].niveau) if bati.visibles.has(i) else -1
		if actuel!=attendu: differences+=1
	var d:=bati.bilan()
	var contexte:="en vol" if en_vol else "en ville"
	_verifier(differences==0 and d.lointains>0,"détail et fondu à 120 m "+contexte)
	_verifier((d.proches==0) if en_vol else (d.proches>0),"plein détail à 120 m "+contexte)
	_verifier(d.banques==banques.size() and bati.palettes.has_all(banques.keys()),
		"préparation à 278 m "+contexte)
	print("HORIZON 120 ",contexte," · ",d.proches," proches, ",d.lointains,
		" silhouettes, ",d.banques," banques, ",differences," écarts")

func _chargements() -> void:
	var origine:=bati.bilan()
	print("Horunka ",JSON.stringify(origine))
	var p:=_sol(202,-3082)
	bati.suivre(p+Vector3.UP*1.67,p,true)
	var a:=bati.bilan()
	print("Tolbana ",JSON.stringify(a))
	_verifier(a.en_attente==0 and a.erreurs==0 and a.en_lecture==0,"pose immédiate")
	_verifier(a.moulins==3 and a.jets==16,"trois moulins et deux fontaines")
	var physiques: Array=bati.contacts.keys()
	var distant:=_sol(-13.,3253.)+Vector3.UP*17.
	bati.suivre(distant,p,true)
	var b:=bati.bilan()
	print("Vol Cité ",JSON.stringify(b))
	_verifier(b.restitutions>a.restitutions and b.moulins==0,"restitution des moulins en vol")
	_verifier(bati.contacts.keys()==physiques,"retour au sol protégé")
	_verifier(b.proches>0 and b.quartier>0 and b.lointains>0,"trois niveaux en ville")
	bati.suivre(p+Vector3.UP*1.67,p,true)
	_verifier(bati.bilan().poses==a.poses,"même scène au retour")
	bati.suivre(Vector3.ZERO,Vector3.ZERO,true)
	var c:=bati.bilan()
	_verifier(c.poses==origine.poses and c.appuis==origine.appuis and c.banques==origine.banques,
		"références d'Horunka restituées")
	var manuel:=options.duplicate()
	manuel.horizon=120
	manuel.detail=-1
	bati.regler(manuel)
	_portee_manuelle(distant,distant,false)
	_portee_manuelle(distant+Vector3.UP*1000.,distant,true)
	bati.regler(options)
	_banques_cite()
	for lieu: Vector3 in [_sol(-83,-4126),_sol(-4061,2720),_sol(841,-453),
			_sol(1775,600),_sol(-3348,2898),_sol(3,3270),_sol(204,-3068)]:
		# Première arrivée, sans secteur précédent dans la couronne de maintien.
		bati.suivre(Vector3.ZERO,Vector3.ZERO,true)
		_verifier(bati.bilan().actifs==0,"départ sans historique "+str(lieu))
		var depart:=Time.get_ticks_msec()
		while Time.get_ticks_msec()-depart<5000:
			bati.suivre(lieu+Vector3.UP*1.67,lieu,false)
			if not bati.bilan().en_attente and not bati.bilan().en_lecture: break
			await process_frame
		var fin:=bati.bilan()
		_verifier(fin.en_attente==0 and fin.en_lecture==0 and fin.poses>0,"lecture de fond "+str(lieu))
		_verifier(fin.entrees-fin.sorties==fin.actifs and fin.entrees_sol-fin.sorties_sol==fin.appuis,
			"restitution "+str(lieu))
		_verifier(fin.lectures-fin.restitutions==fin.banques,"banques "+str(lieu))
		var niveaux:={}
		for i: int in bati.visibles: niveaux[i]=bati.visibles[i].niveau
		bati.suivre(lieu+Vector3.UP*1.67,lieu,true)
		var divergents:=0
		for i: int in bati.visibles:
			if niveaux.get(i,-1)!=bati.visibles[i].niveau: divergents+=1
		_verifier(niveaux.size()==bati.visibles.size() and divergents==0,
			"première lecture et pose fixe "+str(lieu)+" · %d niveaux distincts"%divergents)

func _banques_cite() -> void:
	# À la place, les deux familles sont requises. Elles se dissocient aux
	# entrées occidentales et au sud, puis se retrouvent à la pose centrale.
	for p: Vector2 in [Vector2(0,3280),Vector2(-1420,2600),Vector2(-1250,2800),
			Vector2(-1150,3028),Vector2(0,4960),Vector2(1180,3490),Vector2(0,3280)]:
		var pied:=_sol(p.x,p.y)
		bati.suivre(pied+Vector3.UP*1.67,pied,true)
		var centre:=p.y==3280.
		_verifier(bati.palettes.has("verrieres"),"verrières disponibles "+str(p))
		_verifier(bati.palettes.has("monuments")==centre,"restitution des grandes coupoles "+str(p))
		print("BANQUES CITÉ ",p," · ",bati.palettes.keys())

func _repliques() -> void:
	# Se placer dans la situation d'une arrivée à pied après restitution
	# complète du secteur d'Horunka, puis changer le détail sur place.
	bati.suivre(Vector3.ZERO,Vector3.ZERO,true)
	var source: Node3D=village.ambiance.eau
	var actif:=source.get_child_count()!=0
	if actif: source.retirer()
	var place:=_sol(202,-3082)
	bati.suivre(place+Vector3.UP*1.67,place,true)
	var local:=options.duplicate()
	local.detail=120
	bati.regler(local)
	var gouttes: Array=[]
	var bassins:=[_sol(204,-3073),_sol(149,-3102)]
	var axes:=[_sol(177,-3105),_sol(262,-3138),_sol(123,-3036)]
	for moulin: Node3D in bati.moulins:
		var paire: Array=bati.moulins[moulin]
		var fut: Transform3D=paire[0].translated_local(-Bati.AXE)
		for p: Vector3 in axes:
			if p.distance_to(fut.origin)<.04:
				axes.erase(p)
				break
	_verifier(axes.is_empty(),"trois axes de moulin au pied des fûts")
	for eau: Node3D in bati.fontaines:
		for p: Vector3 in bassins:
			if p.distance_to(eau.global_position)<.04:
				bassins.erase(p)
				break
		_verifier(eau.get_child_count()==3 and eau.gouttes!=null,"réplique de la fontaine")
		if eau.gouttes==null: continue
		_verifier(eau.gouttes.visibility_range_end>=120 and eau.get_child(1).mesh==source.surfaces[1],
			"portée des filets et maillages partagés")
		_verifier(eau.gouttes.multimesh not in gouttes,"gouttes indépendantes")
		gouttes.append(eau.gouttes.multimesh)
	_verifier(bassins.is_empty(),"eau sur chacune des deux vasques")
	_verifier(gouttes.size()==2 and bati.bilan().jets==16 and source.get_child_count()==0,"jets sans Horunka")
	print("BASSINS · ",bati.bilan().jets," jets après le retrait du village")
	bati.suivre(Vector3.ZERO,Vector3.ZERO,true)
	if actif:
		source.restaurer()
		source.regler(options,village.ambiance.soleil.global_basis.z)
	bati.regler(options)

func _porte(i: int) -> Array:
	var c: Vector3=[Vector3(-2106.11,0.,2276.86),Vector3(0.,0.,1347.95),Vector3(1810.28,0.,1996.12)][i]
	var a:=deg_to_rad([-47.6,0.,39.4][i])
	return [c,Vector3(-sin(a),0.,cos(a))]

func _transitions() -> void:
	for i in 3:
		var porte:=_porte(i)
		var c: Vector3=porte[0]
		var dir: Vector3=porte[1]
		var nombre:=0
		for couple in [[376.,2],[215.,1],[147.,0],[43.,0],[147.,0],[215.,1],[376.,2]]:
			var p:=c-dir*float(couple[0])
			var sol:=_sol(p.x,p.z)
			bati.suivre(sol+Vector3.UP*1.67,sol,true)
			var visibles:=PackedStringArray()
			for actif: Dictionary in bati.visibles.values():
				for objet: Node in actif.noeud.get_children():
					if str(objet.name).begins_with("Porte%d_"%i): visibles.append(str(objet.name))
			_verifier(visibles==PackedStringArray(["Porte%d_%d"%[i,couple[1]]]),"relais "+str(i)+" "+str(couple))
			if couple[0]==376.:
				if not nombre: nombre=bati.quantite
				else: _verifier(bati.quantite==nombre,"retour de porte "+str(i))
			await process_frame
		bati.suivre(Vector3.ZERO,Vector3.ZERO,true)
		_verifier(bati.bilan().banques==0 and bati.bilan().appuis==0,"restitution depuis porte "+str(i))
		print("RELAIS PORTE ",i," · ",nombre," poses au départ et au retour")

func _poser(p: Vector3) -> void:
	village.preparer_visite(p)
	joueur.position=p+Vector3.UP*.031
	joueur.pos_sure=joueur.position
	joueur.velocity=Vector3.ZERO
	for i in 10:
		await physics_frame
		joueur.avancer(Vector3.ZERO,Marche.VITESSE,pas_physique)
	_verifier(joueur.is_on_floor(),"départ sur sol "+str(p))

func _avancer(direction: Vector3,limite: float) -> Dictionary:
	var debut:=joueur.position
	var prev:=debut
	var coups:=joueur.nbr_collisions
	var hors_sol:=0
	var chute:=0.
	var ascension:=0.
	var distance:=0.
	var pas:=0
	while distance<limite and pas<ceil(1.47*limite/(Marche.VITESSE*pas_physique))+17:
		await physics_frame
		# Anticiper le freinage avec une marge avant le demi-tour
		# évite que l'élan du dernier pas n'envoie le joueur dans le parapet.
		var vitesse:=clampf(sqrt(42.*(limite-distance)),.36,Marche.VITESSE)
		joueur.avancer(direction,vitesse,pas_physique)
		bati.suivre(joueur.position+Vector3.UP*Marche.YEUX,joueur.position,false)
		pas+=1
		distance=direction.dot(joueur.position-debut)
		if not joueur.is_on_floor(): hors_sol+=1
		chute=maxf(chute,prev.y-joueur.position.y)
		ascension=maxf(ascension,joueur.position.y-prev.y)
		prev=joueur.position
	return {"position":joueur.position,"chocs":joueur.nbr_collisions-coups,"chute":chute,
		"montee":ascension,"hors_sol":hors_sol,"distance":distance,"pas":pas,"sol":joueur.is_on_floor()}

func _gradins() -> void:
	# La répartition des allées est dissymétrique. Reprendre les vrais arcs
	# et l'angle de pose, pas une division régulière de l'hémicycle.
	var o:Array=bati.tribune.origine
	var centre:=Vector3(float(o[0]),float(o[1]),float(o[2]))
	var i:=0
	var longueur:=0.
	var rampe:Array=bati.tribune.rampe
	# L’axe de la capsule ne peut atteindre la mise à plat (20,87 m).
	# Laisser le rayon de 31 cm et 10 cm de marge au parapet intérieur.
	var haut:=21.1-Marche.RAYON-.11
	var glisse:Array=bati.tribune.derive
	for secteur:Array in bati.tribune.secteurs:
		if not secteur[5]: continue
		var a:float=.5*(float(secteur[0])+float(secteur[1]))
		var axe:=Vector2(sin(a)-float(glisse[0]),-cos(a))
		var depart:=(axe*7.79+Vector2.RIGHT*float(glisse[1])*float(glisse[0])).rotated(float(o[3]))
		var vecteur:=axe.rotated(float(o[3])).normalized()
		var dir:=Vector3(vecteur.x,0.,vecteur.y)
		var p:=centre+Vector3(depart.x,0.,depart.y)
		var jusqu_en_haut:=(haut-7.79)*axe.length()
		var pas_max:=Marche.VITESSE*pas_physique*float(rampe[3])/((float(rampe[1])-float(rampe[0]))*axe.length())+.009
		i+=1
		await _poser(p)
		var aller:=await _avancer(dir,jusqu_en_haut)
		var y:=joueur.position.y-centre.y
		var repere:=bati.palier_theatre(joueur.position)
		_verifier(absf(repere-joueur.position.y)<.087,"palier et capsule "+str(i))
		var retour:=await _avancer(-dir,jusqu_en_haut)
		longueur+=aller.distance+retour.distance
		print("Escalier ",i," · ",JSON.stringify([aller,retour]))
		_verifier(y>4.2 and y<4.4 and aller.montee<pas_max and aller.sol,"montée "+str(i))
		_verifier(retour.chute<pas_max and joueur.position.distance_to(p)<.29 and retour.sol,"descente "+str(i))
		_verifier(not aller.hors_sol and not retour.hors_sol and not aller.chocs and not retour.chocs,
			"continuité de marche "+str(i))
	_verifier(i==5,"cinq allées")
	# Traverser les deux portes de l'atelier dans une marche continue, y
	# compris la zone que couvrait auparavant le fond de l'estrade.
	var chemins:={
		"Atelier":[[-11.928,7.99],[-11.928,2.77],[-17.361,2.77]],
		"Pigments":[[-11.928,6.712],[-11.928,3.376],[-10.017,3.376],[-10.017,4.104]],
		"Portique":[[-6.618,7.174],[8.65,7.174]],
		"Loge":[[10.731,7.782],[10.731,-1.983]],
		"Orchestre":[[10.731,1.416],[10.731,-1.633],[7.38,-1.633],[7.38,-4.126]],
		"Fontaine":[[13.446,6.577],[16.34,6.577],[16.34,4.932],[20.914,4.932]],
		"Scène":[[.077,7.43],[.077,1.874],[.077,-4.536]],
	}
	for cle:String in chemins:
		var points:Array=chemins[cle]
		for sens in 2:
			if sens: points.reverse()
			var depart:=Vector2(points[0][0],points[0][1]).rotated(float(o[3]))
			await _poser(centre+Vector3(depart.x,0.,depart.y))
			for j in range(1,points.size()):
				var q:=Vector2(points[j][0],points[j][1]).rotated(float(o[3]))
				var cible:=centre+Vector3(q.x,0.,q.y)
				var direction:=Vector3(cible.x-joueur.position.x,0.,cible.z-joueur.position.z)
				var resultat:=await _avancer(direction.normalized(),direction.length())
				var cote:float=float(bati.tribune.estrade[3]) if cle=="Scène" and j==1 else 0.
				var titre:=cle+" "+str(sens)+" · "+str(j)
				longueur+=resultat.distance
				print(titre," · ",JSON.stringify(resultat))
				_verifier(resultat.sol and not resultat.hors_sol and not resultat.chocs,"liberté "+titre)
				_verifier(joueur.position.distance_to(cible+Vector3.UP*cote)<.079,"hauteur et arrivée "+titre)
	# Loin du piédroit, le même XZ possède deux sols. Arriver dans la rue
	# et sur la terrasse, contrôler aussi le retour latéral des assises.
	for point in [[10.731,-.11,0.],[10.731,-.11,3.361],[15.103,-.58,4.01142857]]:
		var q:=Vector2(point[0],point[1]).rotated(float(o[3]))
		var cible:=centre+Vector3(q.x,float(point[2]),q.y)
		_verifier(absf(village.altitude(cible)-cible.y)<.012,"niveau de loge "+str(point))
		await _poser(cible)
		_verifier(joueur.position.distance_to(cible)<.033,"appui de loge "+str(point)+" · "+str(joueur.position-cible))
	print("Théâtre · %.2f m, %d contrôles, %d écarts" % [longueur,controles,fautes.size()])

func _perron() -> void:
	var depart:=_sol(263.70753,-3091.43891)
	var dir:=Vector3(sin(deg_to_rad(-12.03)),0.,-cos(deg_to_rad(-12.03)))
	await _poser(depart)
	var aller:=await _avancer(dir,9.23)
	var y:=joueur.position.y-depart.y
	var retour:=await _avancer(-dir,9.23)
	print("Perron du torrent · ",JSON.stringify([aller,retour]))
	_verifier(absf(y-3.56866)<.055 and aller.montee<.046 and aller.sol,"montée du perron")
	_verifier(retour.chute<.046 and joueur.position.distance_to(depart)<.29 and retour.sol,"descente du perron")
	_verifier(not aller.hors_sol and not retour.hors_sol and not aller.chocs and not retour.chocs,
		"continuité de marche du perron")

func _passages() -> void:
	var lieux:={
		"PNO":[_sol(-2106.11,2276.86),Vector3(-sin(deg_to_rad(-47.6)),0.,cos(deg_to_rad(-47.6))),35.],
		"PN":[_sol(0,1347.95),Vector3.BACK,47.],
		"PNE":[_sol(1810.28,1996.12),Vector3(-sin(deg_to_rad(39.4)),0.,cos(deg_to_rad(39.4))),38.],
		"Galerie de l’est":[_sol(1790.114,1970.119),Vector3(-27.65,0.,-35.65).normalized(),33.0],
		"Pointe sud":[_sol(0,4967.),Vector3.BACK,26.],
		"Place de Rēzeru":[_sol(-4884*cos(.59),4884*sin(.59)),Vector3(-cos(.59),0.,sin(.59)),21.],
		"Parvis de Rēzeru":[_sol(-4983*cos(.59),4983*sin(.59)),Vector3(-cos(.59),0.,sin(.59)),8.],
		"Oratoire":[_sol(-400.,3207.31),Vector3.RIGHT,11.],
		"Serre":[_sol(360.-10.72*sin(.18),4350.+10.72*cos(.18)),Vector3(cos(.18),0.,sin(.18)),14.],
		"Aile du Palais":[_sol(-166.03,2899.),Vector3.BACK,9.],
		"Tolbana":[_sol(200,-3177),Vector3.BACK,4.],
		"Culées de Tolbana":[_sol(240,-3083),Vector3.RIGHT,35.],
		"Tables du moulin":[_sol(198.084,-3067),Vector3.BACK,12.],
		# Même premier rang de vitrines que le relevé de circulation en plan.
		"Seuil cadran":[_sol(-1847.5526,2365.2639),Vector3(0.999747,0.,0.022513).normalized(),9.336],
		"Seuil pain":[_sol(-1809.9371,2385.7377),Vector3(0.999968,0.,-0.008028).normalized(),8.999],
		"Seuil drap":[_sol(-1746.9272,2420.6433),Vector3(0.999907,0.,-0.013613).normalized(),8.245],
		"Seuil poterie":[_sol(-1798.2909,2468.4663),Vector3(-0.832051,0.,-0.554699).normalized(),8.692],
		"Seuil livres":[_sol(-1750.7097,2474.5776),Vector3(-0.827767,0.,-0.561072).normalized(),7.413],
		"Seuil armes":[_sol(-202,3630.42),Vector3(1,0.,0).normalized(),12.71],
		"Seuil auberge":[_sol(-139,3518.42),Vector3(1,0.,0).normalized(),19.68],
		"Seuil occasion":[_sol(1085.08,3613),Vector3(0,0.,1).normalized(),18.04],
		"Vitrines de Medai":[_sol(842,-451.48),Vector3(1.,0.,-.1066).normalized(),11.4],
		"Rēzeru":[_sol(-4845*cos(.59),4845*sin(.59)),Vector3(-cos(.59),0.,sin(.59)),9.],
		"Labyrinthe":[_sol(-83,-4125),Vector3.FORWARD,8.]
	}
	for id: String in lieux:
		var centre: Vector3=lieux[id][0]
		var dir: Vector3=lieux[id][1]
		var demi: float=lieux[id][2]
		var p:=centre-dir*demi
		p.y=village.altitude(p)
		await _poser(p)
		var aller:=await _avancer(dir,2.*demi)
		var retour:=await _avancer(-dir,2.*demi)
		print(id," · ",JSON.stringify([aller,retour]))
		for essai in [aller,retour]:
			_verifier(essai.distance>=demi*2. and essai.sol and not essai.chocs and not essai.hors_sol,"franchissement "+id)
