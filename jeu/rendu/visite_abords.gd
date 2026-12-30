extends "res://rendu/visite_ascension.gd"
## Le parcours hérite de l'arrivée à la falaise, du retour à la Cité et du
## nettoyage de la halte de test. Les prises de vue sont des poses séparées.

const VUES_BALCON=[
	["sous_balcon",770.39,-180.179,740.,-298.,.067,4.23],
	["combe_basse",760.,-301.,925.,-386.,.067,3.8,2.235],
	["ravine_fleurie",749.,-332.,925.,-386.,.071,9.,7.898],
	["entre_bancs",734.,-355.,925.,-386.,-.033,20.,18.84],
	["profil_lacets",735.,-385.,925.,-393.,-.046,30.23],
	["rebord_prairie",705.,-550.,653.553,-157.304,-.119,49.94],
	["parvis_prairie",705.,-550.,698.,-530.,-.217,49.94],
	["frise_ouest",-3717.50,5395.53,-3732.80,5400.22,-.057,2.1],
	["basalte",915.31,-403.,915.31,-368.,-.17,33.31,32.],
	["lueur_basse",917.,-368.,0.,0.,-.015],
	["lacets_midi",935.,-398.,908.,-365.,-.32,25.,24.],
	["haute_porte",913.45,-401.73,915.07,-405.39,.297,33.,32.],
	["taureau_metal",915.12,-403.54,915.07,-405.39,.344,33.4,32.],
]
const VUES_JARDIN=[
	["rampe",-937.449,7702.894,-899.,7750.,.11,22.64],
	["devant_grotte",-740.,8055.,-740.,8070.,.057,58.63],
	["seuil_grotte",-740.,8070.,-738.,8087.,.04,58.61],
	["premiere_salle",-738.,8087.,-728.,8105.,.025,58.21],
	["premier_seuil",-681.,8134.,-643.,8125.,.08,56.94],
	["salle_haute",-603.149,8166.625,-582.,8168.,.106,55.37],
	["erosion",-600.,8170.,-575.,8207.,.149,55.19],
	["coude_eau",-548.,8213.,-554.,8244.,-.114,54.24],
	["vasque_grotte",-554.,8244.,-514.,8264.,.027,53.42],
	["jour_grotte",-466.,8315.,-450.,8330.,-.062,50.28],
	["issue",-450.,8330.,-404.,8348.,-.014,49.43],
	["solitaire",-413.364,8344.98,-373.,8364.,.016,49.34],
	["herbes_mesa",-405.811,8351.448,-426.,8355.,-.175,49.37],
	["vers_abri",-388.869,8361.296,-377.415,8364.,.06,49.45],
	["seuil_abri",-379.3,8364.,-373.,8364.,.031,49.37],
	["arbre_baie",-374.8,8365.31,-404.,8348.,.004,49.36],
	["abri_potager",-389.,8384.,-371.,8366.,-.045,49.42],
	["vue_jardin",-443.,8339.,-378.,8365.,-.017,49.34],
	["table_abri",-373.,8364.,-371.45,8365.92,-.263,49.36],
	["rocher",-384.,8377.,-380.9,8380.,-.13,49.34],
	["potager",-376.,8373.,-368.,8378.,-.165,49.34],
]
const VUES_CONFINS=[
	["selle",-1160.,4890.,-1174.,4854.,.237,3.54],
	["tables_ouest",-1172.,4881.,-1174.,4854.,.414,3.64],
	["ocres",-1368.,5473.,-1375.,5474.,-.143,4.51],
	["ocrerie",-1360.,5468.,-1381.,5462.,-.117,4.6],
	["arche",-1487.,6217.,-1478.,6231.,.352,6.],
	["arche_face",-1468.688,6239.288,-1482.,6226.,.235,6.],
	["bancs",-1730.,6750.,-1706.,6738.,.265,3.76],
	["col",-2120.,6940.,-2136.,6949.,.133,3.87],
	["clochettes",-2130.,6948.,-2136.,6949.,.279,3.67],
	["abri_col",-2136.,6949.,-2137.,6958.,.268,3.71],
	["cuivre_col",-2136.,6949.,-2134.9,6954.,.72,3.71],
	["chutes",-2680.,5860.,-2667.,5855.,.368,4.63],
	["tranche",-3722.,5378.,-3734.,5401.,-.033,.93],
	["table_selle",-1173.054,4851.631,-1160.,4890.,-.43,27.],
	["table_chutes",-2716.81,5859.123,-2667.,5855.,-.052,12.],
]
const VUES_OUED=[
	["frontiere_aride",-2050.,1040.,-2038.,1054.,-.047,5.94],
	["aiguilles_sable",-2325.992,1151.581,-2365.,1137.,.176,5.],
	["pied_gres",-2340.,1140.,-2365.,1137.,.374,5.6],
	["sentier_corniches",-1920.,1820.,-1914.,1833.,.147,5.22],
	["citerne",-2610.,1590.,-2621.,1581.,-.092,5.94],
	["margelle_citerne",-2615.7,1585.1,-2621.,1581.,-.166,5.94],
	["banc_citerne",-2618.5,1572.4,-2621.,1581.,-.153,5.94],
	["puits",-2734.097,2172.853,-2736.848,2175.122,-.278,4.257],
	["seau",-2735.34,2174.55,-2736.848,2175.122,-.561,4.258],
	["terrasses_seches",-3110.,2780.,-3136.,2802.,.204,3.],
	["ruines_oued",-3350.,4810.,-3382.,4798.,.138,4.91],
	["arches_oued",-3373.45,4807.16,-3383.887,4803.694,.149,5.01],
	["voute_oued",-3383.887,4803.694,-3385.99,4803.24,1.08,5.],
	["revers_oued",-3402.872,4797.402,-3382.,4798.,.179,5.],
	["table_gres",-2339.63,1107.02,-2365.,1137.,-.209,22.],
	["table_oued",-3081.93,2813.89,-3136.,2802.,.11,7.19],
]
const VUES_FALUNS=[
	["spirale_route",2028.532,219.14,2041.,228.,.092,5.],
	["spirale",2030.6,228.,2041.,228.,.122,5.],
	["sente_refuge",2680.472,605.629,2665.,616.,.075,5.],
	["refuge",2708.45,720.,2699.,718.,.02,23.91],
	["foyer_refuge",2699.48,718.76,2701.54,716.982,-.246,23.28],
	["reserve_refuge",2701.,718.27,2696.,716.,-.094,23.26],
	["banc_refuge",2701.,718.27,2707.,720.,-.148,23.26],
	["approche_clocher",3112.73,836.434,3130.,808.,.124,5.],
	["bourdon",3130.,818.5,3130.,808.,.306,5.],
	["cuivre",3130.,808.,3131.5,806.,1.02,5.6],
	["corniche_est",3442.,1198.,3460.,1180.,-.022,6.],
	["pigeonnier",3783.051,1609.242,3781.,1625.,.172,5.],
	["nichoirs",3781.,1624.85,3778.,1625.,.219,5.],
	["debite",3211.875,2192.926,3205.,2151.,.026,6.],
	["pierre_brute",3203.,2170.,3205.,2131.,.092,7.],
	["carriere",3205.,2164.5,3205.3,2159.9,-.157,7.],
	["filon_est",2565.,2421.,2540.,2420.,.079,8.],
]
const VUES_TERRASSES=[
	["bifurcation_source",4944.47,4492.606,4935.,4477.,.04],
	["arbres_jaunes",4614.,4116.,4594.,4101.,.026,5.],
	["travertin",4600.,4118.,4573.,4098.,-.084,5.],
	["eau_ambre",4587.,4101.,4611.,4118.,.039,6.],
	["palier_ambre",4537.,4069.,4487.,4037.,.03,5.],
	["rive_haute",4487.,4037.,4537.,4069.,.011,6.],
	["entree_balcon",5519.076,3874.921,5564.59,3880.58,.22],
	["balcon_est",5522.524,3855.235,5522.59,3828.16,.262],
	["vue_balcon",5523.028,3850.262,5550.,3850.,.243],
	["levre",4932.396,2791.353,4912.66,2767.9,.186,6.],
	["virage_est",4919.301,2776.243,4900.,2790.,.243,6.],
	["terrasses",4410.,1982.5,4380.,1960.,.029,7.],
	["parvis_pressoir",4380.,1960.,4393.,1954.,.045,6.],
	["panier",4389.5,1956.,4393.1,1953.6,.02,5.6],
	["presse",4392.,1957.6,4393.,1953.5,-.03,5.6],
	["abri_paille",4380.,1960.,4368.,1974.,.04,6.],
	["sechoir_est",4369.49,1973.83,4367.,1973.,-.097,5.2],
	["fruitiers_est",4358.26,1987.24,4320.28,1996.13,.061,7.],
	["haut_est",4369.25,1927.75,4406.88,1922.45,.027,8.],
	["retour_pressoir",4370.538,1956.846,4388.,1957.,.076,6.],
]
const VUES_CRAIE=[
	["fougeres",3888.101,6381.507,3894.,6350.,-.042],
	["argent",3884.429,6132.859,3886.,6084.,.14],
	["filets",3890.825,6113.943,3886.,6084.,.213],
	["ecume",3892.758,6109.338,3883.,6109.,.057],
	["gours",4082.274,5516.503,4073.,5495.,-.12],
	["seuil_craie",4084.38,5511.975,4076.,5504.,-.157],
	["bord_craie",4088.87,5503.052,4094.,5517.,-.147],
	["arche_brume",4414.,5129.6,4428.,5114.,.257],
	["envers_brume",4438.,5103.2,4428.,5114.,.479],
	["pitons",4450.,5090.,4431.,5072.4,.53],
	["second_piton",4450.,5090.,4467.,5084.,.474],
	["faille_creuse",4467.718,5080.729,4450.,5090.,.16],
	["depart_flanc",4551.88,5036.69,4556.,5034.,-.088],
]
const VUES_MARE=[
	["trouee",2959.538,7377.169,2950.,7353.,.004],
	["roseaux_haut",2950.,7353.,2954.,7348.,.18],
	["saule",3500.128,7200.914,3509.,7180.,.03],
	["au_bord",3484.,7133.,3492.,7127.,.037],
	["lames",3490.,7128.,3497.,7105.,-.097,3.,1.361],
	["sortie_nord",3567.,7022.,3559.,7045.,-.14,3.,1.361],
	["pont_courbe",3550.,7081.,3535.,7099.,-.098,3.,1.361],
	["mare",3550.,7081.,3470.,7050.,-.088,3.,1.361],
	["nord_vers_lac",3560.53,7055.,3470.,7050.,-.21,3.,1.361],
	["brume",3620.,7120.,3648.,7068.,-.034],
	["vers_ponton",3470.,7050.,3550.,7081.,.026],
]
const VUES_PARVIS=[
	["depart_est",1255.,7880.,1291.,7880.,.042,5.6,3.],
	["sous_les_branches",1404.833,7906.288,1443.3,7919.16,.126],
	["cinq_feux",1441.165,7922.802,1443.3,7919.16,.185],
	["feux",1463.873,7933.124,1492.,7942.,.139],
	["bois_lampes",1507.481,7942.245,1503.18,7937.65,.18],
	["avant_coude",1799.53,8051.576,1816.,8070.,.214],
	["coude_piliers",1816.946,8069.232,1811.45,8072.50,.172],
	["derriere_coude",1835.285,8076.732,1836.58,8071.16,.291],
	["vers_rosace",2093.817,8044.606,2140.,8060.,.16],
	["rosace",2122.213,8054.071,2140.,8060.,-.231],
	["pilier",2136.411,8058.804,2142.75,8045.,.167],
	["front",2140.,8060.,2245.,8120.,.364],
	["roseaux",2168.158,8013.943,2171.81,8018.50,-.113],
	["fin_roseaux",2192.01,7974.893,2194.61,7970.637,-.114],
	["descente",2171.366,8077.924,2245.,8120.,.387],
	["parvis",2197.355,8092.774,2245.,8120.,.185],
	["relief",2197.355,8092.774,2245.,8120.,.868],
	["porche",2232.006,8112.575,2245.,8120.,.184,3.,0.],
	["portail",2240.669,8117.525,2246.8,8122.4,.267,3.,0.],
	["dedans",2247.4,8123.2,2250.,8126.667,.018,3.,0.],
	["depuis_seuil",2249.2,8125.6,2245.,8120.,.016,3.,0.],
	["retour",2236.337,8115.05,2140.,8060.,.054,3.,0.]]

const VUES_TARAN=[
	["sortie_bois",523.075,7247.144,555.755,7340.954,.004],
	["dalles",555.755,7340.954,631.617,7397.869,-.057],
	["haut_paves",916.451,7487.458,982.749,7560.876,.037],
	["taran",1148.043,7667.665,1160.,7785.,.077],
	["bois_taran",1160.,7761.,1160.,7792.,.19],
	["voute_taran",1160.,7786.,1160.,7809.,.115,7.,3.],
	["rue_taran",1160.,7805.,1160.,7878.,.14,7.,3.],
	["venelle",1160.,7855.,1132.,7856.,.063,6.,3.],
	["taverne",1142.,7855.,1146.,7843.,.231,6.,3.],
	["eau_vive",1136.8,7856.,1130.,7856.,-.179,6.,3.],
	["vers_place",1160.,7880.,1194.,7880.,.144,6.,3.],
	["place_taran",1194.,7880.,1182.,7866.,.125,6.,3.],
	["loge",1194.,7871.,1194.,7847.,.322,6.,3.],
	["rosace_taran",1201.,7890.,1194.,7880.,-.23,6.,3.],
	["salon_bas",1194.,7880.,1171.,7903.,.179,6.,3.],
	["tapis",1187.,7869.,1182.,7866.,-.18,6.,3.],
	["marteaux",1182.,7868.52,1180.72,7865.82,-.337,6.,3.],
	["billot",1183.21,7867.47,1182.21,7865.81,-.333,6.,3.],
	["lanterne",1207.,7893.,1209.,7895.,.39,7.,3.],
	["degres_taran",1167.,7922.75,1167.,7909.,.38,6.,3.],
	["palier_taran",1167.,7909.,1171.,7903.,-.069,11.,9.4],
	["chambre",1169.,7908.,1171.,7903.,-.093,11.,9.4],
	["sieges",1173.85,7908.,1171.,7903.,-.21,11.,9.4],
	["fenetre",1171.,7903.,1182.,7866.,-.175,11.,9.4],
	["fenetre_gauche",1170.26,7903.,1182.,7866.,-.175,11.,9.4],
	["fenetre_droite",1171.74,7903.,1182.,7866.,-.175,11.,9.4],
	["table_taran",1171.,7903.,1172.5,7906.6,-.21,11.,9.4],
	["vers_tour",1226.,7880.,1255.,7880.,.127,7.,3.],
	["portail_est",1278.,7880.,1255.,7880.,.215,7.,3.],
	["mur_ouest",1070.,7880.,1194.,7880.,-.269,39.],
]

const VUES_FORET=[
	["tables",233.473,4611.866,292.,4679.,.082],
	["courbe",394.486,4767.331,411.,4850.,.068],
	["bifurcation",383.114,4960.435,360.,4984.,.047],
	["traverse",361.,4972.5,213.,4906.,-.085],
	["vers_passe",199.505,4904.989,122.,4910.,.035],
	["pierre_coude",378.997,4980.003,282.,4940.,-.018],
	["replat_haut",248.304,5238.742,179.,5312.,.09],
	["fin_lacets",123.544,5653.237,114.,5750.,-.061],
	["sous_table",197.729,6044.198,200.,6220.,.091],
	["lianes",61.87,6382.052,42.,6407.,.142],
	["rideau",52.859,6405.304,40.,6400.,.158],
	["mousses",60.697,6453.528,49.,6431.,.026],
	["grands_futs",187.145,6635.212,254.,6683.,.152],
	["sous_bois",345.861,6794.275,367.,6864.,.024],
	["racines",367.066,6864.283,356.,6906.,-.129],
	["foret",366.451,6993.79,407.,7082.,.027],
	["entre_troncs",407.913,7078.847,460.,7170.,.028],
	["filet_jour",440.157,7135.275,460.,7170.,.011],
	["cornes",460.,7170.,2320.,8220.,.021,12.,3.32],
	["pavement",465.,7174.,511.,7231.,-.196],
	["retour_bois",507.931,7227.382,448.,7153.,-.057],
]
const VUES_CUVETTE=[
	["pature",-80.,2650.,82.,2720.,-.101],
	["dents",632.,3325.,673.,3306.,.074,25.],
	["epaule",670.,3320.,780.,3410.,-.037,25.],
	["approche",151.483,4000.761,99.,4098.,.097],
	["coude_mesa",80.,4120.,67.,4178.,-.046,43.],
	["lisiere",66.,4175.,129.,4220.,-.157,38.],
	["observatoire",66.,4179.,160.,4241.,-.191,38.,24.9384],
	["ovale",66.,4179.,160.,4220.,-.236,38.],
	["premier_coude",66.,4179.,160.,4320.,-.161,38.],
	["contrechamp",160.,4220.,66.,4179.,.124],
	["herbes_ovale",160.,4148.,160.,4320.,-.043],
	["goulot",160.,4282.,162.,4370.,.068],
	["gorge",160.,4320.,160.,4360.,.043],
	["gres_lisse",160.,4361.,162.,4383.,.152],
	["lacets",164.,4387.,197.,4425.,.025],
	["passe",201.,4428.,241.,4475.,.04],
	["retour_gorge",219.,4445.,166.,4397.,.092],
	["verrou",239.,4471.,243.,4500.,-.046],
	["vers_prairie",160.,4320.,160.,4120.,-.058],
]
const VUES_FOURCHE=[
	["rive_haute",-790.,1090.,-717.,1138.,.065],
	["ravin_couloir",-624.,1234.,-507.,1440.,.037],
	["dos_au_pont",-773.432,1186.568,-644.,1318.,.043],
	["lit_retour",-692.116,1267.884,-830.,1130.,.081],
	["meandre",-629.659,1334.121,-581.,1413.,.077],
	["mesa",-580.852,1412.592,-538.,1479.,.04],
	["lit_amont",-538.806,1479.438,-493.,1529.,.114],
	["pente",-493.42,1528.804,-464.,1558.,.119],
	["vers_pont",-464.429,1557.796,-523.,1498.,-.075],
	["ravin_sortie",-430.706,1577.812,-390.,1590.,.041],
	["cairn",-393.,1589.,-393.,1594.,-.061],
	["descente",-394.,1588.,-421.,1580.,-.039],
	["haut_ravin",-389.982,1588.045,-429.4966,1578.0248,-.037],
	["pli",-735.242,1679.28,-697.,1688.,.068],
	["tamaris",-722.483,1687.137,-720.,1680.,.014],
	["contre_pli",-710.141,1695.633,-720.,1680.,.071],
	["deux_rives",-192.,1821.,-220.,1810.,.037],
	["fourche",70.,1920.,122.,1980.,.042],
	["meules",70.,1920.,77.,1913.,.084],
	["branches",79.405,1931.649,70.,1920.,.061],
	["relais",479.,2332.,367.,2250.,.059],
	["placage",881.022,2515.972,895.,2516.,-.114],
	["pierre_ronde",895.742,2518.701,895.,2516.,-.579],
	["pierre_piste",910.557,2520.852,895.,2516.,-.071],
	["retour_village",1745.,2310.,2043.,2220.,.022],
]
const VUES_MAROME=[
	["provisions",1514.,1552.,1566.,1628.,.008],
	["descente_marome",1951.,2023.,2088.,2117.,.055],
	["arrivee_marome",2052.,2104.,2095.,2120.,.068],
	["occupation",2088.,2121.,2134.,2121.,.049],
	["place_marome",2113.,2121.,2131.,2118.,.057],
	["puits",2122.01,2124.45,2127.5,2127.65,.052],
	["seau",2128.16,2130.431,2128.3,2128.6,-.199],
	["outils",2135.,2120.85,2135.,2110.,.042],
	["balance",2132.761,2115.85,2132.61,2112.167,-.027],
	["halle",2112.,2126.8,2112.,2138.6,.079],
	["paniers",2118.5,2136.,2114.433,2134.966,-.114],
	["rue_du_bazar",2141.,2118.,2161.,2109.,.077],
	["forge",2167.,2109.,2181.47,2111.14,-.022],
	["foyer",2178.859,2111.034,2181.47,2111.14,-.133,4.81],
	["enclume",2176.268,2112.758,2176.211,2111.452,-.502,4.81],
	["retour_forge",2176.345,2109.36,2166.,2109.,.072,4.81],
	["rue_nord",2109.,2075.,2135.,2055.,.04],
	["rue_ouest",2085.,2096.,2053.,2097.,.033],
	["porte_vermeil",2120.,2104.,2123.,2100.8,.021],
	["jardin_sud",2129.,2162.,2123.,2169.,-.147],
	["porte_est",2167.,2134.,2176.,2124.,-.037],
	["clos",2141.,2084.,2134.,2080.,-.083],
	["croisee",2121.,2143.,2121.,2162.,-.041],
	["clairiere_mine",2281.,2216.,2345.,2310.,.028],
	["front_taille",2476.,2420.,2538.,2412.,.059],
	["filon",2540.,2420.,2540.,2411.,.169],
	["eboulis",2553.,2422.,2541.,2410.,.019],
	["charrette",2534.3,2418.6,2530.6,2414.5,-.116],
	["veine",2540.,2414.,2540.,2411.,.003],
]
const VUES_BOUCLES=[
	["porte_est",139.,0.,176.,0.,.062],
	["retour_est",167.,0.,139.,0.,.019],
	["hors_les_murs",193.,0.,226.,13.,-.083],
	["traverse_prairie",263.,40.,292.,64.,-.044],
	["boucles",580.,225.,610.,245.,-.031],
	["assises",575.,223.,554.,252.,.123],
	["vers_prairie",548.,273.,575.,226.,-.311,48.],
	["sous_laiton",1088.74,940.78,1086.32,937.51,.059],
	["deux_portes",1094.,949.,1086.32,937.51,-.015],
	["borne_est",1088.77,944.62,1086.32,937.51,.04],
	["borne_sud",1090.65,940.08,1086.32,937.51,.047],
	["murets",1083.,921.,1086.32,937.51,-.044],
	["jalon",917.,445.,932.,449.5,.028],
	["avant_croix",897.,400.,923.,450.,.013],
	["aiguillage",917.,436.,923.,447.,-.147],
	["vers_terrasses",904.,463.,946.,424.,.015],
	["jonction",1088.,914.,1095.,950.,-.052],
	["retour_jonction",1101.,961.,1095.,950.,-.098],
	["suite_fermes",716.,706.,780.,753.,-.019],
	["coude_marome",843.,802.,910.,842.,-.021],
]

const VUES_LEVANT=[
	["depart_fermes",127.,365.,144.,369.,-.093],
	["lisiere_fermes",218.,403.,256.,420.,-.036],
	["falun",673.,670.,716.,632.,-.036],
	["coude_levant",661.,667.,680.,674.,-.072],
	["vers_rose",673.,670.,672.,695.,-.074],
	["rose",672.7,690.7,672.,695.,-.326],
	["douze_traits",671.66,693.47,672.,695.,-.757],
	["retour_falun",700.,645.,673.,670.,-.072],
	["vers_marome",683.,678.,710.,700.,-.082],
]
const VUES_ABORDS=[
	["sortie_sud",0.,160.,0.,215.,.032],
	["lisiere_sud",1.,246.,-2.,330.,.049],
	["carrefour",0.,319.,-1.,329.,-.067],
	["poteau",.79,324.04,3.8,326.8,.136],
	["source",-.81,323.79,-5.7,327.5,-.116],
	["vasque",-3.61,325.78,-5.85,328.,-.338],
	["bec",-4.96,328.34,-5.86,328.84,-.544],
	["ombre",-8.1,324.16,-5.44,327.5,-.123],
	["partage",1.3,333.64,-.8,321.,.116],
	["sechoir",38.3,340.18,41.57,334.68,-.103],
	["rateau",43.59,337.99,43.,335.,-.347],
	["sud_ouest",-30.86,409.,-34.4,420.,-.124],
	["pature",-9.05,355.1,-19.,385.,-.059],
	["detour",-17.08,374.24,2.,326.,.087],
	["est",27.,337.3,75.,351.,-.093],
	["cloture",74.,351.,11.,333.,.062],
	["fin_est",127.,365.,144.,369.,-.093],
	["sortie_ouest",-140.,0.,-180.,0.,.022],
	["ouest",-175.,0.,-221.,0.,.037],
	["coude",-230.,3.7,-258.,19.,-.034],
	["talus",-263.,20.,-274.,18.,.024],
	["bosquet",-287.,35.,-306.,46.,.015],
	["champs",-313.,51.,-332.,65.,-.046],
	["ombelle",-333.,63.,-348.,60.,.081],
	["herbes",-338.,66.,-366.,77.,-.064],
	["chaumes",-349.,69.,-365.,65.,-.231],
	["retour",-364.,77.,-330.,61.,.054],
	["fin_ouest",-379.6,81.4,-390.,84.,-.042],
	["ville",-260.,19.,-168.,1.,.207],
]

# Palier de la porte, retour de la première volée, pied de la pente, couronne.
# La cote de recherche évite de viser le sol sous les escaliers superposés.
# Cap réel à la sortie, puis la gauche, le motif du battant et les deux
# pas de côté. Même objectif et même sol que le visiteur. La silhouette
# du portail entier se lit depuis les volées et depuis la prairie.
const VUES_ARRIVEE=[
	["crete",915.,-417.,930.,-328.,-.21,78.,64.],
	["dos_porte",934.82,-403.,914.8,-403.,.364,25.,24.],
	["rose_haute",935.28,-400.41,935.18,-397.,-.774,25.,24.],
	["rose_centre",915.06,-392.41,914.82,-389.,-.821,17.,16.],
	["rose_basse",935.16,-384.41,935.18,-381.,-.782,9.,8.],
	["premier_pas",915.31,-403.,915.31,-360.,-.17,33.,32.],
	["vers_escalier",915.31,-403.,942.,-403.,-.233,33.,32.],
	["relief_taureau",915.07,-401.55,915.07,-405.39,.31,33.,32.],
	["gauche_taureau",913.45,-401.73,915.07,-405.39,.297,33.,32.],
	["droite_taureau",917.,-401.53,915.,-406.,.253,33.,32.],
	["marteau",915.12,-403.54,915.07,-405.39,.344,33.,32.],
	["descente",918.4,-402.76,934.,-402.1,-.389,33.,31.3],
	["socle",920.55,-401.86,917.76,-405.32,.427,32.,30.225],
	["lacet",935.,-398.,908.,-365.,-.32,25.,24.],
	["retour_porte",915.12,-386.45,915.07,-405.39,.702,17.,16.],
	["horizon",917.,-368.,0.,0.,-.015],
	["pied_falaise",910.,-353.,925.,-403.,.42],
	["aplomb",925.,-365.46,922.,-391.,.561],
	["ouest_falaise",914.16,-387.87,852.,-384.,-.177,17.,16.],
	["surplomb",935.16,-396.58,1005.,-361.,-.192,25.,24.],
]
const VOLS_ARRIVEE=[
	["front",918.,46.,-343.,921.,-415.,-.27],
	["dessus",947.,81.,-455.,921.,-405.,-.63],
]
# Coordonnées locales, du pied de la porte à la table puis aux deux lisières.
const VUES_PRAIRIE=[
	["depart_champ",917.,-368.,900.,-280.,-.106],
	["lisiere_est",889.8,-275.1,862.,-234.,-.1],
	["ombrage",818.48,-206.5,827.96,-202.2,.075],
	["ecorce",825.64,-202.39,828.,-202.22,-.218],
	["saule",727.7,-167.,728.5,-159.8,.14],
	["fruitiers",731.6,-173.5,730.,-179.,.186],
	["clairiere",629.8,-150.,561.,-101.,-.058],
	["prairie_lointaine",452.2,-62.8,0.,0.,.004],
	["premiers_toits",286.,40.6,100.,152.,-.024],
	["vers_entree",129.5,160.7,-15.,163.,-.011],
	["haut_champ",0.,252.,0.,329.,-.082],
	["paturage",-9.05,355.1,-19.,385.,-.092],
	["pacage",-175.,0.,-221.,0.,.028],
	["sec",-310.,26.,-370.,58.,-.069],
]
const VUES_RELIEF=[
	["lanterne_est",933.94,-404.22,969.,-404.,-.055,25.,24.],
	["flanc",936.95,-399.71,985.,-397.,-.12,25.,24.],
	["abrupt",913.69,-402.26,900.,-414.,.57,33.,32.],
	["balcon",935.16,-396.58,1005.,-361.,-.192,25.,24.],
	["ouest_falaise",914.16,-387.87,852.,-384.,-.177,17.,16.],
	["contrebas",958.,-384.,989.,-399.,.177],
	["porte",.79,173.69,.0,148.,.4],
]
const VOLS_RELIEF=[
	["crete",119.44,41.52,91.72,130.,99.,-.48],
	["raccord",989.82,16.96,-403.34,960.,-424.,.44],
	["bord",116.84,42.71,90.01,123.,81.,-.248],
	["epaule",952.,25.,-348.,998.,-398.,-.144],
	["passerelle",117.85,41.,80.99,48.,58.,-.423],
]

const VUES_PONT=[
	["depart_sud",-36.5,422.9,-80.,479.,.092],
	["paturage",-174.7,528.5,-258.,565.,.042],
	["deux_pres",-380.2,759.9,-419.,810.,.028],
	["approche_pont",-748.,1048.,-829.,1129.,.051],
	["avant_pont",-805.,1105.,-843.,1147.,-.093,8.,6.],
	["pont",-830.,1130.,-859.,1159.,-.147,8.,6.],
	["vide",-827.5,1132.5,-796.,1164.,-.419,8.,6.],
	["autre_rive",-856.,1156.,-818.,1118.,-.084,8.,6.],
	["en_bas",-852.6274,1107.3726,-830.,1130.,.157,0.,-4.],
	["intrados",-830.,1130.,-812.,1148.,.289,.2,-4.],
	["faille",-810.201,1149.799,-830.,1130.,.111,.2,-4.],
	["rive_est",-826.,1163.,-831.,1130.,-.28],
	["creux",-1041.,1332.,-1107.,1377.,-.085],
	["lisiere",-1086.,1364.,-1110.,1380.,-.032],
	["sous_bois",-1114.,1376.,-1134.,1355.,.04],
	["sentier_sud",-1107.,1392.,-1110.,1380.,.015],
	["bosquet_bas",-1110.,1380.,-1066.,1350.,.113],
]

const VOLS_PONT=[
	["pres",-369.,40.,709.,-409.,795.,-.39],
	["contre_plongee",-789.,2.,1171.,-830.,1130.,-.028],
	["pont",-794.,22.,1164.,-830.,1130.,-.426],
	["ravin",-889.,82.,1080.,-830.,1130.,-.766],
	["creux",-1177.,51.,1382.,-1110.,1380.,-.577],
]

const VUES_SAVANE=[
	["couture",-420.,89.37,-478.,98.,.114],
	["couture_retour",-437.,92.,-355.,70.,.098],
	["gerbes",-524.,105.,-577.,116.,.105],
	["epis",-582.,122.,-620.,148.,.081],
	["grand_virage",-674.,183.,-715.,217.,.043],
	["savanes",-895.,319.7,-1049.,380.,.061],
	["ombelles",-1069.,379.5,-1104.,396.,.068],
	["des_terres",-1272.,487.,-1345.,560.,.068],
	["deux_roches",-1450.,632.,-1551.,711.,.014],
	["goulet",-1538.,703.,-1598.,747.,.007],
	["pied_replat",-1640.,750.,-1640.,735.,.206],
	["guet",-1640.,744.15,-1640.,750.,-.819],
	["guet_est",-1643.,743.68,-1595.,757.,-.294],
	["guet_ouest",-1636.,743.42,-1688.,756.,-.237],
	["issu",-1666.,750.,-1724.,754.,.04],
	["borne",-1719.,753.,-1724.,754.,-.128],
]

const VOLS_SAVANE=[
	["passage",-405.,27.,103.,-451.,93.,-.446],
	["gerbes",-530.,42.,168.,-609.,132.,-.38],
	["savane",-984.,56.,347.,-1117.,412.,-.323],
	["vallon",-1527.,64.,682.,-1640.,751.,-.365],
	["surplomb",-1651.,28.,765.,-1640.,736.,-.594],
]

func _album_urbus() -> void:
	if "--nef" in controle.args:
		jeu.interface.hide()
		await _nef(true)
		jeu.interface.show()
		return
	if "--galerie" in controle.args:
		await _maison(true)
		return
	jeu.interface.hide()
	var centre:Vector3=passages.salle.position
	var details:bool="--details" in controle.args
	var seuil:bool="--arrivee" in controle.args
	var vues:Array=VUES_ARRIVEE if seuil else (VUES_RELIEF if details else VUES_ABORDS+VUES_RELIEF)
	var champs:bool="--prairie" in controle.args
	if champs: vues=VUES_PRAIRIE
	if "--savane" in controle.args: vues=VUES_SAVANE
	if "--pont" in controle.args: vues=VUES_PONT
	if "--levant" in controle.args: vues=VUES_LEVANT
	if "--boucles" in controle.args: vues=VUES_BOUCLES
	if "--marome" in controle.args: vues=VUES_MAROME
	if "--fourche" in controle.args: vues=VUES_FOURCHE
	if "--cuvette" in controle.args: vues=VUES_CUVETTE
	if "--foret" in controle.args: vues=VUES_FORET
	if "--taran" in controle.args: vues=VUES_TARAN
	if "--parvis" in controle.args: vues=VUES_PARVIS
	if "--mare" in controle.args: vues=VUES_MARE
	if "--craie" in controle.args: vues=VUES_CRAIE
	if "--terrasses" in controle.args: vues=VUES_TERRASSES
	if "--faluns" in controle.args: vues=VUES_FALUNS
	if "--oued" in controle.args: vues=VUES_OUED
	if "--confins" in controle.args: vues=VUES_CONFINS
	if "--jardin" in controle.args: vues=VUES_JARDIN
	if "--balcon" in controle.args: vues=VUES_BALCON
	if seuil:
		var ici:Vector3=joueur.position-centre
		_ok(ici.distance_to(Vector3(915.31,32.,-403.))<.09 and cos(joueur.cap)<-.999 and absf(joueur.tangage+.17)<.005,"arrivee_reelle")
		await controle._photo("abords_sans_tourner")
	for v:Array in vues:
		var pose:Vector3=passages.appui(centre+Vector3(v[1],v[6] if v.size()>6 else 11.,v[2]))
		if not pose.is_finite() or (v.size()>7 and absf(pose.y-centre.y-v[7])>.09):
			_ok(false,"prise_"+v[0])
			continue
		joueur.placer(pose,atan2(v[1]-v[3],v[2]-v[4]),v[5],true)
		await _attendre(11)
		await controle._photo("abords_"+v[0])
		if v[0] in ["cornes","lueur_basse","lacets_midi","profil_lacets","rebord_prairie","basalte"]:
			var ancienne:int=jeu.profil.donnees.horizon
			jeu._modifier("horizon",4200)
			await _attendre(17)
			_ok(passages.vallee.portee==4200 and joueur.camera.far>2400.,"portee_"+v[0])
			await controle._photo("abords_"+v[0]+"_4200")
			if v[0]=="lueur_basse": await _eclat_lueur()
			jeu._modifier("horizon",ancienne)
			await _attendre(9)
		if v[0] in ["ravine_fleurie","entre_bancs","lueur_basse","lacets_midi","haute_porte","frise_ouest","profil_lacets","rebord_prairie","devant_grotte","erosion","jour_grotte","issue","solitaire","table_abri","vers_abri","col","ocres","arche","chutes","tranche","pied_gres","puits","ruines_oued","citerne","terrasses_seches","spirale","refuge","reserve_refuge","pierre_brute","bourdon","pigeonnier","carriere","travertin","arbres_jaunes","levre","entree_balcon","parvis_pressoir","presse","sechoir_est","fruitiers_est","filets","ecume","gours","arche_brume","pitons","trouee","lames","sortie_nord","pont_courbe","mare","nord_vers_lac","vers_ponton","feux","cinq_feux","bois_lampes","coude_piliers","rosace","front","parvis","porche","depuis_seuil","bois_taran","taverne","eau_vive","place_taran","salon_bas","tapis","marteaux","lanterne","chambre","fenetre","courbe","pierre_coude","lianes","rideau","sous_bois","foret","cornes","pavement","dents","observatoire","goulot","passe","lacets","herbes_ovale","pature","haut_ravin","mesa","tamaris","meules","cairn","pierre_ronde","fourche","place_marome","puits","charrette","porte_vermeil","outils","halle","forge","foyer","filon","assises","deux_portes","boucles","jonction","retour_est","rose","coude_levant","deux_pres","pont","faille","creux","gerbes","ombelles","deux_roches","guet","clairiere","fruitiers","prairie_lointaine","premier_pas","relief_taureau","retour_porte","pied_falaise","horizon","carrefour","source","poteau","herbes","chaumes","ville","sechoir","flanc","porte"]:
			controle._touche(KEY_F6)
			await _attendre(8)
			await controle._photo("abords_soir_"+v[0])
			controle._touche(KEY_F6)
			await _attendre(4)
		if v[0] in ["taran","fenetre","place_taran","erosion","jour_grotte","solitaire","table_abri"]:
			var interieur:="grotte" if v[0] in ["erosion","jour_grotte"] else ("chambre" if v[0]=="fenetre" else "")
			jeu.interface.show()
			jeu.interface.hud.depuis=0.
			jeu.interface.hud.temps=0.
			controle._touche(KEY_TAB)
			await _attendre(7)
			var mini:Control=jeu.interface.mini
			_ok(mini.galerie.interieur==interieur,"mini_taran_"+v[0])
			await controle._photo("abords_mini_"+v[0])
			if not interieur.is_empty():
				for i in [1,2,0]:
					controle._touche(KEY_V)
					await _attendre(8)
					_ok(mini.niveau==i and mini.galerie.interieur==interieur and mini.pas>0.,"echelle_"+v[0]+"_"+str(i))
					if i==2: await controle._photo("abords_mini_"+interieur+"_"+v[0])
			controle._touche(KEY_M)
			await _attendre(7)
			var carte:Control=jeu.interface.carte
			_ok(carte.interieur==interieur and (v[0]=="taran" or carte.pas<1.),"carte_taran_"+v[0])
			await controle._photo("abords_direct_"+v[0])
			controle._touche(KEY_M)
			controle._touche(KEY_TAB)
			Engine.max_fps=0
			jeu.interface.hide()
		if v[0] in ["carrefour","herbes","goulet","pont"]:
			jeu.interface.show()
			jeu.interface.hud.depuis=0.
			jeu.interface.hud.temps=0.
			controle._touche(KEY_TAB)
			await controle._photo("abords_mini_"+v[0])
			controle._touche(KEY_M)
			await controle._photo("abords_plan_"+v[0])
			jeu.interface._zoom_urbus(true)
			await controle._photo("abords_ville_"+v[0])
			controle._touche(KEY_M)
			controle._touche(KEY_TAB)
			Engine.max_fps=0
			jeu.interface.hide()
	var vols:Array=VOLS_RELIEF if details else VOLS_RELIEF+[["prairie",12.,36.,290.,-6.,342.],["ouest",-301.,34.,24.,-365.,84.]]
	if seuil: vols=VOLS_ARRIVEE
	if champs: vols=[["herbage",724.,35.,-195.,681.,-163.,-.397],["bouquets",892.,52.,-397.,830.,-233.,-.4]]
	if "--savane" in controle.args: vols=VOLS_SAVANE
	if "--pont" in controle.args: vols=VOLS_PONT
	if "--fourche" in controle.args:
		vols=[["lit",-578.,46.,1534.,-539.,1478.,-.696],["double_rive",-434.,67.,1658.,-435.,1578.,-.672],["tamaris",-772.,37.,1713.,-722.,1685.,-.538],["fourche",83.,73.,2006.,70.,1920.,-.611],["pierre_ronde",911.,23.,2537.,895.,2516.,-.635]]
		await _plan_fourche(true)
	if "--cuvette" in controle.args:
		vols=[["ovale",132.,84.,4201.,160.,4220.,-1.159],["mesa",169.,47.,4149.,66.,4179.,-.31],["defile",238.,73.,4466.,160.,4320.,-.465],["dents",626.,46.,3400.,670.,3320.,-.457]]
		await _plan_cuvette(true)
	if "--foret" in controle.args:
		vols=[["sec",415.,73.,4944.,379.,4980.,-.968],["lande",121.,82.,5725.,123.,5653.,-.546],["lianes",80.,59.,6414.,40.,6400.,-.81],["bois",420.,67.,7077.,366.,6993.,-.514],["trouee",405.,38.,7155.,460.,7170.,-.471]]
		await _plan_foret(true)
	if "--taran" in controle.args:
		vols=[["taran",1060.,74.,7825.,1160.,7880.,-.507],["place_taran",1223.,38.,7907.,1194.,7880.,-.68],["porte_bois",1170.,45.,7753.,1160.,7801.,-.643]]
		await _plan_taran(true)
	if "--parvis" in controle.args:
		vols=[["lampes",1439.,32.,7893.,1504.,7944.,-.302],["rosace",2119.,58.,8049.,2140.,8060.,-1.10],["tour",2052.,63.,7985.,2320.,8220.,-.084],["profil",2170.,62.,8005.,2231.,8125.,.034],["arcs",2265.,32.,8055.,2245.,8120.,-.23],["corne",2382.,72.,8053.,2348.,8110.,-.367]]
		await _plan_parvis(true)
	if "--mare" in controle.args:
		vols=[["mare",3490.,117.,7160.,3470.,7050.,-.795],["ponton",3540.,32.,7103.,3553.,7072.,-.793],["joncs",2957.,27.,7381.,2950.,7353.,-.716]]
		await _plan_mare(true)
	if "--craie" in controle.args:
		vols=[["gours",4098.,38.,5521.,4081.,5508.,-1.10],["chutes",3909.,24.,6126.,3886.,6095.,-.383],["haute_spire",4430.83,32.76,5072.43,4473.,5106.,-.25],["arches",4380.,56.,5152.,4450.,5090.,-.48]]
		await _plan_craie(true)
	if "--terrasses" in controle.args:
		vols=[["verger",4457.,78.,2017.,4380.,1960.,-.67],["pressoir",4404.,23.,1976.,4393.,1954.,-.52],["sources",4650.,124.,4180.,4540.,4063.,-.646],["balcon",5511.,62.,3930.,5550.,3850.,-.56],["levre",4940.,43.,2824.,4900.,2790.,-.531]]
		await _plan_terrasses(true)
	if "--faluns" in controle.args:
		vols=[["banc_falun",2029.,29.,243.,2041.,228.,-.86],["chaume_refuge",2730.,43.,738.,2699.,718.,-.431],["pavillon",3154.,27.,832.,3130.,808.,-.452],["extraction",3173.,53.,2206.,3205.,2151.,-.625]]
		await _plan_faluns(true)
	if "--oued" in controle.args:
		vols=[["banquettes",-3097.,55.,2830.,-3136.,2802.,-.634],["arcades",-3320.,49.,4776.,-3382.,4798.,-.466],["point_eau",-2603.,39.,1609.,-2621.,1581.,-.838]]
		await _plan_oued(true)
	if "--confins" in controle.args:
		vols=[["trois_ocres",-1353.,42.,5498.,-1375.,5474.,-.776],["sommet_arche",-1433.,52.,6214.,-1480.,6230.,-.64],["cloches_col",-2114.,27.,6966.,-2136.,6949.,-.555],["metal",-3698.,51.,5360.,-3735.,5401.,-.724]]
		await _plan_confins(true)
	if "--jardin" in controle.args:
		vols=[["enclos",-348.,124.,8444.,-403.,8357.,-.621],["mesa_jardin",-394.,181.,8358.,-409.,8351.,-1.42],["haut_courant",-706.,106.,8010.,-740.,8070.,-.536]]
		await _plan_jardin(true)
	if "--balcon" in controle.args:
		vols=[["console",-3802.73,22.,5080.53,-3818.31,5084.20,-.92],["frise",-3708.,38.,5396.,-3735.,5401.,-.875],["nord",1000.,139.,-875.,1000.,-998.,-.549],["levres",5870.,91.,3860.,5942.,3950.,-.48],["sud",951.,92.,8850.,1000.,8893.,-.671],["tables",695.,84.,-478.,790.,-386.,-.412]]
		await _plan_balcon(true)
	if "--marome" in controle.args:
		vols=[["marome",2018.,88.,2171.,2121.,2121.,-.58],["hameau",2098.,39.,2135.,2147.,2111.,-.481],["vallon_minier",2489.,53.,2478.,2534.,2415.,-.47]]
		await _plan_marome(true)
	if "--boucles" in controle.args:
		vols=[["deux_portes",1134.,47.,988.,1095.,950.,-.639],["aiguillage",937.,58.,397.,923.,447.,-.729],["dorsale",623.,43.,256.,586.,230.,-.49]]
		await _plan_levant(true)
	if "--levant" in controle.args:
		vols=[["tour_des_pres",269.,68.,421.,391.,499.,-.40],["noeud",628.,47.,649.,675.,674.,-.68]]
		await _plan_levant(true)
	for v:Array in vols:
		controle._touche(KEY_F)
		joueur.mobile.global_position=centre+Vector3(v[1],v[2],v[3])
		joueur.mobile.rotation=Vector3(v[6] if v.size()>6 else -.623,atan2(v[1]-v[4],v[3]-v[5]),0.)
		await _attendre(9)
		await controle._photo("abords_vol_"+v[0])
		if v[0]=="passerelle":
			jeu.interface.show()
			controle._touche(KEY_TAB)
			await _attendre(5)
			await controle._photo("abords_mini_crete")
			controle._touche(KEY_M)
			await controle._photo("abords_plan_crete")
			controle._touche(KEY_M)
			controle._touche(KEY_TAB)
			Engine.max_fps=0
			jeu.interface.hide()
		controle._touche(KEY_F)
	jeu.interface.show()

func _essai_secteurs() -> void:
	# La caméra franchit les secteurs sur les pistes et garde l'appui
	# du promeneur resté à la falaise. Les rayons lointains précèdent
	# les sauts de la caméra d'une piste à une autre.
	ident="secteurs"
	var s=passages.sol_urbus
	_ok(s!=null,"lecture")
	if not s: return
	var centre:Vector3=passages.salle.position
	var pied:Vector3=joueur.position-centre
	var pics:=0
	var max_secteurs:=0
	var ecart:=0.
	var trajets:=0
	var manques:=0
	var reprises:=0
	var temps:=PackedInt64Array()
	var coutures:=0
	var lointains:=0
	var retour:=0
	var parcours:Dictionary=passages.plan.pistes.duplicate()
	parcours["belvedere"]=passages.plan.belvedere
	parcours["lit"]=passages.plan.faille.lit
	parcours["mesa"]=passages.plan.montee
	parcours["sources"]=passages.plan.sources.voie
	for cle:String in passages.plan.jardin:
		if cle not in ["eau","jardin"]: parcours["jardin_"+cle]=passages.plan.jardin[cle]
	for cle:String in passages.plan.confins:
		parcours["confins_"+cle]=passages.plan.confins[cle]
	for cle:String in passages.plan.oued:
		parcours[cle]=passages.plan.oued[cle]
	for cle:String in passages.plan.falun:
		parcours[cle]=passages.plan.falun[cle]
	for cle:String in parcours:
		var voie:Array=parcours[cle]
		var loin:Vector3=centre+Vector3(voie[-1][0],voie[-1][2],voie[-1][1])
		var q:Vector3=passages.appui(loin+Vector3.UP)
		if q.is_finite() and absf(q.y-loin.y-.061)<.11: lointains+=1
		var precedent:Vector3=Vector3.INF
		for a:Array in voie:
			var cible:=Vector3(a[0],a[2],a[1])
			var debut:=Time.get_ticks_usec()
			s.suivre(cible+Vector3.UP*2.,pied)
			temps.append(Time.get_ticks_usec()-debut)
			pics=maxi(pics,s.triangles)
			max_secteurs=maxi(max_secteurs,s.actifs.size())
			var sondes:Array[Vector3]=[cible]
			if precedent.is_finite():
				for axe in [0,2]:
					var cote:float=floorf(maxf(precedent[axe],cible[axe])/s.pas)*s.pas
					if minf(precedent[axe],cible[axe])>=cote: continue
					var joint:=precedent.lerp(cible,inverse_lerp(precedent[axe],cible[axe],cote))
					for dx in [-.008,0.,.008]:
						sondes.append(joint+(Vector3.RIGHT if axe==0 else Vector3.BACK)*dx)
						coutures+=1
			for test:Vector3 in sondes:
				var avant:int=s.lus
				var sol:Vector3=passages.appui(centre+test+Vector3.UP*1.1)
				if s.lus!=avant: reprises+=1
				if not sol.is_finite():
					if manques<3: print("Joint manqué ",cle," ",test)
					manques+=1
				else: ecart=maxf(ecart,absf(sol.y-centre.y-test.y-.061))
				trajets+=1
			precedent=cible
		var encore:Vector3=passages.appui(centre+pied+Vector3.UP)
		if encore.is_finite() and absf(encore.y-centre.y-pied.y)<.13: retour+=1
	# Trois fûts de la rive nord tombent exactement sur un joint de 32 m.
	# La première visée porte à distance, la deuxième après déplacement
	# et la troisième après déchargement, dans les deux sens.
	var chocs:=PackedFloat32Array()
	var stables:=true
	for arbre:Vector3 in [Vector3(3456.,8.1125,6873.7002),Vector3(3328.,6.9724,6889.7998),Vector3(3680.,8.5768,6871.2998)]:
		var cible:=arbre+Vector3.UP*1.35
		for sens:Vector3 in [Vector3.RIGHT,Vector3.LEFT]:
			var reference:=-1.
			for vue:Vector3 in [pied,cible,pied]:
				s.suivre(vue,pied)
				var fin:Vector3=passages.deplacement(centre+cible-sens*1.75,sens*3.5)
				var distance:float=(centre+cible-fin).dot(sens)
				if reference<0.: reference=distance
				if absf(distance-reference)>.003 or distance<.38 or distance>.8: stables=false
				chocs.append(distance)
	s.suivre(pied,pied)
	print("chocs_foret ",chocs)
	_ok(stables,"troncs_sur_joint")
	temps.sort()
	var bilan:Dictionary=s.bilan()
	bilan.merge({"appuis":trajets,"coutures":coutures,"manques":manques,
		"ecart":ecart,"reprises":reprises,"pic_triangles":pics,"max_secteurs":max_secteurs,
		"p95_ms":temps[floori(.95*(temps.size()-1))]*.001,"max_ms":temps[-1]*.001})
	controle.mesures["sol_002"]=bilan
	print("sol_002 ",bilan)
	_ok(lointains==parcours.size() and retour==lointains,"sondes_lointaines")
	_ok(trajets>0 and coutures>0 and reprises==0 and manques==0 and ecart<.11,"joints")
	_ok(pics<s.nombre*.5 and s.triangles<s.nombre*.1,"liberation")
	await _attendre(4)

func _essai_transferts() -> void:
	# La touche M passe par la même interface que pendant la promenade.
	# Chronométrer à part l'activation du repère et les images qui suivent.
	var temps:=PackedInt64Array()
	var attente:=PackedInt64Array()
	var ui:Control=jeu.interface
	var meme:=0
	var liste:=[202,221,238,248,203,201]
	var cle:int=passages.salle.get_instance_id()
	var cumul:=0
	for id:int in liste:
		ident="voyage_%d"%id
		controle._touche(KEY_M)
		_ok(ui.reperes.has(id),"bouton")
		if not ui.reperes.has(id): return
		var debut:=Time.get_ticks_usec()
		ui.reperes[id].pressed.emit()
		temps.append(Time.get_ticks_usec()-debut)
		Engine.max_fps=0
		await _attendre(14)
		attente.append(Time.get_ticks_usec()-debut)
		var pointe:Vector3=passages.salle.position+passages.vallee.position(id)
		var q:Vector3=joueur.position
		_ok(joueur.is_on_floor() and q.distance_to(pointe)<.09 and absf(angle_difference(joueur.cap,passages.vallee.direction(id)))<.003,"position")
		_ok(passages.entree==id and not passages.galerie.active() and not passages.lanterne.visible and _memoire_001(),"etat")
		var s=passages.sol_urbus
		_ok(s!=null and s.actifs.size()<180,"appuis")
		if s: cumul=maxi(cumul,s.actifs.size())
		if passages.salle.get_instance_id()==cle: meme+=1
		print("Voyage 002 ",id," ",temps[-1]," + ",attente[-1]-temps[-1]," us")
	temps.sort()
	attente.sort()
	_ok(meme==liste.size(),"conservation")
	var bilan:={"n":liste.size(),"identiques":meme,"actifs":cumul,"mediane_ms":(temps[2]+temps[3])*.0005,
		"attente_mediane_ms":(attente[2]+attente[3])*.0005,"max_ms":temps[-1]*.001}
	print("Transferts 002 ",bilan)
	controle.mesures["transferts"]=bilan

func _route() -> void:
	if "--transferts" in controle.args:
		await _essai_transferts()
		return
	if "--secteurs" in controle.args:
		await _essai_secteurs()
		return
	if "--nef" in controle.args:
		await _nef(false)
		return
	if "--galerie" in controle.args:
		await _maison(false)
		return
	if "--cadence" in controle.args and controle.rendu:
		await _cadence_abords()
		return
	var d:Dictionary=passages.plan
	var ouest:Array=[]
	for t:Array in d.annexes[0]: ouest.append([t[0],t[1],3.])
	var sud:Array=[]
	for i in range(d.axe.size()-1,-1,-1):
		var t:Array=d.axe[i]
		sud.append([t[0],t[1],d.cotes[i]])
		if t[0]==0. and t[1]==150.: break
	ident="plan"
	_ok(d.stations.size()==132 and d.pistes.size()==34 and d.contour.size()==1520,"reperes")
	_ok(ouest[-1]==d.pistes.herbes[0] and sud[-1]==d.pistes.croix[0] and d.pistes.ravin[0]==d.pistes.croix[-1] and d.pistes.marome[0]==d.pistes.croix[-1],"raccords")
	_bords()
	if "--balcon" in controle.args:
		await _essai_balcon()
		return
	if "--mare" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_mare()
		return
	if "--craie" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_craie()
		return
	if "--terrasses" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_terrasses()
		return
	if "--faluns" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_faluns()
		return
	if "--oued" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_oued()
		return
	if "--confins" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_confins()
		return
	if "--jardin" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_jardin()
		return
	if "--parvis" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_parvis()
		return
	if "--taran" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_taran()
		return
	if "--foret" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_foret()
		return
	if "--cuvette" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_cuvette()
		return
	if "--fourche" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		_contacts()
		await _essai_fourche()
		return
	if "--marome" in controle.args:
		_sols()
		_contacts()
		await _essai_marome()
		return
	if "--boucles" in controle.args:
		_sols()
		_contacts()
		await _essai_boucles()
		return
	if "--levant" in controle.args:
		_sols()
		_contacts()
		await _essai_levant()
		return
	if "--pont" in controle.args:
		_sols()
		if "--profils" in controle.args: return
		await _essai_pont()
		return
	if "--savane" in controle.args:
		_sols()
		await _essai_ouest()
		return
	if not await _sommet(): return
	if not await _volees(): return
	ident="plan"
	_couronne()
	_sols()
	_contacts()
	if not await _marche_haute(): return
	for id in [203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,202]:
		ident="depart_%d"%id
		controle._touche(KEY_M)
		var ui:Control=jeu.interface
		_ok(ui.reperes.has_all([201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248]),"acces")
		if not ui.reperes.has(id): return
		ui._voir_etape(4,d.stations[4])
		_ok(ui.carte.pas<1.6,"ville")
		ui._voir_etape(9,d.stations[9])
		_ok(ui.carte.pas>1.6 and ui.carte.accent==9 and ui.carte.paysage.size()==9,"vallee")
		if id==203:
			ui._tracer_passage()
			_ok(not ui.carte.trace,"sans_trace")
			ui._tracer_passage()
			_ok(ui.carte.trace,"avec_trace")
		ui.reperes[id].pressed.emit()
		Engine.max_fps=0
		await _attendre(14)
		var cible:Vector3=passages.salle.position+passages.vallee.position(id)
		_ok(passages.vallee!=null and _memoire_001() and joueur.is_on_floor() and joueur.position.distance_to(cible)<.09 and absf(angle_difference(joueur.cap,passages.vallee.direction(id)))<.003,"arrivee")
		if id in [203,204]:
			await _survol(id)
			await _verifier_halte()
			_ok(ui.mini.galerie.plan.is_empty() and ui.mini.galerie.paysage.is_empty(),"liberation_carte")
			_champ(id==203)
			_ok(passages.vallee.filet.playing==(id==204),"eau_locale")
		if id in [206,207,211,215,218,220,222,224,226,228,230,232,234,236,238,240,242,244,246,248]: await _verifier_halte()
	if not await _chemin("porte_ouest",ouest): return
	if not await _ouest(d): return
	for chemin in [["porte_ouest_retour",ouest],["rue_sud",sud],["croix",d.pistes.croix],
		["marome",d.pistes.marome],
		["marome_retour",d.pistes.marome],["croix_retour",d.pistes.croix],["rue_sud_retour",sud]]:
		if not await _chemin(chemin[0],chemin[1]): return
		if chemin[0]=="croix" and not await _sud(d): return
	_ok(joueur.position.distance_to(passages.salle.position+Vector3.UP*3.)<.132,"arche")
	_champ(false)
	_portees_vallee()

func _plan_levant(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	_ok(ui.reperes.has(209) and ui.lieux_002.size()==passages.plan.stations.size(),"acces_levant")
	if ui.reperes.has(209) and ui.lieux_002.size()==passages.plan.stations.size():
		ui.lieux_002[22].pressed.emit()
		for i in [27,28,25,26]:
			ui.lieux_002[i].pressed.emit()
			_ok(ui.carte.interieur.is_empty() and ui.carte.accent==i and ui.carte.pas>1.6 and ui.lieux_002[i].visible,"plan_levant_"+str(i))
		await _attendre(6)
		if vues: await controle._photo("abords_plan_levant")
		ui.reperes[209].pressed.emit()
	else:
		controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(12)
	_ok(joueur.is_on_floor() and joueur.position.distance_to(passages.salle.position+passages.vallee.position(209))<.09,"depart_fossiles")
	if vues:
		controle._touche(KEY_TAB)
		await _attendre(6)
		await controle._photo("abords_mini_levant")
		controle._touche(KEY_TAB)
		ui.hide()

func _plan_balcon(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	for i in range(129,132):
		ui.lieux_002[i].pressed.emit()
		await _attendre(4)
		_ok(ui.carte.pas<1.2 and ui.carte.accent==i and ui.lieux_002[i].visible,"balcon_%d"%i)
		if vues and i==131: await controle._photo("abords_plan_balcon")
	controle._touche(KEY_M)
	Engine.max_fps=0
	if vues: ui.hide()
	await _attendre(5)

func _ligne_lueur() -> void:
	# La chambre et l’arche sont au sol. Le repère doit émerger au-dessus
	# du bord d’Urbus, dans le cône du bas des quatre volées.
	var base:Vector3=passages.salle.position
	var franchis:=0
	for x in [-.8,0.,.8]:
		var depart:=base+Vector3(917.+x,joueur.YEUX+.021,-368.)
		for y in [55.,65.,74.]:
			var rayon:=PhysicsRayQueryParameters3D.create(depart,base+Vector3(0.,y,0.),passages.COUCHE)
			var choc:Dictionary=passages.sonder(rayon)
			if choc.is_empty(): franchis+=1
			else: print("Écran vers Urbus ",x," ",y," à ",choc.position-base)
	_ok(franchis==9,"trouee_vers_urbus")

func _eclat_lueur() -> void:
	# Vérifier aussi les cimes sans collision et la brume sur l’image rendue.
	# La portée du monde reste identique entre les deux lectures. Masquer
	# uniquement la nappe de lumière et la restaurer avant la vue du soir.
	var mat:ShaderMaterial=passages.vallee.lueur
	var avant:Image=jeu.get_viewport().get_texture().get_image()
	var base:Vector3=passages.salle.position
	var a:Vector2=joueur.camera.unproject_position(base+Vector3.UP*78.)
	var b:Vector2=joueur.camera.unproject_position(base+Vector3.UP*52.)
	var initiale:float=mat.get_shader_parameter("portee")
	mat.set_shader_parameter("portee",1.)
	await _attendre(6)
	await RenderingServer.frame_post_draw
	var apres:Image=jeu.get_viewport().get_texture().get_image()
	mat.set_shader_parameter("portee",initiale)
	var colonnes:=0
	var pic:=0.
	var x:=roundi((a.x+b.x)*.5)
	for u in range(maxi(x-3,0),mini(x+4,avant.get_width())):
		var net:=0
		for v in range(maxi(0,ceili(a.y)),mini(avant.get_height(),floori(b.y)+1)):
			var delta:=avant.get_pixel(u,v)-apres.get_pixel(u,v)
			pic=maxf(pic,delta.b)
			if delta.b>.027 and delta.g>.016: net+=1
		if net>=3: colonnes+=1
	print("Lueur OSO ",colonnes," colonnes, pic bleu ",pic," à ",a," ",b," vue ",joueur.camera.global_position-base," champ ",joueur.camera.fov," cap ",joueur.cap)
	_ok(colonnes>=2 and pic>.055,"lueur_visible")
	await _attendre(7)
	controle._touche(KEY_F6)
	await _attendre(15)
	await controle._photo("abords_soir_lueur_4200")
	controle._touche(KEY_F6)
	await _attendre(12)

func _essai_balcon() -> void:
	var d:Dictionary=passages.plan
	var b:Array=d.belvedere
	ident="balcon"
	_ligne_lueur()
	await _plan_balcon(false)
	var aller:Array=[]
	for i in d.axe.size():
		var a:Array=d.axe[i]
		aller.append([a[0],a[1],d.cotes[i]])
		if aller[-1]==b[0]: break
	var epaule:=b.find([735.,-385.,28.912])
	_ok(aller[-1]==b[0] and epaule>0 and b.size()>400,"embranchement")
	if aller[-1]!=b[0] or epaule<1: return
	if not await _chemin("lacets_balcon",aller): return
	if not await _chemin("epaule_balcon",b.slice(0,epaule+1)): return
	await _verifier_halte()
	if not await _chemin("belvedere",b.slice(epaule)): return
	await _verifier_halte()
	if not await _chemin("belvedere_retour",b): return
	if not await _chemin("lacets_balcon_retour",aller): return
	var sol:=0
	var vide:=0
	var base:Vector3=passages.salle.position
	var v=passages.vallee
	for i in v.contour.size():
		var a:Vector2=v.contour[i]
		var b1:Vector2=v.contour[i-1]
		var p:=a.lerp(b1,.5)
		var u:=Vector3(a.y-b1.y,0.,b1.x-a.x).normalized()
		var haut:=base+Vector3(p.x,95.,p.y)
		for k in [-7.,-1.,5.]:
			var q:Vector3=haut+u*k
			var rayon:=PhysicsRayQueryParameters3D.create(q,q-Vector3.UP*115.,passages.COUCHE)
			var rencontre:Dictionary=passages.sonder(rayon)
			if k<0. and not rencontre.is_empty(): sol+=1
			if k>0. and rencontre.is_empty(): vide+=1
	_ok(sol==2*v.contour.size() and vide==v.contour.size(),"tranche")
	print("Tranche du disque ",sol," appuis et ",vide," vides")
	# Vol puis G depuis des points distants. La première visée restitue
	# le sol sous les pieds, y compris au-delà des secteurs déjà chargés.
	for point:Vector3 in [Vector3(-3717.50,1.23,5395.53),Vector3(5810.,1.72,4575.),Vector3(4650.,5.41,7220.),Vector3(735.,28.93,-385.),Vector3(705.,48.61,-550.)]:
		var attendu:Vector3=passages.appui(base+point+Vector3.UP*2.)
		if not attendu.is_finite():
			_ok(false,"pose_"+str(point.x))
			continue
		controle._touche(KEY_F)
		await _attendre(5)
		joueur.mobile.global_position=attendu+Vector3.UP*9.
		await _attendre(7)
		controle._touche(KEY_G)
		await _attendre(19)
		_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(attendu)<.11,"survol_"+str(point.x))

func _plan_jardin(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	var ok:bool=ui.reperes.has_all([247,248]) and ui.lieux_002.size()==passages.plan.stations.size() and ui.pages_002.size()==4
	_ok(ok,"acces_jardin")
	if ok:
		for i in range(120,129):
			ui.lieux_002[i].pressed.emit()
			await _attendre(4)
			_ok(ui.carte.pas<1. and (ui.carte.interieur=='grotte')==(i in range(121,127)) and ui.carte.accent==i and ui.reperes[248].visible and ui.lieux_002[i].visible,"jardin_%d"%i)
			if i==122:
				ui.vue_urbus.pressed.emit()
				_ok(ui.carte.interieur=="" and ui.carte.pas>1.6,"courant_vers_vallee")
				ui.vue_urbus.pressed.emit()
				await _attendre(4)
				_ok(ui.carte.interieur=="grotte" and ui.carte.pas<1.,"vallee_vers_courant")
			if vues and i in [120,122,126,127,128]: await controle._photo("abords_plan_jardin_%d"%i)
		ui.reperes[248 if vues else 247].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(21)
	var cible:Vector3=passages.vallee.position(248 if vues else 247)
	_ok(joueur.is_on_floor() and joueur.position.distance_to(passages.salle.position+cible)<.09,"depart_jardin")
	if vues:
		controle._touche(KEY_TAB)
		await _attendre(5)
		await controle._photo("abords_mini_grotte")
		controle._touche(KEY_TAB)
		ui.hide()

func _essai_jardin() -> void:
	ident="jardin"
	var d:Dictionary=passages.plan
	var t:Dictionary=d.pistes
	var a:Dictionary=d.jardin
	_ok(t.mont.size()==389 and t.eau.size()==108 and t.jardin.size()==17,"longueurs")
	_ok(t.mont[-1]==t.eau[0] and t.eau[-1]==t.jardin[0],"deux_seuils")
	_ok(t.jardin[10]==a.arbre[0] and t.jardin[-1]==a.cabane[0],"abri")
	await _plan_jardin(false)
	await _verifier_halte()
	if not await _chemin("rampe_retour",t.mont.slice(0,297)): return
	if not await _chemin("courant_mont",t.mont): return
	var fin:=0
	for i in 5:
		var cle:="poche"+str(i)
		var branche:Array=a[cle]
		var j:int=t.eau.find(branche[0])
		_ok(j>fin,"branche_"+cle)
		if j<=fin: return
		if not await _chemin("ruisseau_"+str(i),t.eau.slice(fin,j+1)): return
		if not await _chemin(cle,branche): return
		if i==1 or i==3: await _verifier_halte()
		if not await _chemin(cle+"_retour",branche): return
		fin=j
	if not await _chemin("vers_issue",t.eau.slice(fin)): return
	if not await _chemin("vers_arbre",t.jardin.slice(0,11)): return
	if not await _chemin("arbre",a.arbre): return
	if not await _chemin("arbre_retour",a.arbre): return
	if not await _chemin("vers_abri",t.jardin.slice(10)): return
	if not await _chemin("cabane",a.cabane): return
	await _verifier_halte()
	if not await _chemin("cabane_retour",a.cabane): return
	if not await _chemin("jardin_retour",t.jardin): return
	if not await _chemin("ruisseau_retour",t.eau): return
	if not await _chemin("courant_mont_retour",t.mont): return

func _plan_confins(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	var ok:bool=ui.reperes.has_all([241,242,243,244,245,246]) and ui.lieux_002.size()==passages.plan.stations.size() and ui.pages_002.size()==4
	_ok(ok,"acces_confins")
	if ok:
		for i in range(112,120):
			ui.lieux_002[i].pressed.emit()
			await _attendre(4)
			_ok(ui.carte.pas<.57 and ui.carte.accent==i and ui.reperes[246].visible and ui.lieux_002[i].visible,"confins_%d"%i)
			if vues and i in [113,114,116,118]: await controle._photo("abords_plan_confins_%d"%i)
		ui.reperes[246 if vues else 241].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(21)
	var cible:Vector3=passages.vallee.position(246 if vues else 241)
	_ok(joueur.is_on_floor() and joueur.position.distance_to(passages.salle.position+cible)<.09,"depart_confins")
	if vues:
		controle._touche(KEY_TAB)
		await _attendre(5)
		await controle._photo("abords_mini_col")
		controle._touche(KEY_TAB)
		ui.hide()

func _essai_confins() -> void:
	ident="confins"
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var t:Dictionary=d.pistes
	var acces:Dictionary=d.confins
	_ok(t.traverse.size()==332 and t.balcon.size()==525 and t.ocre.size()==531 and t.mont.size()==389,"longueurs")
	_ok(t.traverse[-1]==t.ocre[0] and t.ocre[-1]==t.balcon[-1] and t.mont[0]==t.balcon[-1],"jonctions")
	_ok(t.traverse[-1]==acces.selle[0] and t.ocre[117]==acces.vasques[0] and t.ocre[330]==acces.arc[0]
			and t.ocre[444]==acces.ocre[0] and t.ocre[-1]==acces.clochettes[0]
			and t.balcon[262]==acces.falaises[0] and t.balcon[67]==acces.rebord[0],"sentes")
	_ok(d.tables_col.size()==2,"dalles")
	await _plan_confins(false)
	await _verifier_halte()
	if not await _chemin("traverse_retour",t.traverse): return
	if not await _chemin("traverse",t.traverse): return
	if not await _chemin("selle",acces.selle): return
	if not await _chemin("selle_retour",acces.selle): return
	if not await _chemin("ocres",t.ocre.slice(0,118)): return
	if not await _chemin("vasques",acces.vasques): return
	if not await _chemin("vasques_retour",acces.vasques): return
	if not await _chemin("grande_arche",t.ocre.slice(117,331)): return
	if not await _chemin("arc",acces.arc): return
	await _verifier_halte()
	if not await _chemin("arc_retour",acces.arc): return
	if not await _chemin("dalles_col",t.ocre.slice(330,445)): return
	if not await _chemin("ocre",acces.ocre): return
	if not await _chemin("ocre_retour",acces.ocre): return
	if not await _chemin("arrivee_col",t.ocre.slice(444)): return
	if not await _chemin("clochettes",acces.clochettes): return
	await _verifier_halte()
	if not await _chemin("clochettes_retour",acces.clochettes): return
	if not await _chemin("mont",t.mont.slice(0,41)): return
	if not await _chemin("mont_retour",t.mont.slice(0,41)): return
	if not await _chemin("pentes_retour",t.balcon.slice(262)): return
	if not await _chemin("falaises",acces.falaises): return
	if not await _chemin("falaises_retour",acces.falaises): return
	if not await _chemin("chutes_retour",t.balcon.slice(67,263)): return
	if not await _chemin("rebord",acces.rebord): return
	await _verifier_halte()
	if not await _chemin("rebord_retour",acces.rebord): return
	if not await _chemin("aqueduc_ouest_retour",t.balcon.slice(0,68)): return
	if not await _chemin("au_col",t.balcon): return
	if not await _chemin("trois_ocres_retour",t.ocre): return
	for i in d.tables_col.size():
		var a:Array=d.tables_col[i]
		var piton:=Vector3(a[0],a[1],a[2])
		var juste:=true
		for j in 9:
			var but:=piton+Vector3.RIGHT.rotated(Vector3.UP,j*PI*.25)*(1.02 if j<8 else .0)
			var sol:Vector3=passages.appui(p+but+Vector3.UP*2.)
			if not sol.is_finite() or absf(sol.y-p.y-but.y-.061)>.055 or not joueur.accessible(sol): juste=false
		_ok(juste,"atterrissage_"+str(i))
		controle._touche(KEY_F)
		await _attendre(6)
		joueur.mobile.global_position=p+piton+Vector3.UP*21.
		await _attendre(9)
		controle._touche(KEY_G)
		await _attendre(16)
		_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(p+piton)<.105,"poser_col_"+str(i))
		await _verifier_halte()

func _plan_oued(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	var ok:bool=ui.reperes.has_all([237,238,239,240]) and ui.lieux_002.size()==passages.plan.stations.size() and ui.pages_002.size()==4
	_ok(ok,"acces_oued")
	if ok:
		for i in range(104,112):
			ui.lieux_002[i].pressed.emit()
			await _attendre(4)
			_ok(ui.carte.pas<.57 and ui.carte.accent==i and ui.reperes[240].visible and ui.lieux_002[i].visible,"oued_%d"%i)
			if vues and i in [105,106,108,110]: await controle._photo("abords_plan_oued_%d"%i)
		ui.reperes[240 if vues else 237].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(21)
	var cible:Vector3=passages.vallee.position(240 if vues else 237)
	_ok(joueur.is_on_floor() and joueur.position.distance_to(passages.salle.position+cible)<.09,"depart_oued")
	if vues:
		controle._touche(KEY_TAB)
		await _attendre(5)
		await controle._photo("abords_mini_aqueduc")
		controle._touche(KEY_TAB)
		ui.hide()

func _essai_oued() -> void:
	ident="oued"
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var t:Dictionary=d.pistes
	var acces:Dictionary=d.oued
	var haut:Array=t["ouest-haut"]
	_ok(t.desert.size()==278 and haut.size()==336 and t.oued.size()==726 and t.balcon.size()==525,"longueurs")
	_ok(t.desert[-1]==haut[-1] and haut[-1]==t.oued[0] and t.oued[-1]==t.balcon[0],"jonctions")
	_ok(t.desert[107]==acces.aride[0] and t.desert[167]==acces.aiguilles[0] and haut[191]==acces.corniches[0]
			and t.oued[132]==acces.puits[0] and t.oued[278]==acces.terrasses[0] and t.oued[-1]==acces.aqueduc[0]
			and t.oued[0]==acces.citerne[0],"sentes")
	_ok(d.tables_ouest.size()==2 and passages.banques.has_all(["oued","dunes","sables","talweg"]),"dalles")
	await _plan_oued(false)
	await _verifier_halte()
	var banc:Array=acces.citerne+[[-2613.3,1581.1,4.3],[-2615.,1575.2,4.3],[-2618.5,1572.4,4.3]]
	if not await _chemin("desert_milieu_retour",t.desert.slice(107,168)): return
	if not await _chemin("aride",acces.aride): return
	if not await _chemin("aride_retour",acces.aride): return
	if not await _chemin("sable_retour",t.desert.slice(0,108)): return
	if not await _chemin("desert_ouest",t.desert.slice(0,168)): return
	if not await _chemin("aiguilles",acces.aiguilles): return
	if not await _chemin("aiguilles_retour",acces.aiguilles): return
	if not await _chemin("oasis",t.desert.slice(167)): return
	if not await _chemin("citerne",banc): return
	await _verifier_halte()
	if not await _chemin("citerne_retour",banc): return
	if not await _chemin("ouest_haut_retour",haut.slice(191)): return
	if not await _chemin("corniches",acces.corniches): return
	if not await _chemin("corniches_retour",acces.corniches): return
	if not await _chemin("creux_retour",haut.slice(0,192)): return
	if not await _chemin("corniches_ouest",haut): return
	if not await _chemin("dalles",t.oued.slice(0,133)): return
	if not await _chemin("puits",acces.puits): return
	await _verifier_halte()
	if not await _chemin("puits_retour",acces.puits): return
	if not await _chemin("seches",t.oued.slice(132,279)): return
	if not await _chemin("terrasses",acces.terrasses): return
	if not await _chemin("terrasses_retour",acces.terrasses): return
	if not await _chemin("canal",t.oued.slice(278)): return
	if not await _chemin("aqueduc",acces.aqueduc): return
	await _verifier_halte()
	if not await _chemin("aqueduc_retour",acces.aqueduc): return
	if not await _chemin("balcon",t.balcon.slice(0,41)): return
	if not await _chemin("balcon_retour",t.balcon.slice(0,41)): return
	if not await _chemin("oued_retour",t.oued): return
	for i in d.tables_ouest.size():
		var a:Array=d.tables_ouest[i]
		var piton:=Vector3(a[0],a[1],a[2])
		var juste:=true
		for j in 9:
			var but:=piton+Vector3.RIGHT.rotated(Vector3.UP,j*PI*.25)*(1.02 if j<8 else .0)
			var sol:Vector3=passages.appui(p+but+Vector3.UP*2.)
			if not sol.is_finite() or absf(sol.y-p.y-but.y-.061)>.055 or not joueur.accessible(sol): juste=false
		_ok(juste,"atterrissage_"+str(i))
		controle._touche(KEY_F)
		await _attendre(6)
		joueur.mobile.global_position=p+piton+Vector3.UP*21.
		await _attendre(9)
		controle._touche(KEY_G)
		await _attendre(16)
		_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(p+piton)<.105,"poser_oued_"+str(i))
		await _verifier_halte()

func _plan_faluns(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	var ok:bool=ui.reperes.has_all([231,232,233,234,235,236]) and ui.lieux_002.size()==passages.plan.stations.size() and ui.pages_002.size()==4
	_ok(ok,"acces_faluns")
	if ok:
		for i in range(97,104):
			ui.lieux_002[i].pressed.emit()
			await _attendre(4)
			_ok(ui.carte.pas<.57 and ui.carte.accent==i and ui.reperes[236].visible and ui.lieux_002[i].visible,"faluns_%d"%i)
			if vues and i in [97,99,103]: await controle._photo("abords_plan_faluns_%d"%i)
		ui.reperes[233 if vues else 231].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(21)
	var cible:Vector3=passages.vallee.position(233 if vues else 231)
	_ok(joueur.is_on_floor() and joueur.position.distance_to(passages.salle.position+cible)<.09,"depart_faluns")
	if vues:
		controle._touche(KEY_TAB)
		await _attendre(5)
		await controle._photo("abords_mini_clocher")
		controle._touche(KEY_TAB)
		ui.hide()

func _essai_faluns() -> void:
	ident="faluns"
	var t:Dictionary=passages.plan.pistes
	var a:Dictionary=passages.plan.falun
	_ok(t.falun.size()==711 and t.rouge.size()==407 and t.vergers.size()==260,"longueurs")
	_ok(t.rouge[-1]==t.mine[-1] and t.vergers[-1]==t.falun[-1] and t.vergers[0]==t.rouge[0],"jonctions")
	_ok(t.falun[317]==a.fossiles[0] and t.falun[510]==a.refuge[0] and t.falun[612]==a.clocher[0]
			and t.vergers[141]==a.pigeonnier[0] and t.rouge[244]==a.carriere[0],"sentes")
	await _plan_faluns(false)
	await _verifier_halte()
	if not await _chemin("fossiles",a.fossiles): return
	if not await _chemin("fossiles_retour",a.fossiles): return
	if not await _chemin("prairie_falun_retour",t.falun.slice(0,318)): return
	if not await _chemin("falun_haut",t.falun.slice(0,511)): return
	var cabane:Array=a.refuge+[[2708.45,717.06,21.6],[2705.61,717.06,21.6],[2704.45,718.7,21.662],[2700.8,718.24,21.662],[2698.,717.87,21.662]]
	if not await _chemin("refuge",cabane): return
	await _verifier_halte()
	if not await _chemin("refuge_retour",cabane): return
	if not await _chemin("sous_le_cuivre",t.falun.slice(510,613)): return
	var bourdon:Array=a.clocher+[[3130.,808.,4.03],[3130.,801.4,3.91]]
	if not await _chemin("clocher",bourdon): return
	if not await _chemin("clocher_retour",bourdon): return
	if not await _chemin("haut_corniche",t.falun.slice(612)): return
	if not await _chemin("epaule",a.corniche): return
	if not await _chemin("epaule_retour",a.corniche): return
	if not await _chemin("du_haut_retour",t.vergers.slice(141)): return
	var tour:Array=a.pigeonnier+[[3781.,1625.,3.15],[3781.,1627.,3.15]]
	if not await _chemin("pigeonnier",tour): return
	await _verifier_halte()
	if not await _chemin("pigeonnier_retour",tour): return
	if not await _chemin("au_pressoir_retour",t.vergers.slice(0,142)): return
	if not await _chemin("rouge_est",t.rouge.slice(0,245)): return
	if not await _chemin("carrieres",a.carriere): return
	if not await _chemin("carrieres_retour",a.carriere): return
	if not await _chemin("rouge_ouest",t.rouge.slice(244)): return
	await _verifier_halte()
	if not await _chemin("rive_mine_retour",t.mine): return
	if not await _chemin("rive_mine",t.mine): return
	if not await _chemin("rouge_entier_retour",t.rouge): return
	if not await _chemin("vergers_entier",t.vergers): return
	if not await _chemin("falun_entier_retour",t.falun): return

func _plan_terrasses(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	var ok:bool=ui.reperes.has_all([227,228,229,230]) and ui.lieux_002.size()==passages.plan.stations.size() and ui.pages_002.size()==4
	_ok(ok,"acces_levant")
	if ok:
		for i in [88,89,90,91,92,93,94,95,96]:
			ui.lieux_002[i].pressed.emit()
			await _attendre(4)
			_ok(ui.carte.pas<.98 and ui.carte.accent==i and ui.reperes[230].visible and ui.lieux_002[i].visible,"levant_%d"%i)
			if vues and i in [90,91,94]: await controle._photo("abords_plan_levant_%d"%i)
		ui.reperes[230 if vues else 227].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(21)
	var cible:Vector3=passages.vallee.position(230 if vues else 227)
	_ok(joueur.is_on_floor() and joueur.position.distance_to(passages.salle.position+cible)<.09,"depart_levant")
	if vues:
		controle._touche(KEY_TAB)
		await _attendre(5)
		await controle._photo("abords_mini_verger")
		controle._touche(KEY_TAB)
		ui.hide()

func _parcelle(nom:String,points:Array) -> bool:
	var voie:Array=[]
	var p:Vector3=passages.salle.position
	for i in range(1,points.size()):
		var a:Vector2=points[i-1]
		var b:Vector2=points[i]
		var n:=ceili(a.distance_to(b)/.57)
		for j in range(0 if i==1 else 1,n+1):
			var t:=a.lerp(b,float(j)/n)
			var sol:Vector3=passages.appui(p+Vector3(t.x,5.42 if nom in ["presse","abri"] else 7.72,t.y))
			if not sol.is_finite() or not joueur.accessible(sol):
				print("Passage à rouvrir ",nom," ",t," ",sol-p)
				_ok(false,"approche_"+nom)
				return false
			voie.append([t.x,t.y,sol.y-p.y-.061])
	if not await _chemin(nom,voie): return false
	return await _chemin(nom+"_retour",voie)

func _essai_terrasses() -> void:
	ident="terrasses"
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var t:Dictionary=d.pistes
	var s:Dictionary=d.sources
	_ok(t.flanc.size()==824 and t.flanc[177]==s.voie[0] and t.flanc[-1]==t.rouge[0] and t.rouge[0]==t.vergers[0],"jonctions")
	_ok(d.verger.size()==102 and s.arbres.size()==90 and d.balcons.size()==6 and s.eaux.size()==3 and passages.banques.has_all(["terrasses","centre","falun","flanc"]),"verger")
	await _plan_terrasses(false)
	await _verifier_halte()
	for bassin:Dictionary in s.eaux:
		var cote:=Vector3(bassin.centre[0],bassin.eau,bassin.centre[1])
		var fond:Vector3=passages.appui(p+cote+Vector3.UP*.48)
		_ok(fond.is_finite() and absf(fond.y-p.y-cote.y+.214)<.032,"source_"+str(cote.x))
	if not await _chemin("source_haute",s.voie): return
	if not await _chemin("source_haute_retour",s.voie): return
	if not await _chemin("vers_spire_retour",t.flanc.slice(0,178)): return
	if not await _chemin("flanc_entier",t.flanc): return
	await _verifier_halte()
	var q:=Vector2(4380.,1960.)
	if not await _parcelle("presse",[q,Vector2(4389.5,1956.),Vector2(4392.,1957.6)]): return
	if not await _parcelle("abri",[q,Vector2(4372.,1968.),Vector2(4369.49,1973.83)]): return
	if not await _parcelle("pommiers",[q,Vector2(4369.25,1927.75),Vector2(4406.88,1922.45)]): return
	if not await _parcelle("fruitiers",[q,Vector2(4350.,1969.38),Vector2(4358.26,1987.24),Vector2(4320.28,1996.13)]): return
	if not await _chemin("rouge",t.rouge): return
	if not await _chemin("rouge_retour",t.rouge): return
	if not await _chemin("vergers",t.vergers): return
	if not await _chemin("vergers_retour",t.vergers): return
	if not await _chemin("flanc_nord_retour",t.flanc.slice(177)): return
	for i in d.balcons.size():
		var a:Array=d.balcons[i]
		var piton:=Vector3(a[0],a[1],a[2])
		var juste:=true
		for j in 9:
			var but:=piton+Vector3.RIGHT.rotated(Vector3.UP,j*PI*.25)*(1.02 if j<8 else .0)
			var sol:Vector3=passages.appui(p+but+Vector3.UP*2.)
			if not sol.is_finite() or absf(sol.y-p.y-but.y-.061)>.055 or not joueur.accessible(sol): juste=false
		_ok(juste,"atterrissage_"+str(i))
		if i not in [0,3]: continue
		controle._touche(KEY_F)
		await _attendre(6)
		joueur.mobile.global_position=p+piton+Vector3.UP*21.
		await _attendre(9)
		controle._touche(KEY_G)
		await _attendre(16)
		_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(p+piton)<.105,"poser_balcon_"+str(i))
		await _verifier_halte()

func _plan_craie(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	var ok:bool=ui.reperes.has_all([225,226]) and ui.lieux_002.size()==passages.plan.stations.size() and ui.pages_002.size()==4
	_ok(ok,"acces_craie")
	if ok:
		for i in [80,81,83,85,87]:
			ui.lieux_002[i].pressed.emit()
			await _attendre(4)
			_ok(ui.carte.pas<.61 and ui.carte.accent==i and ui.reperes[226].visible and ui.lieux_002[i].visible,"craie_%d"%i)
			if vues and i in [81,83,85]: await controle._photo("abords_plan_craie_%d"%i)
		ui.reperes[225].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(20)
	_ok(joueur.is_on_floor() and joueur.position.distance_to(passages.salle.position+passages.vallee.position(225))<.09 and absf(joueur.tangage-.213)<.006,"depart_filets")
	if vues:
		controle._touche(KEY_TAB)
		await _attendre(5)
		await controle._photo("abords_mini_filets")
		controle._touche(KEY_TAB)
		ui.hide()

func _essai_craie() -> void:
	ident="craie"
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var t:Dictionary=d.pistes
	_ok(t.brume.size()==467 and t.brume[-1]==t.flanc[0] and t.flanc.size()>=24 and d.craie.size()==8 and passages.banques.has_all(["brume","craie"]),"jonction")
	await _plan_craie(false)
	_ok(passages.vallee.ressauts.size()==2 and passages.vallee.ressauts[0].playing and passages.vallee.ressauts[1].playing and not passages.vallee.filet.playing,"eau_cascade")
	await _verifier_halte()
	for bassin:Dictionary in d.craie:
		var cote:=Vector3(bassin.centre[0],bassin.eau,bassin.centre[1])
		var fond:Vector3=passages.appui(p+cote+Vector3.UP*.48)
		_ok(fond.is_finite() and fond.y<=p.y+cote.y+.064 and fond.y>=p.y+cote.y-.25,"vasque_"+str(cote.x))
		if not fond.is_finite() or fond.y>p.y+cote.y+.064: print("Vasque ",cote," fond ",fond-p)
	if not await _chemin("filets_retour",t.brume.slice(0,215)): return
	if not await _chemin("brume",t.brume): return
	_ok(not passages.vallee.ressauts[0].playing and not passages.vallee.ressauts[1].playing,"silence_spire")
	if not await _chemin("flanc",t.flanc.slice(0,24)): return
	if not await _chemin("flanc_retour",t.flanc.slice(0,24)): return
	if not await _chemin("brume_retour",t.brume.slice(214)): return
	var haut:Vector3=Vector3.ZERO
	for a:Array in d.cimes_spire:
		var piton:=Vector3(a[0],a[1],a[2])
		if piton.y>haut.y: haut=piton
		var juste:=true
		for i in 9:
			var but:=piton+Vector3.RIGHT.rotated(Vector3.UP,i*PI*.25)*(1.02 if i<8 else .0)
			var sol:Vector3=passages.appui(p+but+Vector3.UP*2.)
			if not sol.is_finite() or absf(sol.y-p.y-but.y-.061)>.055 or not joueur.accessible(sol): juste=false
		_ok(juste,"piton_"+str(piton.x))
	controle._touche(KEY_F)
	await _attendre(5)
	joueur.mobile.global_position=p+haut+Vector3.UP*21.
	await _attendre(9)
	controle._touche(KEY_G)
	await _attendre(16)
	_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(p+haut)<.105,"poser_spire")
	await _verifier_halte()

func _plan_mare(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	var ok:bool=ui.reperes.has_all([223,224]) and ui.lieux_002.size()==passages.plan.stations.size()
	_ok(ok,"acces_mare")
	if ok:
		for i in [72,74,76,79]:
			ui.lieux_002[i].pressed.emit()
			await _attendre(4)
			_ok(ui.carte.pas<.81 and ui.carte.accent==i and ui.reperes[224].visible and ui.lieux_002[i].visible,"mare_%d"%i)
			if vues and i in [72,76]: await controle._photo("abords_plan_mare_%d"%i)
		ui.reperes[224].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(20)
	_ok(joueur.is_on_floor() and joueur.position.distance_to(passages.salle.position+passages.vallee.position(224))<.09,"depart_ponton")
	if vues:
		controle._touche(KEY_TAB)
		await _attendre(5)
		await controle._photo("abords_mini_mare")
		controle._touche(KEY_TAB)
		ui.hide()

func _essai_mare() -> void:
	ident="mare"
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var t:Dictionary=d.pistes
	var m:Dictionary=d.mare
	_ok(t.bambou.size()==382 and t.bambou[-1]==t.brume[0] and t.brume.size()==467 and m.ponton.size()==170,"pistes")
	await _plan_mare(false)
	await _verifier_halte()
	var pont:Array=[]
	var manques:=0
	var essais:=0
	for i in m.ponton.size():
		var a:Array=m.ponton[maxi(0,i-1)]
		var b:Array=m.ponton[mini(m.ponton.size()-1,i+1)]
		var r:Array=m.ponton[i]
		var normal:=Vector3(b[1]-a[1],0.,a[0]-b[0]).normalized()
		for j in [-1,0,1]:
			var but:Vector3=p+Vector3(r[0],1.3,r[1])+normal*(.56*j)
			var sol:Vector3=passages.appui(but+Vector3.UP*.708)
			essais+=1
			if not sol.is_finite() or absf(sol.y-but.y-.061)>.054 or not joueur.accessible(sol):
				if manques<3: print("Écart platelage ",i," ",j," à ",but-p," sol ",sol-p)
				manques+=1
		pont.append([r[0],r[1],1.3])
	print("Platelage sondé ",essais," points, ",manques," défauts")
	_ok(manques==0,"lames")
	var lignes:Dictionary={}
	for k:String in m.sentes:
		var voie:Array=[]
		for r:Array in m.sentes[k]:
			var sol:Vector3=passages.appui(p+Vector3(r[0],6.,r[1]))
			if not sol.is_finite():
				_ok(false,"sente_"+k)
				return
			voie.append([r[0],r[1],sol.y-p.y-.061])
		lignes[k]=voie
	if not await _chemin("ponton",pont): return
	if not await _chemin("ponton_retour",pont): return
	if not await _chemin("nord_retour",lignes.nord): return
	if not await _chemin("brume",t.brume.slice(14,55)): return
	if not await _chemin("brume_retour",t.brume.slice(0,55)): return
	if not await _chemin("clairiere_retour",t.bambou.slice(352)): return
	if not await _chemin("rive_sud",lignes.sud): return
	if not await _chemin("rive_sud_retour",lignes.sud): return
	if not await _chemin("joncs_retour",t.bambou.slice(233,353)): return
	if not await _chemin("trouee",lignes.joncs): return
	if not await _chemin("trouee_retour",lignes.joncs): return
	if not await _chemin("sous_bois_retour",t.bambou.slice(0,234)): return
	if not await _chemin("bambou",t.bambou): return
	if not await _chemin("brume_nord",t.brume.slice(0,15)): return
	if not await _chemin("nord",lignes.nord): return
	var bord:Vector3=p+Vector3(3550.,1.3,7081.)
	controle._touche(KEY_F)
	await _attendre(5)
	joueur.mobile.global_position=bord+Vector3.UP*26.
	await _attendre(7)
	controle._touche(KEY_G)
	await _attendre(12)
	_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(bord)<.1,"poser_ponton")
	await _verifier_halte()

func _plan_parvis(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	var ok:bool=ui.reperes.has_all([221,222]) and ui.lieux_002.size()==passages.plan.stations.size()
	_ok(ok,"acces_parvis")
	if ok:
		for i in [65,67,69]:
			ui.lieux_002[i].pressed.emit()
			await _attendre(5)
			_ok(ui.carte.pas<1.12 and ui.carte.accent==i and ui.reperes[222].visible and ui.lieux_002[i].visible,"parvis_%d"%i)
			if vues and i!=67: await controle._photo("abords_plan_parvis_%d"%i)
		ui.reperes[221].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(18)
	var p:Vector3=passages.salle.position
	_ok(joueur.is_on_floor() and joueur.position.distance_to(p+passages.vallee.position(221))<.09,"depart_rosace")
	if vues:
		ui.hide()
		await _attendre(9)

func _essai_parvis() -> void:
	ident="parvis"
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var t:Dictionary=d.pistes
	_ok(passages.vallee.tour!=null and d.lampes_bois.size()==5 and _memoire_001(),"exterieur")
	await _plan_parvis(false)
	await _verifier_halte()
	var route:Array=t.corne
	_ok(route.size()==227 and t.bambou.size()==382 and route[0]==t["t-est"][-1],"entree")
	var avant:Array=route.slice(0,202)+[t.bambou[0]]
	var apres:Array=[t.bambou[0]]+route.slice(202)+[[2247.4,8123.2,0.],[2249.8,8126.4,0.]]
	if not await _chemin("roseaux",t.bambou.slice(0,21)): return
	if not await _chemin("roseaux_retour",t.bambou.slice(0,21)): return
	if not await _chemin("bois_lampes_retour",avant): return
	if not await _chemin("bois_lampes",avant): return
	if not await _chemin("parvis",apres): return
	await _verifier_halte()
	if not await _chemin("parvis_retour",apres): return
	# Visée des deux pointes et du mufle dans le volume porteur depuis la route.
	for cible:Vector3 in [Vector3(2303.4,98.3,8061.2),Vector3(2172.2,98.3,8159.6),Vector3(2230.6,40.5,8100.8)]:
		var oeil:=p+Vector3(2140.,5.986,8060.)
		var choc:Vector3=passages.deplacement(oeil,(p+cible-oeil)*1.12)
		var atteint:bool=choc.distance_to(p+cible)<(2.6 if cible.y<50. else .71)
		print("Depuis la rosace vers ",cible," contact ",choc-p)
		_ok(atteint,"visee_"+str(cible.x))
	for x in [-1,0,1]:
		var u:Vector3=Vector3(.8,0.,-.6)*float(x)*1.77
		var fin:=p+Vector3(2250.4,1.52,8127.2)+u
		var debut:=p+Vector3(2245.,1.52,8120.)+u
		_ok(passages.deplacement(debut,fin-debut).distance_to(fin)<.01,"voute_"+str(x))
	for point:Vector3 in [Vector3(2140.,4.39,8060.),Vector3(2232.,0.,8112.57),Vector3(2192.,4.43,7974.9)]:
		controle._touche(KEY_F)
		await _attendre(5)
		joueur.mobile.global_position=p+point+Vector3.UP*9.
		await _attendre(6)
		controle._touche(KEY_G)
		await _attendre(14)
		_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(p+point)<.11,"survol_"+str(point.x))

func _plan_taran(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	_ok(ui.reperes.has_all([219,220]) and ui.lieux_002.size()==passages.plan.stations.size(),"acces_taran")
	if ui.reperes.has(220) and ui.lieux_002.size()==passages.plan.stations.size():
		ui.lieux_002[59].pressed.emit()
		await _attendre(5)
		_ok(ui.carte.pas<.65 and ui.carte.accent==59 and ui.reperes[219].visible and ui.carte.paysage.size()==9,"plan_taran")
		if vues: await controle._photo("abords_plan_taran")
		ui.lieux_002[63].pressed.emit()
		await _attendre(5)
		_ok(ui.carte.interieur=="chambre" and ui.carte.accent==63,"chambre_haute")
		if vues: await controle._photo("abords_plan_chambre")
		ui.vue_urbus.pressed.emit()
		_ok(ui.carte.interieur.is_empty() and ui.carte.pas<.65,"retour_ville")
		ui.reperes[219].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(17)
	var p:Vector3=passages.salle.position
	_ok(joueur.is_on_floor() and joueur.position.distance_to(p+passages.vallee.position(219))<.09,"depart_bois")
	if vues:
		ui.hide()
		await _attendre(9)
		await controle._photo("abords_depart_bois")

func _tar(nom:String,points:Array) -> bool:
	var a:Array=[]
	for q:Array in points: a.append([q[0],q[1],3.])
	if not await _chemin("taran_"+nom,a): return false
	return await _chemin("taran_"+nom+"_retour",a)

func _essai_taran() -> void:
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var t:Dictionary=d.pistes
	ident="taran"
	_ok(passages.banques.has_all(["taran","chaussee"]) and _memoire_001(),"banques")
	_ok(t.paves[-1]==t.taran[0] and t.taran[-1]==t["t-est"][0] and t["t-est"][-1]==t.corne[0],"raccords")
	await _plan_taran(false)
	if not await _chemin("dans_taran",t.taran): return
	if not await _chemin("sortie_taran",t["t-est"]+t.corne.slice(1,9)): return
	if not await _chemin("sortie_taran_retour",t["t-est"]+t.corne.slice(1,9)): return
	var chambre:Array=[]
	for q:Array in d.taran.lieux.chambre: chambre.append([q[0],q[1],3.])
	chambre.append_array([[1167.,7921.,3.],[1167.,7909.,9.4]])
	for q:Array in d.plans_urbus.chambre.ligne: chambre.append([q[0],q[1],9.4])
	if not await _chemin("chambre_taran",chambre): return
	var yeux:Vector3=joueur.position+Vector3.UP*joueur.YEUX
	var libres:=0
	for cible:Vector3 in [Vector3(1182.,3.052,7866.),Vector3(1180.63,3.994,7865.812),Vector3(1182.338,4.012,7865.73),Vector3(1194.,3.15,7880.)]:
		var rayon:=PhysicsRayQueryParameters3D.create(yeux,yeux.lerp(p+cible,.981),passages.COUCHE)
		var choc:Dictionary=passages.sonder(rayon)
		if choc.is_empty(): libres+=1
		else: print("Vue de Taran masquée ",cible," à ",choc.position-p)
	_ok(libres==4,"regard_tapis")
	var bord:Array=[[1170.26,7903.,9.4],[1171.74,7903.,9.4],[1171.,7903.,9.4]]
	for i in bord.size():
		if not await _chemin("appui_fenetre_"+str(i),[bord[i]]): return
		var point:Vector3=joueur.position+Vector3.UP*joueur.YEUX
		for cible:Vector3 in [Vector3(1182.,3.052,7866.),Vector3(1180.63,3.994,7865.812),Vector3(1182.338,4.012,7865.73)]:
			var rayon:=PhysicsRayQueryParameters3D.create(point,point.lerp(p+cible,.981),passages.COUCHE)
			_ok(passages.sonder(rayon).is_empty(),"regard_lateral_%d_%s"%[i,str(cible.x)])
	if not await _chemin("chambre_taran_retour",chambre): return
	for lieu:String in d.taran.lieux:
		if lieu=="chambre": continue
		if not await _tar(lieu,d.taran.lieux[lieu]): return
	for t0:Array in [[1160.,7790.],[1250.,7880.],[1070.,7880.]]:
		controle._touche(KEY_F)
		await _attendre(6)
		joueur.mobile.global_position=p+Vector3(t0[0],42.,t0[1])
		await _attendre(6)
		controle._touche(KEY_G)
		await _attendre(14)
		var ici:Vector3=joueur.position-p
		_ok(not joueur.libre and joueur.is_on_floor() and ici.y>26. and ici.y<33. and Vector2(ici.x-t0[0],ici.z-t0[1]).length()<.116,"couronne_"+str(t0[0]))
	joueur.placer(p+Vector3(1194.,3.055,7880.),0.,0.,true)
	await _attendre(9)
	if not await _chemin("dans_taran_retour",t.taran): return
	joueur.placer(p+Vector3(1194.,3.055,7880.),0.,0.,true)
	await _attendre(9)
	_ok(d.taran.portes.size()==46,"seuils")
	for porte:Dictionary in d.taran.portes:
		if not await _tar("porte_"+str(int(porte.index)),porte.trajet): return

func _plan_foret(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	_ok(ui.reperes.has_all([217,218]) and ui.lieux_002.size()==passages.plan.stations.size(),"acces_foret")
	if ui.reperes.has(218) and ui.lieux_002.size()==passages.plan.stations.size():
		ui.lieux_002[50].pressed.emit()
		await _attendre(5)
		_ok(ui.carte.pas<1.6 and ui.carte.accent==50 and ui.reperes[217].visible,"plan_coude")
		if vues: await controle._photo("abords_plan_coude")
		ui.lieux_002[54].pressed.emit()
		await _attendre(5)
		_ok(ui.carte.pas<1.6 and ui.carte.accent==54 and ui.carte.centre.distance_to(Vector2(460.,7170.))<1.,"plan_lisiere")
		if vues: await controle._photo("abords_plan_lisiere")
		ui.reperes[218].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(16)
	var p:Vector3=passages.salle.position
	_ok(joueur.is_on_floor() and joueur.position.distance_to(p+passages.vallee.position(218))<.09 and absf(joueur.tangage-.021)<.005,"depart_lisiere")
	if vues:
		ui.hide()
		await _attendre(9)
		await controle._photo("abords_depart_lisiere")

func _essai_foret() -> void:
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var t:Dictionary=d.pistes
	ident="foret"
	_ok(t.defile[-1]==t.paves[0] and passages.banques.has_all(["foret","defile"]) and _memoire_001(),"banque_foret")
	await _plan_foret(false)
	var lisiere:=p+Vector3(460.,3.32,7170.)
	var oeil:=lisiere+Vector3.UP*1.50
	var direction:Vector3=Vector3(1860.,45.,1050.).normalized()
	_ok((-joueur.camera.global_basis.z).dot(direction)>.999,"direction_tour")
	var ancienne:int=jeu.profil.donnees.horizon
	var tour:MeshInstance3D=passages.vallee.tour
	for distance in [750,1800,4200]:
		jeu._modifier("horizon",distance)
		await _attendre(5)
		_ok(tour!=null and tour.is_visible_in_tree()==(distance==4200),"champ_tour_"+str(distance))
	jeu._modifier("horizon",ancienne)
	await _attendre(5)
	for point:Vector3 in [Vector3(2303.4,98.3,8061.2),Vector3(2172.2,98.3,8159.6),Vector3(2320.,58.,8220.)]:
		# Les deux premiers repères sont les pointes des cornes. Le dernier
		# vise le centre du cylindre, derrière le relief en saillie. Comparer
		# le premier contact au point mesuré sur Tour002_Lointaine du GLB.
		var axe:Vector3=p+point-oeil
		var attendu:=point if point.x!=2320. else Vector3(2207.52,54.78,8156.50)
		var but:=p+attendu
		var avant:=but-axe.normalized()*.55
		var fin:Vector3=passages.deplacement(oeil,avant-oeil)
		var libre:=fin.distance_to(avant)<.005
		print("Portée libre vers ",point.x," depuis la lisière ",oeil.distance_to(fin))
		if not libre: print("Trouée obstruée à ",fin-p)
		_ok(libre,"trouee_"+str(point.x))
		if point.x==2320.:
			var rayon:=PhysicsRayQueryParameters3D.create(oeil,p+point,passages.COUCHE)
			var choc:Dictionary=passages.sonder(rayon)
			if not choc.is_empty(): print("Contact du relief depuis la lisière ",choc.position-p)
			_ok(not choc.is_empty() and but.distance_to(choc.position)<.02,"premier_contact_tour")
	if not await _chemin("paves",t.paves): return
	if not await _chemin("paves_retour",t.paves): return
	if not await _chemin("vers_coude_retour",t.defile.slice(154)): return
	if not await _chemin("traverse",t.traverse): return
	if not await _chemin("traverse_retour",t.traverse): return
	if not await _chemin("vers_ovale_retour",t.defile.slice(0,155)): return
	if not await _chemin("du_seuil_a_la_lisiere",t.defile): return
	for i in [154,316,485,626,666]:
		var a:Array=t.defile[i]
		var sol:=p+Vector3(a[0],a[2],a[1])
		controle._touche(KEY_F)
		await _attendre(5)
		joueur.mobile.global_position=sol+Vector3.UP*13.
		await _attendre(6)
		controle._touche(KEY_G)
		await _attendre(14)
		_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(sol)<.11,"piste_"+str(i))

func _plan_cuvette(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	_ok(ui.reperes.has_all([215,216]) and ui.lieux_002.size()==passages.plan.stations.size(),"acces_cuvette")
	if ui.reperes.has(215) and ui.lieux_002.size()==passages.plan.stations.size():
		ui.lieux_002[43].pressed.emit()
		await _attendre(6)
		_ok(ui.carte.pas>1.6 and ui.carte.accent==43 and ui.lieux_002[47].visible,"plan_pres")
		if vues: await controle._photo("abords_plan_pres")
		ui.lieux_002[45].pressed.emit()
		await _attendre(6)
		_ok(ui.carte.pas<1.6 and ui.carte.accent==45 and ui.carte.centre.distance_to(Vector2(148.,4237.))<1.,"plan_cuvette")
		_ok(ui.pages_002.size()==4 and ui.reperes[215].visible and ui.reperes[216].get_rect().end.y<=662.,"acces_mesa")
		ui.pages_002[0].pressed.emit()
		_ok(ui.reperes[201].visible and not ui.reperes[215].visible and ui.reperes[212].get_rect().end.y<=662.,"acces_urbus")
		ui.pages_002[1].pressed.emit()
		await _attendre(3)
		if vues: await controle._photo("abords_plan_cuvette")
		ui.reperes[215].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(16)
	var p:Vector3=passages.salle.position
	_ok(joueur.is_on_floor() and joueur.position.distance_to(p+passages.vallee.position(215))<.09 and absf(joueur.tangage+.191)<.005,"depart_mesa")
	if vues:
		controle._touche(KEY_TAB)
		await _attendre(6)
		await controle._photo("abords_mini_mesa")
		controle._touche(KEY_TAB)
		ui.hide()
		await _attendre(8)
		await controle._photo("abords_depart_mesa")

func _essai_cuvette() -> void:
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var t:Dictionary=d.pistes
	ident="cuvette"
	_ok(t.bassin[-1]==t.defile[0] and t.bassin[499].slice(0,2)==d.montee[0].slice(0,2),"raccord")
	_ok(passages.banques.has_all(["bassin","cuvette"]) and _memoire_001(),"banque_cuvette")
	await _plan_cuvette(false)
	var sommet:=p+Vector3(66.,24.9384,4179.)
	# La visée porte sur des pentes parfois trop raides pour y atterrir.
	# La requête de vol charge les secteurs du segment, y compris au-delà de 64 m.
	for cible:Vector2 in [Vector2(160.,4220.),Vector2(160.,4320.),Vector2(160.,4120.)]:
		var but:=p+Vector3(cible.x,3.55,cible.y)
		var clair:=true
		for decalage:Vector3 in [Vector3.ZERO,Vector3(-.5,0.,-.5),Vector3(.5,0.,.5)]:
			var oeil:=sommet+Vector3.UP*1.50+decalage
			var fin:Vector3=passages.deplacement(oeil,but-oeil)
			if fin.distance_to(but)>.005:
				print("Vue de la mesa ",cible," masquée en ",fin-p)
				clair=false
		_ok(clair,"vue_"+str(cible.y))
	if not await _chemin("montee_mesa_retour",d.montee): return
	if not await _chemin("nord_ovale_retour",t.bassin.slice(0,500)): return
	if not await _chemin("prairies_centrales",t.bassin): return
	if not await _chemin("defile",t.defile): return
	if not await _chemin("defile_retour",t.defile): return
	if not await _chemin("entree_ovale_retour",t.bassin.slice(499)): return
	if not await _chemin("montee_mesa",d.montee): return
	for lieu:Vector3 in [Vector3(670.,3.7,3320.),Vector3(160.,3.30,4220.),Vector3(160.,3.30,4320.),sommet-p]:
		controle._touche(KEY_F)
		await _attendre(6)
		joueur.mobile.global_position=p+lieu+Vector3.UP*30.
		await _attendre(6)
		controle._touche(KEY_G)
		await _attendre(14)
		_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(p+lieu)<.11,"poser_"+str(lieu.z))

func _plan_fourche(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	_ok(ui.reperes.has_all([213,214]) and ui.lieux_002.size()==passages.plan.stations.size(),"acces_fourche")
	if ui.reperes.has(214) and ui.lieux_002.size()==passages.plan.stations.size():
		ui.lieux_002[38].pressed.emit()
		await _attendre(6)
		_ok(ui.carte.pas>1.6 and ui.carte.accent==38 and ui.lieux_002[40].visible,"plan_ravin")
		var cadres:Array=[]
		var separes:=true
		for bouton:Button in ui.secteurs_002+ui.lieux_002:
			if not bouton.visible: continue
			for precedent:Rect2 in cadres:
				if bouton.get_rect().intersects(precedent):
					if separes: print("Chevauchement ",bouton.text," ",bouton.get_rect()," ",precedent)
					separes=false
			cadres.append(bouton.get_rect())
		for bouton:Button in ui.reperes.values():
			if not bouton.visible: continue
			for precedent:Rect2 in cadres:
				if bouton.get_rect().intersects(precedent):
					if separes: print("Chevauchement ",bouton.text," ",bouton.get_rect()," ",precedent)
					separes=false
			cadres.append(bouton.get_rect())
		_ok(separes,"grille_des_acces")
		if vues: await controle._photo("abords_plan_ravin")
		ui.lieux_002[41].pressed.emit()
		await _attendre(6)
		if vues: await controle._photo("abords_plan_relais")
		ui.reperes[214].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(14)
	_ok(joueur.is_on_floor() and joueur.position.distance_to(passages.salle.position+passages.vallee.position(214))<.09,"depart_ravin")
	if vues:
		controle._touche(KEY_TAB)
		await _attendre(6)
		await controle._photo("abords_mini_ravin")
		controle._touche(KEY_TAB)
		ui.hide()
		await _attendre(8)
		await controle._photo("abords_depart_ravin")

func _essai_fourche() -> void:
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var t:Dictionary=d.pistes
	ident="fourche"
	_ok(t.couloir[0]==t.pont[0] and t.liaison[0]==t["ouest-haut"][0] and t.relais[-1]==t.liaison[-1] and t.bassin[0]==t.relais[-1],"voies")
	await _plan_fourche(false)
	var lit:Array=d.faille.lit
	var col:Array=t.couloir.slice(130)
	col.append_array(t.liaison.slice(219))
	# L’entrée se fait depuis la voie haute et la sortie depuis le fond.
	if not await _chemin("remontee_retour",lit): return
	if not await _chemin("remontee",lit): return
	if not await _chemin("jusqu_fourche",col): return
	for cle in ["bassin","bassin_retour","relais_retour","relais","liaison_retour","ouest-haut","ouest-haut_retour","liaison","jusqu_fourche_retour"]:
		var id:String=cle.trim_suffix("_retour")
		if not await _chemin(cle,col if id=="jusqu_fourche" else t[id]): return
	var avant:Array=t.couloir.slice(0,131)
	if not await _chemin("haut_retour",avant): return
	if not await _chemin("haut",avant): return
	var roche:Vector3=passages.appui(p+Vector3(895.,6.,2516.))
	_ok(roche.is_finite() and absf(roche.y-p.y-1.44)<.11,"pierre_ronde")
	for i in [68,125,179,213]:
		var a:Array=lit[i]
		var sol:=p+Vector3(a[0],a[2],a[1])
		controle._touche(KEY_F)
		await _attendre(5)
		joueur.mobile.global_position=sol+Vector3.UP*15.
		await _attendre(5)
		controle._touche(KEY_G)
		await _attendre(14)
		_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(sol)<.11,"fond_"+str(i))

func _plan_marome(vues:bool) -> void:
	var ui:Control=jeu.interface
	ui.show()
	controle._touche(KEY_M)
	_ok(ui.reperes.has_all([211,212]) and ui.lieux_002.size()==passages.plan.stations.size(),"acces_marome")
	if ui.reperes.has(211) and ui.lieux_002.size()==passages.plan.stations.size():
		ui.lieux_002[33].pressed.emit()
		await _attendre(6)
		_ok(ui.carte.pas<1.6 and ui.carte.centre==Vector2(2121.,2121.) and ui.lieux_002[33].visible,"plan_marome")
		if vues: await controle._photo("abords_plan_marome")
		ui.lieux_002[36].pressed.emit()
		await _attendre(6)
		_ok(ui.carte.pas>1.6 and ui.carte.accent==36,"plan_mine")
		if vues: await controle._photo("abords_plan_mine")
		ui.reperes[211].pressed.emit()
	else: controle._touche(KEY_M)
	Engine.max_fps=0
	await _attendre(14)
	_ok(joueur.is_on_floor() and joueur.position.distance_to(passages.salle.position+passages.vallee.position(211))<.09,"depart_marome")
	if vues:
		controle._touche(KEY_TAB)
		await _attendre(6)
		await controle._photo("abords_mini_marome")
		controle._touche(KEY_TAB)
		ui.hide()

func _essai_marome() -> void:
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var voies:Dictionary=d.pistes
	_ok(d.marome.batiments.size()==25 and d.marome.rues.size()==3 and voies.marome[-1]==voies.bazar[0] and voies.mine[0]==voies.relais[0] and voies.bazar[0]==voies.mine[0],"reseau_marome")
	_ok(passages.banques.has_all(["levant","marome"]) and _memoire_001(),"banques_marome")
	await _plan_marome(false)
	var forge:Array=[]
	for point:Array in [[2167.,2109.],[2176.344,2109.372],[2178.817,2109.582],[2178.859,2111.034],[2178.521,2112.502],[2176.268,2112.758],[2172.531,2112.359],[2171.462,2112.316],[2167.,2109.]]:
		forge.append([point[0],point[1],4.])
	for entree:Array in [["bazar",voies.bazar],["forge",forge],["forge_retour",forge],["bazar_retour",voies.bazar],
			["mine",voies.mine],["mine_retour",voies.mine],["relais",voies.relais],["relais_retour",voies.relais]]:
		if not await _chemin(entree[0],entree[1]): return
	var axes:Array=d.marome.rues.duplicate(true)
	axes.append([[2112.,2129.],[2112.,2149.]])
	axes.append([[2135.,2116.],[2135.,2105.]])
	var tour_puits:Array=[]
	for i in 25:
		var az:=TAU*i/24.
		tour_puits.append([2127.5+cos(az)*3.25,2127.65+sin(az)*3.25])
	axes.append(tour_puits)
	for i in axes.size():
		var ligne:Array=[]
		for t:Array in axes[i]: ligne.append([t[0],t[1],4.])
		var q:Array=ligne[0]
		joueur.placer(p+Vector3(q[0],4.061,q[1]),0.,0.,true)
		await _attendre(8)
		if not await _chemin("rue_marome_"+str(i),ligne): return
		if not await _chemin("rue_marome_"+str(i)+"_retour",ligne): return
	_ok(d.marome.acces.size()==22,"chemins_portes")
	for i in d.marome.acces.size():
		var entree:Array=[]
		for t:Array in d.marome.acces[i]: entree.append([t[0],t[1],4.])
		var q:Array=entree[0]
		joueur.placer(p+Vector3(q[0],4.051,q[1]),0.,0.,true)
		await _attendre(8)
		if not await _chemin("porte_"+str(i),entree): return
		if not await _chemin("porte_"+str(i)+"_retour",entree): return
	ident="puits"
	for cote in [-1,0,1]:
		var toit_puits:Vector3=passages.appui(p+Vector3(2127.5+.613*cote,13.,2127.65+.79*cote))
		_ok(toit_puits.is_finite() and absf(toit_puits.y-p.y-(7.878 if cote==0 else 7.215))<.09,"toit_"+str(cote))
	var fin:Array=voies.mine[-1]
	joueur.placer(p+Vector3(fin[0],fin[2]+.061,fin[1]),0.,0.,true)
	await _attendre(8)
	var approche:Array=[fin]
	for j in 6:
		var sol:Vector3=passages.appui(p+Vector3(2540.,9.,2419.-j))
		if not sol.is_finite():
			_ok(false,"sol_filon")
			return
		approche.append([2540.,2419.-j,sol.y-p.y-.061])
	if not await _chemin("filon",approche): return
	if not await _chemin("filon_retour",approche): return
	var piste:Array=voies.marome.slice(257)
	joueur.placer(p+Vector3(1095.,2.52,950.),-PI*.75,0.,true)
	await _attendre(9)
	if not await _chemin("provisions",piste): return
	if not await _chemin("provisions_retour",piste): return

func _essai_boucles() -> void:
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var rue:Array=[]
	for t:Array in d.annexes[1]: rue.append([t[0],t[1],3.])
	var piste:Array=d.pistes.dorsale
	var suite:Array=d.pistes.marome.slice(257,268)
	# Le regard porte au-dessus de la prairie. La borne reste dans
	# l'angle des deux pistes et le front de roche au bord du sentier.
	var dessus:Vector3=passages.appui(p+Vector3(556.,36.,283.))
	_ok(dessus.is_finite() and dessus.y>17.9,"sommet_boucles")
	var pignon:Vector3=passages.appui(p+Vector3(1086.32,10.,937.51))
	_ok(pignon.is_finite() and pignon.y>4.87,"pierre_des_portes")
	var rocher:Vector3=passages.appui(p+Vector3(932.,11.,449.5))
	_ok(rocher.is_finite() and rocher.y>4.43,"jalon_terrasses")
	_ok(rue[-1]==piste[0] and piste[-1]==[1095.,950.,2.46] and Vector2(suite[0][0],suite[0][1]).distance_to(Vector2(1095,950))<.25,"raccord_est")
	var debut:Array=rue[-7]
	rue=rue.slice(-7)
	joueur.placer(p+Vector3(debut[0],debut[2]+.06,debut[1]),-PI*.5,0.,true)
	await _attendre(8)
	for entree:Array in [["rue_est",rue],["boucles",piste],["jonction",suite],
			["jonction_retour",suite],["boucles_retour",piste],["rue_est_retour",rue]]:
		if not await _chemin(entree[0],entree[1]): return

func _essai_levant() -> void:
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	var debut:Array=d.pistes.marome[0]
	joueur.placer(p+Vector3(debut[0],debut[2]+.06,debut[1]),PI*.5,0.,true)
	await _attendre(8)
	if not await _chemin("marome",d.pistes.marome): return
	if not await _chemin("marome_retour",d.pistes.marome): return
	ident="fossiles"
	await _plan_levant(false)
	if not await _chemin("falun",d.pistes.falun): return
	if not await _chemin("falun_retour",d.pistes.falun): return
	var rose:=p+Vector3(d.rose[0],d.rose[1],d.rose[2])
	_ok(await _suivre(rose+Vector3.UP*.081),"marche_rose")
	for j in 8:
		var cote:=rose+Vector3.RIGHT.rotated(Vector3.UP,j*PI*.25)*2.12
		var marche:Vector3=passages.appui(cote+Vector3.UP*2.)
		if not marche.is_finite() or not await _suivre(marche) or not await _suivre(rose+Vector3.UP*.081):
			_ok(false,"franchissement_rose_"+str(j))
			return
	_ok(true,"huit_directions_rose")
	controle._touche(KEY_F)
	await _attendre(5)
	joueur.mobile.global_position=rose+Vector3.UP*18.
	await _attendre(5)
	controle._touche(KEY_G)
	await _attendre(13)
	_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(rose+Vector3.UP*.081)<.09,"pose_rose")

func _essai_pont() -> void:
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	ident="patures"
	_ok(d.pistes.ravin[-1]==d.pistes.pont[0] and d.pistes.pont[-1]==d.pistes.creux[0] and d.pistes.creux[-1]==d.pistes.liaison[0],"raccord_pont")
	var centre_bois:=Vector2(-1110.,1380.)
	var groupes:Dictionary={}
	var proches:=0
	var min_d:=INF
	for espece:String in d.motifs:
		if not espece.begins_with("Bosquet"): continue
		for pose:Array in d.motifs[espece]:
			var ecart:=Vector2(pose[0],pose[2])-centre_bois
			min_d=minf(min_d,ecart.length())
			if ecart.length()>=57.: continue
			proches+=1
			groupes[Vector2i(signi(int(ecart.x*100.)),signi(int(ecart.y*100.)))]=true
	_ok(proches==d.faille.arbres_bas and groupes.size()==4 and min_d>8.6 and min_d<14.,"lisiere_du_creux")
	_ok(passages.banques.has("sud") and _memoire_001(),"banque_sud")
	var debut:Array=d.pistes.ravin[0]
	joueur.placer(p+Vector3(debut[0],debut[2]+.06,debut[1]),PI*.5,0.,true)
	await _attendre(8)
	if not await _sud(d): return
	var centre:=p+Vector3(-830.,0.,1130.)
	var bas:Vector3=passages.appui(centre)
	var haut:Vector3=passages.appui(centre+Vector3.UP*18.)
	_ok(bas.is_finite() and haut.is_finite() and absf(haut.y-6.061)<.008 and absf(bas.y+3.939)<.008,"surfaces_du_pont")
	var droite:=Vector3(1.,0.,1.).normalized()
	var lit:Array=[]
	for i in range(-48,49,3):
		var q:=centre+droite*i-p
		lit.append([q.x,q.z,-4.])
	joueur.placer(centre-droite*48.-Vector3.UP*3.94,-PI*.75,0.,true)
	await _attendre(9)
	if not await _chemin("sous_le_pont",lit): return
	if not await _chemin("sous_le_pont_retour",lit): return
	for altitude in [0.,18.]:
		controle._touche(KEY_F)
		await _attendre(5)
		joueur.mobile.global_position=centre+Vector3.UP*altitude
		await _attendre(4)
		controle._touche(KEY_G)
		await _attendre(13)
		var attendu:=6. if altitude>0. else -4.
		_ok(not joueur.libre and joueur.is_on_floor() and absf(joueur.position.y-attendu)<.096,"pose_"+str(altitude))

func _sud(d:Dictionary) -> bool:
	for cle in ["ravin","pont","creux","liaison"]:
		if not await _chemin(cle,d.pistes[cle]): return false
	for cle in ["liaison","creux","pont","ravin"]:
		if not await _chemin(cle+"_retour",d.pistes[cle]): return false
	return true

func _essai_ouest() -> void:
	var d:Dictionary=passages.plan
	var p:Vector3=passages.salle.position
	ident="savane"
	_ok(d.pistes.herbes[-1]==d.pistes.vallon[0] and d.pistes.vallon[-1]==d.pistes.desert[0],"raccord_ouest")
	_ok(passages.banques.has("ouest") and _memoire_001(),"banque_ouest")
	for x in [-425.25,-425.,-424.75]:
		var sol:Vector3=passages.appui(p+Vector3(x,11.,90.11))
		_ok(sol.is_finite() and joueur.accessible(sol) and absf(sol.y-3.97)<.08,"couture_"+str(x))
	var bas:=p+Vector3(-1640.,3.,750.)
	var haut:=p+Vector3(-1640.,8.,735.)
	var a:Vector3=passages.appui(bas+Vector3.UP*2.)
	var b:Vector3=passages.appui(haut+Vector3.UP*2.)
	_ok(a.distance_to(bas)<.09 and b.distance_to(haut)<.09 and absf(b.y-a.y-5.)<.003,"cinq_metres")
	var debut:Array=d.pistes.herbes[0]
	joueur.placer(p+Vector3(debut[0],debut[2]+.06,debut[1]),PI*.5,0.,true)
	await _attendre(8)
	if not await _ouest(d): return
	controle._touche(KEY_F)
	await _attendre(4)
	joueur.mobile.global_position=haut+Vector3.UP*21.
	await _attendre(4)
	controle._touche(KEY_G)
	await _attendre(12)
	_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(haut)<.09,"poser_sur_replat")

func _ouest(d:Dictionary) -> bool:
	for cle in ["herbes","vallon","desert"]:
		if not await _chemin(cle,d.pistes[cle]): return false
	if not await _chemin("desert_retour",d.pistes.desert): return false
	# La marche rejoint le guet par l'épaulement en retrait du nez de roche.
	var par_le_flanc:Array=[]
	for q:Vector2 in [Vector2(-1640,750),Vector2(-1683,750),Vector2(-1683,733),Vector2(-1654,731),Vector2(-1640,735)]:
		var sol:Vector3=passages.appui(passages.salle.position+Vector3(q.x,13.,q.y))
		par_le_flanc.append([q.x,q.y,sol.y-.061])
	if not await _chemin("replat",par_le_flanc): return false
	if not await _guet(): return false
	if not await _chemin("replat_retour",par_le_flanc): return false
	for cle in ["vallon","herbes"]:
		if not await _chemin(cle+"_retour",d.pistes[cle]): return false
	return true

func _guet() -> bool:
	var centre:Vector3=passages.salle.position
	var rebord:=centre+Vector3(-1640.,8.06,744.15)
	var haut:=centre+Vector3(-1640.,8.,735.)
	var fond:=centre+Vector3(-1640.,3.2,750.)
	var appui:Vector3=passages.appui(rebord+Vector3.UP)
	_ok(appui.is_finite() and appui.distance_to(rebord)<.14,"levre")
	if not appui.is_finite(): return false
	var heurts:int=joueur.nbr_collisions
	if not await _suivre(rebord):
		_ok(false,"acces_levre")
		return false
	var regard:Vector3=joueur.position+Vector3.UP*1.61
	var vise:Vector3=passages.deplacement(regard,fond-regard)
	print("Vue du guet ",regard-centre," vers ",vise-centre)
	_ok(vise.distance_to(fond)<.002 and joueur.is_on_floor(),"fond_visible")
	if not await _suivre(haut):
		_ok(false,"sortie_levre")
		return false
	_ok(heurts==joueur.nbr_collisions and joueur.position.distance_to(haut)<.14,"retour_levre")
	return true

func _bords() -> void:
	var v=passages.vallee
	var centre:Vector3=passages.salle.position
	var ok:=true
	# Dans le sens de chaque normale, la caméra s'arrête sur le même mur
	# que le contour du plan, 24 cm avant sa face intérieure.
	for i in v.contour.size():
		var a:Vector2=v.contour[i-1]
		var b:Vector2=v.contour[i]
		var m:=a.lerp(b,.5)
		var u:=Vector3(b.y-a.y,0.,a.x-b.x).normalized()
		var p:=Vector3(m.x,93.,m.y)
		var choc:Vector3=passages.deplacement(centre+p-u*18.,u*24.)
		if not (v.au_bord(p-u*7.) and not v.au_bord(p-u*13.) and choc.distance_to(centre+p-u*.24)<.022):
			print("Contour ",i," à ",p," attendu ",p-u*.24," contact ",choc-centre," marge ",v.au_bord(p-u*7.)," / ",v.au_bord(p-u*13.))
			ok=false
	_ok(ok,"limites_de_la_vallee")
	for q:Vector3 in [Vector3(-244.,6.,10.),Vector3(0.,6.,293.)]:
		var dir:=Vector3.LEFT if q.x<0. else Vector3.BACK
		var fin:Vector3=passages.deplacement(centre+q-dir*4.,dir*8.)
		_ok(not v.au_bord(q) and fin.distance_to(centre+q+dir*4.)<.001,"ouverture_"+str(int(q.z)))

func _sommet() -> bool:
	# Sondages hors du talus V1. La crête doit porter la capsule sans
	# prolonger son appui dans le vide au-dessus de la corniche.
	var centre:Vector3=passages.salle.position
	var traces:Dictionary={}
	for p:Vector3 in [Vector3(915.,78.,-417.),Vector3(925.,78.,-412.)]:
		var station:="crete_"+str(int(p.x))
		var sol:Vector3=passages.appui(centre+p)
		var valide:bool=sol.is_finite() and absf(sol.y-centre.y-.061-64.)<.12
		if sol.is_finite(): traces[station]=sol.y-centre.y-.061
		_ok(valide,station)
		if not valide: continue
		controle._touche(KEY_F)
		await _attendre(4)
		joueur.mobile.global_position=centre+p
		await _attendre(4)
		controle._touche(KEY_G)
		await _attendre(10)
		var pose:bool=not joueur.libre and joueur.is_on_floor() and absf(joueur.position.y-sol.y)<.09
		_ok(pose,"pose_"+station)
		if not pose: return false
	var ciel:Vector3=passages.appui(centre+Vector3(915.,78.,-406.4))
	var toit:Vector3=passages.appui(centre+Vector3(915.,46.,-406.4))
	_ok(not ciel.is_finite(),"vide_devant_crete")
	if toit.is_finite(): traces["corniche"]=toit.y-centre.y-.061
	_ok(toit.is_finite() and absf(toit.y-centre.y-.061-40.1205)<.05,"corniche_porte")
	controle.mesures["sommet"]=traces
	print("Appuis sommet ",traces)
	return true

func _volees() -> bool:
	# Sondage indépendant du plan incliné importé. Un point par marche,
	# puis passage de la capsule le long de chaque garde-corps.
	var d:Dictionary=passages.plan
	var points:Array[Vector3]=[]
	var amorces:Array=[]
	for i in range(1,d.axe.size()):
		if d.cotes[i-1]<=0.: break
		if d.cotes[i-1]==d.cotes[i] or (i>1 and d.cotes[i-2]!=d.cotes[i-1]): continue
		amorces.append(i-1)
	_ok(amorces.size()==4,"quatre_pentes")
	if amorces.size()!=4: return false
	for i:int in amorces:
		var a:Array=d.axe[i]
		var sens:float=signf(d.axe[i+1][0]-a[0])
		for k in 48:
			var x:float=(k+.5)/3.
			for rive in [-1,0,1]:
				points.append(Vector3(a[0]+sens*x,d.cotes[i]-x*.5,a[1]+1.27*rive))
	_portance("marches",points)
	for i:int in amorces:
		var a:Array=d.axe[i]
		var sens:float=signf(d.axe[i+1][0]-a[0])
		for rive in [-1,1]:
			var ligne:Array=[]
			for x in [.68,4.,8.,12.,15.32]:
				ligne.append([a[0]+sens*x,a[1]+1.27*rive,d.cotes[i]-x*.5])
			var p:Array=ligne[0]
			joueur.placer(passages.salle.position+Vector3(p[0],p[2]+.061,p[1]),-sens*PI*.5,-.17,true)
			await _attendre(10)
			var nom:="volee_%d_%s"%[i,"nord" if rive<0 else "sud"]
			if not await _chemin(nom,ligne): return false
			if not await _chemin(nom+"_retour",ligne): return false
	return true

func _portance(nom:String,points:Array[Vector3]) -> void:
	var decalage:=0.
	var libres:=0
	for p:Vector3 in points:
		var q:Vector3=passages.salle.position+p
		var sol:Vector3=passages.appui(q+Vector3.UP*1.12)
		if not sol.is_finite(): continue
		var d:=absf(sol.y-q.y-.061)
		decalage=maxf(d,decalage)
		if d<.064 and joueur.accessible(sol): libres+=1
	controle.mesures[nom]={"appuis":points.size(),"libres":libres,"ecart_m":decalage}
	print("Appuis ",nom," ",controle.mesures[nom])
	_ok(libres==points.size(),nom)

func _couronne() -> void:
	# La V1 donne les axes des ponts. Contrôler le disque, les deux extrémités
	# et l'espace de la capsule le long de chaque rive, en plus de l'axe.
	var origine:=Vector3.UP*40.
	var points:Array[Vector3]=[]
	_ok(passages.plan.ponts.size()==7,"sept_axes")
	for axe:Array in passages.plan.ponts:
		var u:=Vector3(axe[0],0.,axe[1]).normalized()
		var v:=u.cross(Vector3.UP)
		for cote in [-1,0,1]:
			for i in range(1,149):
				points.append(origine+u*i+v*(.448*cote))
			for fin in [4.85,4.95,5.05,145.95,146.15,147.98,148.01]:
				points.append(origine+u*fin+v*(.448*cote))
	_portance("ponts",points)
	points.clear()
	# Environ un mètre entre les sondes, sur les quatre arcs compris.
	for i in range(992):
		var a:=i*TAU/992.
		for rayon in [146.55,148.,149.45]:
			points.append(origine+Vector3(cos(a),0.,sin(a))*rayon)
	_portance("couronne",points)

func _marche_haute() -> bool:
	# La pose par G contrôle le survol. _maison parcourt la galerie
	# et l’échelle dans les deux sens avant de rejoindre la nef.
	controle._touche(KEY_F)
	await _attendre(4)
	joueur.mobile.global_position=passages.salle.position+Vector3.UP*43.
	await _attendre(4)
	controle._touche(KEY_G)
	await _attendre(10)
	var pose:bool=not joueur.libre and joueur.is_on_floor() and absf(joueur.position.y-40.)<.08
	_ok(pose,"pose_disque")
	if not pose: return false
	controle._touche(KEY_TAB)
	await _attendre(5)
	var mini:Control=jeu.interface.mini
	_ok(mini.galerie.en_haut and mini.site=="Urbus","mini_crete")
	controle._touche(KEY_M)
	_ok(jeu.interface.carte.en_haut and jeu.interface.carte.pas<1.6,"plan_crete")
	controle._touche(KEY_M)
	controle._touche(KEY_TAB)
	Engine.max_fps=0
	for i in passages.plan.ponts.size():
		var axe:Array=passages.plan.ponts[i]
		var u:=Vector2(axe[0],axe[1]).normalized()
		var pont:Array=[]
		var nom:="passerelle_"+str(i+1)
		for j in range(0,149,4):
			pont.append([j*u.x,j*u.y,40.])
		if not await _chemin(nom,pont): return false
		if i==0:
			var tour:Array=[]
			for j in range(187):
				var point:=u.rotated(TAU*j/186.)*148.
				tour.append([point.x,point.y,40.])
			if not await _chemin("tour_crete",tour): return false
		if not await _chemin(nom+"_retour",pont): return false
	return true

func _sols() -> void:
	var centre:Vector3=passages.salle.position
	for cle:String in passages.plan.pistes:
		var voie:Array=passages.plan.pistes[cle]
		var ecart:=0.
		var libres:=true
		var essais:=0
		for i in voie.size():
			var a:Array=voie[maxi(0,i-1)]
			var b:Array=voie[mini(voie.size()-1,i+1)]
			var n:=Vector3(b[1]-a[1],0.,a[0]-b[0]).normalized()
			var t:Array=voie[i]
			for cote in [-1,0,1]:
				var p:Vector3=centre+Vector3(t[0],t[2],t[1])+n*(cote*(passages.plan.largeurs[cle]*.5-.46))
				var sol:Vector3=passages.appui(p+Vector3.UP*1.12)
				if not sol.is_finite() or not joueur.accessible(sol):
					if libres: print("Premier défaut du profil ",cle," point ",i," côté ",cote," cible ",p-centre," appui ",sol-centre)
					libres=false
				ecart=maxf(ecart,absf(sol.y-p.y-.061))
				essais+=1
		controle.mesures["sol_"+cle]={"appuis":essais,"ecart_m":ecart,"libres":libres}
		print("Sol ",cle," ",controle.mesures["sol_"+cle])
		_ok(libres and ecart<.11,"profil_"+cle)

func _contacts() -> void:
	var centre:Vector3=passages.salle.position
	for cle:String in ["poteau","abreuvoir","sechoir"]:
		var p:Array=passages.plan.abords[cle]
		var sol:Vector3=passages.appui(centre+Vector3(p[0],10.,p[1]))
		_ok(sol.is_finite() and sol.y>4.44,"contact_"+cle)
	for i in passages.plan.abords.barrieres.size():
		var t:Array=passages.plan.abords.barrieres[i]
		var u:=Vector3(cos(t[2]),0.,sin(t[2]))
		var sol:Vector3=passages.appui(centre+Vector3(t[0],12.,t[1])-u*1.1)
		var p:=Vector3(t[0],sol.y-centre.y+.5,t[1])
		var choc:Vector3=passages.deplacement(centre+p-u*3.,u*4.)
		var bon:bool=passages.vallee.au_bord(p) and choc.distance_to(centre+p-u*.365)<.056
		if not bon: print("Échalier ",i," axe ",p," choc ",choc-centre," attendu ",p-u*.365)
		_ok(bon,"barriere_"+str(i))

func _survol(id:int) -> void:
	var origine:Vector3=joueur.position
	controle._touche(KEY_TAB)
	await _attendre(5)
	var mini:Control=jeu.interface.mini
	for niveau in 3:
		_ok(mini.site=="Urbus" and not mini.galerie.en_haut and mini.niveau==niveau and mini.galerie.paysage.size()==9,"mini_"+str(niveau))
		controle._touche(KEY_V)
		await _attendre(4)
	controle._touche(KEY_F)
	await _attendre(4)
	_ok(joueur.libre,"camera")
	var depart:Vector3=joueur.mobile.global_position
	var barriere:Array=passages.plan.contour[0]
	joueur.mobile.global_position=passages.salle.position+Vector3(barriere[0],14.,barriere[1])
	_ok(not passages._indication(-1).is_empty(),"limite_vol")
	joueur.mobile.global_position=depart
	_ok(passages._indication(-1).is_empty(),"retour_vol")
	jeu.commande_test=Vector3.UP
	await _attendre(31)
	jeu.commande_test=Vector3.FORWARD
	await _attendre(14)
	jeu.commande_test=Vector3.ZERO
	var vol:Vector3=joueur.mobile.global_position
	_ok(vol.y-origine.y>3. and joueur.position.distance_to(origine)<.021,"vol")
	await _attendre(3)
	_ok(mini.ici.distance_to(Vector2(vol.x,vol.z))<.035,"mini_vol")
	controle._touche(KEY_G)
	await _attendre(15)
	_ok(mini.ici.distance_to(Vector2(joueur.position.x,joueur.position.z))<.036,"mini_sol")
	controle._touche(KEY_TAB)
	_ok(not joueur.libre and joueur.is_on_floor() and joueur.position.distance_to(origine)>.55 and joueur.position.distance_to(origine)<4.,"pose_"+str(id))

func _champ(pres:bool) -> void:
	var actifs:=0
	var ok:=true
	for t:Array in passages.vallee.couvert:
		if not t[6]: continue
		var proche:MultiMeshInstance3D=t[2]
		if proche.visible: actifs+=1
		if proche.visible!=(proche.multimesh!=null) or (proche.visible and t[7][2]): ok=false
	_ok(ok and pres==(actifs>0),"parcelles")

func _chemin(nom:String,ligne:Array) -> bool:
	ident=nom
	var origine:float=joueur.distance
	var chocs:int=joueur.nbr_collisions
	max_pas=0.
	perdus=0
	rattrapages=0
	var ecart:=0.
	var retour:=nom.ends_with("_retour")
	for i in ligne.size():
		var t:Array=ligne[-1-i if retour else i]
		var q:Vector3=passages.salle.position+Vector3(t[0],t[2],t[1])
		if not await _suivre(q):
			_ok(false,"arret_"+str(i))
			return false
		ecart=maxf(ecart,absf(joueur.position.y-q.y))
	var mesure:={"distance":joueur.distance-origine,"ecart":ecart,"chocs":joueur.nbr_collisions-chocs,
		"pas_vertical":max_pas,"sans_appui":perdus,"reprises":rattrapages}
	controle.mesures[nom]=mesure
	print(nom," ",mesure)
	_ok(mesure.chocs==0 and ecart<.109 and max_pas<.11 and perdus<4 and rattrapages==0,"marche")
	return true

func _cadence_abords() -> void:
	# Face au talus, décalage latéral le long du garde-corps. La marche
	# sur les autres stations reste dans le sens de la piste.
	ident="cadence_balcon"
	var palier:Vector3=passages.appui(passages.salle.position+Vector3(935.16,25.,-403.42))
	joueur.placer(palier,-PI*.5,-.129,true)
	await _chronometrer(Vector3.RIGHT)
	var prises:=[["sortie",0.,237.,0.,280.],["carrefour",0.,319.,-1.,330.],
			["pature",-9.,353.,-18.,376.],["coude",-230.,3.7,-260.,18.],
			["herbes",-338.,66.,-366.,77.]]
	if "--savane" in controle.args:
		prises.append_array([["jointure",-422.,89.7,-449.,94.],["epis",-582.,122.,-604.,134.],
			["savane",-1069.,379.5,-1104.,396.],["goulet",-1538.,703.,-1598.,747.],
			["vallon",-1640.,750.,-1678.,750.]])
	if "--pont" in controle.args:
		prises.append_array([["pres",-380.2,759.9,-419.,810.],["pont",-805.,1105.,-843.,1147.],
			["sous_pont",-852.6274,1107.3726,-830.,1130.],["bosquet",-1086.,1364.,-1110.,1380.]])
	if "--taran" in controle.args:
		prises=[["grands_futs",366.451,6993.79,407.,7082.],["lisiere",460.,7170.,485.563,7200.604],
			["bois",1148.043,7667.665,1160.,7785.],["porte_bois",1160.,7783.,1160.,7810.],
			["place_taran",1179.,7880.,1194.,7880.],["source_taran",1151.,7855.,1138.,7855.],
			["marche_taran",1167.,7920.86,1167.,7909.],["est_taran",1239.,7880.,1255.,7880.]]
	for pose:Array in prises:
		ident="cadence_"+pose[0]
		var q:Vector3=passages.appui(passages.salle.position+Vector3(pose[1],6. if pose[0] in ["porte_bois","est_taran","marche_taran"] else 11.,pose[2]))
		joueur.placer(q,atan2(pose[1]-pose[3],pose[2]-pose[4]),-.064,true)
		await _chronometrer(Vector3.FORWARD)

func _regard_local(nom:String,q:Vector3,tangage:float) -> void:
	var v:Vector3=q+passages.salle.position-joueur.position
	_regard(v,tangage)
	await _attendre(9)
	await controle._photo("abords_"+nom)

func _plan_local(nom:String,index:int,vues:bool) -> void:
	var ui:Control=jeu.interface
	if vues: ui.show()
	controle._touche(KEY_M)
	_ok(ui.souterrain=="Urbus" and ui.lieux_002.size()==passages.plan.stations.size(),"passages_002")
	if ui.souterrain!="Urbus" or ui.lieux_002.size()!=passages.plan.stations.size():
		controle._touche(KEY_M)
		return
	ui.lieux_002[index].pressed.emit()
	await _attendre(8)
	_ok(ui.carte.interieur==nom and ui.carte.accent==index and ui.lieux_002[index].visible and ui.carte.selection.size()==6,"plan_"+nom)
	if vues: await controle._photo("abords_plan_"+nom)
	controle._touche(KEY_M)
	Engine.max_fps=0
	if vues: ui.hide()
	await _attendre(8)

func _maison(vues:bool) -> void:
	var base:Vector3=passages.salle.position
	var g=passages.galerie
	var d:Dictionary=passages.plan.galerie
	ident="maison_nord"
	if vues: jeu.interface.hide()
	var seuil:Vector3=passages.appui(base+Vector3(-44.,5.,-92.))
	_ok(seuil.is_finite(),"seuil")
	if not seuil.is_finite(): return
	var cour:Array=[[0.,-13.,3.]]
	for a:Array in passages.plan.annexes[5]: cour.append([a[0],a[1],3.])
	joueur.placer(base+Vector3(0.,3.051,-13.),0.,-.05,true)
	await _attendre(14)
	if not await _chemin("rue_du_nord",cour.slice(0,-1)): return
	if vues: await _regard_local("approche_maison",Vector3(-46.,3.,-92.),.116)
	if not await _chemin("seuil_nord",[cour[-1]]): return
	await _attendre(18)
	if vues: await _regard_local("porte_nord",Vector3(-46.,3.,-92.),-.084)
	_ok(passages.trouver()==g.MAISON,"porte")
	controle._touche(KEY_E)
	await _attendre(48)
	_ok(g.active() and joueur.is_on_floor() and not passages.salle.visible,"maison")
	if not g.active(): return
	if vues:
		await _regard_local("piece_nord",Vector3(-50.,3.,-94.2),-.187)
		await _regard_local("volet_nord",Vector3(-55.,3.,-92.3),-.017)
	if not await _suivre(base+Vector3(-52.5,3.,-92.5)):
		_ok(false,"dressoir")
		return
	if vues: await _regard_local("dressoir",Vector3(-54.,3.,-94.2),-.26)
	controle._touche(KEY_L)
	await _attendre(4)
	_ok(passages.lanterne.visible and passages.lanterne.is_visible_in_tree(),"lumiere_interieure")
	controle._touche(KEY_L)
	await _attendre(4)
	if not await _suivre(base+Vector3(-50.,3.,-92.)):
		_ok(false,"maison_axe")
		return
	if not await _suivre(base+Vector3(-50.,3.,-93.54)):
		_ok(false,"vers_cache")
		return
	if vues: await _regard_local("cache",Vector3(-50.,3.,-95.),-.402)
	_ok(passages.trouver()==g.CACHE and not g.ouverte and g.fermeture.collision_layer!=0,"cache")
	controle._touche(KEY_E)
	await _attendre(82)
	_ok(g.ouverture==1. and g.fermeture.collision_layer==0,"ouverture")
	if vues: await _regard_local("cache_ouverte",Vector3(-50.,3.,-95.),-.42)
	var bas:Array=[[-50.,-93.54,3.],[-50.,-94.81,3.]]
	for k in range(2,d.axe.size()-1):
		var a:Array=d.axe[k]
		bas.append([a[0],a[2],a[1]])
	if vues:
		if not await _chemin("passage_bas",bas.slice(0,3)): return
		await _regard_local("degres_nord",Vector3(-50.,0.,-101.),-.577)
		_ok(joueur.capsules.height<.94 and joueur.camera.v_offset<-.7,"hauteur")
		if not await _chemin("descente",bas.slice(3,4)): return
		await _regard_local("galerie_nord",Vector3(-60.,-1.,-101.),-.067)
		if not await _chemin("recoins",bas.slice(4,8)): return
		await _regard_local("coude_nord",Vector3(-46.,-1.,-125.),-.023)
		if not await _chemin("au_puits",bas.slice(8)): return
	else:
		if not await _chemin("vers_echelle",bas): return
	ident="puits"
	_ok(passages.trouver()==g.ECHELLE and joueur.is_on_floor() and absf(joueur.capsules.height-joueur.HAUTEUR)<.001,"bas")
	await _plan_local("galerie",22,vues)
	if vues: await _regard_local("puits",Vector3(-50.,1.,-140.),1.202)
	controle._touche(KEY_E)
	await _attendre(325)
	_ok(g.sens==1 and g.progres>11. and g.progres<24.,"ascension")
	if vues: await controle._photo("abords_echelle")
	controle._touche(KEY_E)
	await _attendre(43)
	_ok(g.sens==-1,"inversion")
	controle._touche(KEY_E)
	await _attendre(861)
	_ok(not g.active() and passages.salle.visible and joueur.is_on_floor() and joueur.position.distance_to(base+g.HAUT)<.155,"crete")
	if g.active(): return
	if vues:
		await _regard_local("haut_du_puits",Vector3.ZERO,-.279)
		controle._touche(KEY_F6)
		await _attendre(10)
		await controle._photo("abords_haut_du_puits_soir")
		controle._touche(KEY_F6)
	var haut:Array=[[-50.,-139.,40.],[0.,0.,40.]]
	if not await _chemin("pont_nord",haut): return
	if not await _chemin("pont_nord_retour",haut): return
	_ok(passages.trouver()==g.TRAPPE,"trappe")
	controle._touche(KEY_E)
	await _attendre(1190)
	_ok(g.active() and g.sens==0 and joueur.is_on_floor() and joueur.position.distance_to(base+g.PALIER)<.138,"descente")
	if not g.active(): return
	if not vues:
		await _verifier_halte()
		g=passages.galerie
		if not g.active():
			_ok(false,"halte_galerie")
			return
	if not await _chemin("vers_echelle_retour",bas): return
	if not await _suivre(base+Vector3(-50.,3.,-92.)):
		_ok(false,"sortie_maison")
		return
	if not await _suivre(base+Vector3(-47.5,3.,-92.)):
		_ok(false,"entree_rue")
		return
	_ok(passages.trouver()==g.RUE,"rue")
	controle._touche(KEY_E)
	await _attendre(50)
	_ok(not g.active() and passages.salle.visible and joueur.is_on_floor() and joueur.position.distance_to(base+g.PORTE)<.156 and joueur.camera.v_offset==0.,"retour")
	if not await _chemin("rue_du_nord_retour",cour): return
	# La rue rejoint la place sous l’arche. Reprendre le décalage
	# des deux piédroits sur le tracé oriental de la V1.
	var parvis:Array=[[0.,-13.,3.]]
	for a:Array in passages.plan.annexes[2]: parvis.append([a[0],a[1],3.])
	if not await _chemin("maison_vers_nef",parvis): return
	await _nef(vues,true)
	if not await _chemin("maison_vers_nef_retour",parvis): return
	if vues: jeu.interface.show()

func _nef(vues:bool,a_pied:=false) -> void:
	ident="nef"
	var base:Vector3=passages.salle.position
	var axe:Array=[[30.,0.,3.],[37.,0.,3.],[37.,5.,3.],[49.,5.,7.],
			[49.,-4.,7.],[38.,-4.,11.],[38.,0.,11.],[34.,0.,11.]]
	if not a_pied:
		joueur.placer(base+Vector3(30.,3.053,0.),-PI*.5,0.,true)
	await _attendre(16)
	if vues: await _regard_local("nef_entree",Vector3(46.,0.,0.),.266)
	if not await _chemin("nef_aller",axe.slice(0,3)): return
	if vues: await _regard_local("nef_escalier",Vector3(49.,7.,5.),.247)
	if not await _chemin("nef_haute",axe.slice(3)): return
	var yeux:Vector3=joueur.position+Vector3.UP*joueur.YEUX
	var libres:=0
	for cible in [Vector3(0.,6.,0.),Vector3(0.,4.,0.),Vector3(0.,7.,-1.6),Vector3(0.,7.,1.6)]:
		var rayon:=PhysicsRayQueryParameters3D.create(yeux,yeux.lerp(base+cible,.879),passages.COUCHE)
		var choc:Dictionary=passages.sonder(rayon)
		if not choc.is_empty() and absf(choc.position.x-base.x-33.616)<.016 and absf(choc.position.z-base.z)<1.32 and choc.position.y>11.76 and choc.position.y<13.55:
			# Le verre de sécurité a un contact à x = 33,616. Vérifier
			# le cône jusqu'au vitrage puis au-delà, sur la même droite.
			rayon.from=yeux.lerp(base+cible,(yeux.x-base.x-33.48)/(yeux.x-base.x))
			choc=passages.sonder(rayon)
		if choc.is_empty(): libres+=1
		else: print("Vue interceptée ",cible," à ",choc.position-base)
	_ok(libres==4,"regard_fenetre")
	await _plan_local("nef",24,vues)
	if vues:
		await _regard_local("nef_fenetre",Vector3.ZERO,-.194)
		for cote in [-1,1]:
			if not await _suivre(base+Vector3(34.,11.,cote*.92)):
				_ok(false,"fenetre_"+str(cote))
				return
			await _regard_local("nef_cote_"+str(cote),Vector3.ZERO,-.194)
		if not await _suivre(base+Vector3(34.,11.,0.)):
			_ok(false,"fenetre_centre")
			return
		_regard(Vector3.LEFT,-.194)
		controle._touche(KEY_F6)
		await _attendre(12)
		await controle._photo("abords_nef_fenetre_soir")
		controle._touche(KEY_F6)
	await _chemin("nef_retour",axe)
