extends CharacterBody3D

signal pas(p: Vector3, sol: String, course: bool)
signal fait(nom: String, infos: Dictionary)
signal conseil(message: String)

const Portees = preload("res://rendu/portees.gd")
const INTERIEUR=preload("res://plateau/passages.gd").COUCHE
const YEUX = 1.67
const HAUTEUR = 1.79
const RAYON = .31
# Vitesses de déplacement sur écran, en mètres par seconde. Le casque
# et le vol disposent chacun de leur propre réglage.
const VITESSE = 6.25
const COURSE = 10.0
const GRAVITE = 18.0
# Identifiants stables de la carte. Horunka reste le témoin de mesure.
const DEPART := 19
const CITE := "Cité du Départ"
const POINTS = [
	["Place",1.17,14.4,-3.48,-7.3],
	["Bassin",-11.53,10.99,-5.7,3.8],
	["Restaurant",2.3,-1.7,-1.,-13.],
	["Auberge",-35.42,-14.5,-41.,-25.],
	["Porte du bois",-15.59,-40.38,-19.,-55.],
	["Verger",28.,-70.,41.9,-91.],
	["Champs",0.,66.4,8.,80.],
	["Enclos",76.,2.15,59.,-9.],
	["Lisière",217.,-48.,191.,-36.],
	# Ouest. Les poses restent dans le repère du village. Le titre repère
	# une destination, les deux nombres suivants visent son premier regard.
	["Bois du sud",-71.826,519.017,-57.983,539.811],
	["Pont des châtaigniers",72.1,759.3,96.,817.],
	["Prairie de l’ouest",435,1582,692,2045],
	["Tables suspendues",-676.6,1858.2,-848.,1694.61],
	["Chemin du lac",-604.2,2557.6,-583.3,2579.],
	["Cabane de pêche",-531,2681.5,-514,2683],
	["Portail de Rēzeru",-1178.27,2461.13,-1191.9,2477.57],
	["Arche de Rēzeru",-1273.9,2551.,-1280.8,2537.],
	["Grotte occidentale",-443.7,-1325.2,-441.,-1360.],
	# Cité du Départ.
	["Porte nord-ouest",640.6,2009.6,728,2059],
	["Place de l’horloge",2846,3148,2834,3062],
	["Palais de Fer Noir",2834,2851,2834,2741],
	["Jardin aux trois îlots",3049.,3777.,2969.,3830.],
	["Pointe sud",2834,4744.8,2834,4753],
	["Pont des jardins",4175.781,3717.982,4153.346,3679.231],
	["Grande porte nord",2834.,1154.9,2834.,1100.],
	["Porte nord-est",4615.4,1801.9,4644,1778],
	["Ruelle des armes",2621,3419.1,2633,3406],
	# De la plaine à la corniche de Dalhari.
	["Chemin des racines",-188.4,-530.7,-187.9,-560.6],
	["Plaine de Rata",2590.,602.,2573.,577.3],
	["Passage des joncs",2555.4,-295.8,2545.8,-324.2],
	["Marais de Rata",2423.04,-530,2402,-554],
	["Défilé de Rata",2363.,-1175.7,2372.9,-1203.9],
	["Corniche de Dalhari",1755.495,-1970.193,1763.68,-1960.1],
	["Belvédère de la grotte",-282,-1722.16,-279,-1704],
	["Col des deux vallées",3003.,-2620.,2998.,-2596.],
	# Vallée de Tolbana et chemin du labyrinthe.
	["Entrée du val",3007.8,-3075.,3023.3,-3100.6],
	["Tolbana",3046,-3291,3025,-3303],
	["Pont suspendu",3051.,-3301.,3096.,-3301.],
	["Ferme orientale",3214.8,-3312.9,3254.,-3335.],
	["Route des moulins",3065,-3397,3096,-3356],
	["Bois de la tour",2824.2,-3805.2,2832.6,-3833.9],
	["Clairière dorée",2817.,-4268.,2859.,-4276.],
	["Tour du labyrinthe",2785.1,-4308.1,2756,-4350],
	# Le versant oriental.
	["Pâturages de l’est",4423.3,754.2,4395.8,742.3],
	["Passerelle de rive",4501.4,542.8,4528.8,530.6],
	["Port des lacs",4660.,382.,4611.,382.,9.81],
	["Medai",3659.,-668.,3683.,-671.],
	["Route des hauteurs",3987.7,-1095.6,4013.5,-1110.8],
	["Versant des lacs",4694.1,-1300.8,4718.9,-1317.7],
	["Ruines du levant",5106.,-1787.7,5126.,-1810.],
	["Portique supérieur",4974.44,-2030.1,4964,-2009],
	# Sol puis jardins. La sixième cote indique un départ sur la terrasse.
	["Bassin irisé",-835.,1738.,-848.,1694.6],
	["Jardin des Sources",-844.1,1648.,-848.,1623.,61.72],
	["Sphère de cuivre",-366,1493,-366,1476,55.36],
	["Verger suspendu",-1107.5,1885.6,-1080,1872,64.15],
	["Chute des lacs",5558,879.4,5564,851],
	["Chute du ravin",6697.209,-1305.341,6716.209,-1336.341],
	["Belvédère des lacs",5367,894,5369,881],
	["Trois Arches",4445,559,4490,538],
	# Quartiers de la Cité, du portique à la serre.
	["Arcades",2703,2905,2686,2903],
	["Grande margelle",3186.22,2809.6,3178.58,2802.63],
	["Tonneaux du marché",2859,3459,2865,3465],
	["Oratoire",2437,3014,2434,2961],
	["Voûte aux fruits",3371.4,3626,3383,3638],
	["Église du district 7",3832,3880,3832,3802],
	["Magasin d’occasion",3904,3382,3924,3393],
	["Pavillon du jardin",2689.52,3877.05,2691.13,3843],
	["Serre du sud",3175,4153,3194,4132],
	# Haltes et détours.
	["Bassin de l’anse",3717.83,2046.53,3644,2072],
	["Cadran des herbes",1064,1229,1071,1225],
	["Arches de la corniche",1245,-2055,1234,-2071],
	["Parvis du rebord",-1310.7,2557.2,-1291,2539],
	["Amphithéâtre",2986,-3339,2986,-3359],
	["Étang des hauteurs",5684,-1269,5620,-1370],
	["Placette au banc",2585.9,4515.14,2583.5,4509.9],
	["Jetée de pêche",-514,2698,-513,2718],
	["Terrain vague",3955.36,3422.26,3947,3408],
	["Pré du couchant",-702.,2235.,-761.,2810.],
	["Arches des hêtres",321.7081,-883.9885,311.697,-912.329,69.6782],
	["Flèche des érables",772.9949,825.7416,787.957,813.358,67.8552],
	["Campanile des vents",-1000.9757,418.0869,-986.861,403.901,71.9723],
	["Tour des brumes",-1050.5026,-904.9005,-1062.855,-908.601,71.4895],
	["Boutique d’objets",24.12475,-.92543,22.,-10.],
	["Maison de l’est",39.1484,-21.86578,41.,-31.],
	["Boutique d’armes",-13.93838,3.58929,-24.,4.],
	["Petite étable",54.71294,0.56569,55.,-9.],
	["Logement du sud-est",31.63666,19.32559,33.,29.],
	["Maison de l’ouest",-46.08846,17.33934,-44.,8.],
	["Maison du sud",-21.52503,23.53342,-23.,34.],
	["Maison du verger",16.57386,-23.44722,16.,-33.],
]
# Inclinaisons du premier regard sur écran, en radians. En casque, le
# port de tête appartient au visiteur.
const INCLINAISONS := {
	0:.044,9:.082,11:.036,12:.213,14:.025,15:.14,16:-.026,17:.113,18:.212,19:.324,20:.288,
	22:-.111,23:-.022,25:.184,26:.123,30:.008,31:.096,32:-.043,33:.028,34:.022,36:.183,39:.225,
	42:.253,45:.022,47:.028,49:.123,50:.094,51:.338,52:.064,53:.332,54:.1,55:.11,
	56:.114,57:.153,58:.018,59:.173,60:-.114,61:-.028,62:.19,63:.308,64:.25,
	65:.121,66:.135,67:.106,68:.04,69:.032,70:.395,71:.028,72:.088,73:.017,
	74:-.084,75:-.091,76:.036,77:-.049,
	78:.157,79:.157,80:.157,81:.157,
}
# L'index de voyage ne change pas quand on ouvre un bâtiment existant.
# Le second champ situe la visite. La provenance du motif vient de l'atlas.
const MAISONS := 11
const PORTES = {
	2:["restaurant","Tables du pommier et salon à l’étage"],
	3:["auberge-h","Sous le porche · Salle et chambres"],
	82:["objets-h","Guides à gauche en entrant"],
	83:["maison-est","Métier à tisser près des fleurs"],
	84:["armes-h","Boucliers et râteliers de la forge"],
	85:["etable","Foin sec et harnais au fond de l’étable"],
	86:["logement","Herbier et chambre au sud-est"],
	87:["maison-ouest","Atelier de poterie et tour à pied"],
	88:["maison-sud","Fournil et chambre du meunier"],
	89:["maison-verger","Pressoir à vis et pommes du verger"],
}
const REGIONS = [
	["Ensemble",[DEPART,0,16,28,31,36,42,45,46]],
	["Horunka",[0,1,2,3,4,5,6,7,8,82,83]],
	["Ouest",[9,10,11,12,77,13,14,15,16]],
	["Cité",[18,19,20,21,22,23,24,25,26]],
	["Dalhari",[27,17,33,28,29,30,31,32,34]],
	["Nord",[35,36,37,38,39,40,41,42]],
	["Est",[43,44,45,46,47,48,49,50]],
	["Cascades",[51,52,53,54,55,56,57,58]],
	["Quartiers",[59,60,61,62,63,64,65,66,67]],
	["Balcons",[78,79,80,81,52,53,54]],
	["Haltes",[68,69,70,71,72,73,74,75,76]],
	["Maisons",[2,3,82,83,84,85,86,87,88,89]],
]

var camera := Camera3D.new()
var mobile := Camera3D.new()
var paysage: Node3D
var passages:Node3D
var capsules := CapsuleShape3D.new()
var perrons := PhysicsShapeQueryParameters3D.new()
var libre := false
var mode_vr := false
var options := {}
var pos_sure := Vector3.ZERO
var volume := CollisionShape3D.new()
var cycle_pas := 0.0
var distance := 0.0
var nbr_collisions := 0
var arrivee := false
var clic_saut := false
var delai_choc := 0
var cap := 0.0
var tangage := 0.0
var vitesse_libre := 8.0
var attente_pose := false
var hauteur_vue := YEUX
var vue_precedente := Vector3.INF
var manette := -1

func installer(lieu: Node3D, pref: Dictionary, xr: bool, premier:=DEPART) -> void:
	paysage = lieu
	mode_vr = xr
	collision_layer = 8
	collision_mask = 1|2|4
	motion_mode = MOTION_MODE_GROUNDED
	floor_max_angle = deg_to_rad(48.)
	floor_snap_length = .244
	safe_margin = .003
	floor_stop_on_slope = true
	floor_block_on_wall = true
	capsules.height = HAUTEUR
	capsules.radius = RAYON
	volume.shape = capsules
	var voisinage:=BoxShape3D.new()
	voisinage.size=Vector3(3.,4.,3.)
	perrons.shape=voisinage
	perrons.collision_mask=4
	volume.position.y = HAUTEUR*.5
	add_child(volume)
	camera.name = "Marche"
	camera.position.y = YEUX
	mobile.name = "Libre"
	add_child(camera)
	add_child(mobile)
	for c: Camera3D in [camera,mobile]:
		c.near = .054
		c.far = Portees.SANS_LIMITE
	appliquer(pref)
	if not xr:
		camera.current = true
	repartir(premier)
	if not Input.get_connected_joypads().is_empty():
		manette = Input.get_connected_joypads()[0]
	Input.joy_connection_changed.connect(_manette)

func _manette(id: int, connecte: bool) -> void:
	if connecte:
		manette = id
	elif id == manette:
		manette = -1
	fait.emit("manette",{"connectee":connecte})

func appliquer(pref: Dictionary) -> void:
	options = pref
	vitesse_libre = pref.vol
	camera.fov = pref.fov
	mobile.fov = pref.fov

static func titre(index: int) -> String:
	if index==DEPART: return CITE
	return "Horunka" if index==0 else POINTS[index][0]

func repartir(index: int) -> void:
	var q: Array = POINTS[index]
	var p := Vector3(q[1],q[5] if q.size()>5 else 0.,q[2])
	var regard:=float(INCLINAISONS.get(index,.009))
	placer(p,atan2(p.x-float(q[3]),p.z-float(q[4])),regard)
	fait.emit("repere", {"lieu":q[0],"p":coordonnees(position)})

func _assise(p: Vector3) -> float:
	# Lorsque la marche recouvre la grille, la carte et la dépose en vol
	# visent la même assise. Un obstacle plus haut garde sa collision.
	var espace:=get_world_3d().direct_space_state
	if espace:
		var sonde:=PhysicsRayQueryParameters3D.create(p+Vector3.UP*.219,p,4)
		var contact:=espace.intersect_ray(sonde)
		if not contact.is_empty() and contact.normal.y>.84:
			return maxf(p.y,contact.position.y)
	return p.y

func placer(p: Vector3, direction: float, inclinaison: float, interieur:=false) -> void:
	if not interieur:
		if passages: passages.liberer()
		p.y = paysage.altitude(p)
		paysage.preparer_visite(p)
		p.y = _assise(p)+.041
	position = p
	pos_sure = p
	_recaler_vue()
	velocity = Vector3.ZERO
	tangage = inclinaison
	cap = direction
	camera.rotation = Vector3(tangage,cap,0)
	cycle_pas = 0.0
	arrivee = false
	if libre:
		basculer()

func basculer() -> void:
	if mode_vr:
		return
	libre = not libre
	attente_pose = false
	paysage.couvert.garder(position if libre else Vector3.INF)
	velocity = Vector3.ZERO
	clic_saut = false
	if libre:
		mobile.transform = camera.transform
		mobile.current = true
		conseil.emit("Caméra libre    ·    Espace / Ctrl   hauteur    ·    Molette   vitesse    ·    G   se poser")
	else:
		_recaler_vue()
		camera.current = true
		cap = camera.rotation.y
		tangage = camera.rotation.x
		conseil.emit("Marche    ·    Maj   courir    ·    Espace   sauter")
	fait.emit("camera",{"mode":"libre" if libre else "marche"})

func commande(e: InputEvent) -> void:
	if e is InputEventMouseMotion:
		var s: float = options.sensibilite*.00213
		var m: Vector2 = e.screen_relative
		if m == Vector2.ZERO:
			m = e.relative
		_regard(m*s)
	if e is InputEventMouseButton and e.pressed and libre:
		if e.button_index in [MOUSE_BUTTON_WHEEL_UP,MOUSE_BUTTON_WHEEL_DOWN]:
			var k := 1.25 if e.button_index==MOUSE_BUTTON_WHEEL_UP else .8
			vitesse_libre = clampf(vitesse_libre*k,.5,160.0)
			options.vol = vitesse_libre
			conseil.emit("Caméra libre    ·    %.1f m/s"%vitesse_libre)
	if e is InputEventKey and e.pressed and not e.echo:
		if e.physical_keycode==KEY_SPACE:
			clic_saut = true
		if e.physical_keycode==KEY_G and libre:
			attente_pose = true
	if e is InputEventJoypadButton and e.pressed and e.button_index==JOY_BUTTON_A:
		clic_saut = true

func _regard(m: Vector2) -> void:
	cap = wrapf(cap-m.x,-PI,PI)
	tangage = clampf(tangage+(m.y if options.inverse else -m.y),-1.553,1.553)
	var c := mobile if libre else camera
	c.rotation = Vector3(tangage,cap,0)

func _stick(x: JoyAxis, y: JoyAxis) -> Vector2:
	if manette < 0:
		return Vector2.ZERO
	var v := Vector2(Input.get_joy_axis(manette,x),Input.get_joy_axis(manette,y))
	return v.normalized()*clampf((v.length()-.185)/.815,0.,1.)

func _bouton(n: JoyButton) -> bool:
	return manette >= 0 and Input.is_joy_button_pressed(manette,n)

func _touche(c: Key) -> bool:
	return Input.is_physical_key_pressed(c)

func ecran(dt: float, entree_forcee: Variant=null) -> void:
	var avance := Vector2(
		int(_touche(KEY_D) or _touche(KEY_RIGHT))-int(_touche(KEY_A) or _touche(KEY_LEFT)),
		int(_touche(KEY_S) or _touche(KEY_DOWN))-int(_touche(KEY_W) or _touche(KEY_UP)))
	avance += _stick(JOY_AXIS_LEFT_X,JOY_AXIS_LEFT_Y)
	var course := _touche(KEY_SHIFT) or _bouton(JOY_BUTTON_LEFT_STICK)
	var axe_y := float(int(_touche(KEY_SPACE) or _touche(KEY_E) or _bouton(JOY_BUTTON_RIGHT_SHOULDER))
		-int(_touche(KEY_CTRL) or _touche(KEY_Q) or _bouton(JOY_BUTTON_LEFT_SHOULDER)))
	if entree_forcee != null:
		avance = entree_forcee if typeof(entree_forcee)==TYPE_VECTOR2 else Vector2(entree_forcee.x,entree_forcee.z)
		axe_y = entree_forcee.y
		course = typeof(entree_forcee)==TYPE_VECTOR4 and entree_forcee.w>0.
	else:
		_regard(_stick(JOY_AXIS_RIGHT_X,JOY_AXIS_RIGHT_Y)*dt*options.sensibilite*2.35)
	avance = avance.limit_length(1.0)
	var dir := Vector3(avance.x,0,avance.y)
	if libre:
		var vitesse := vitesse_libre*(3.25 if course else 1.0)
		var dd := mobile.global_basis*dir + Vector3.UP*axe_y
		var essai:=dd.limit_length(1.0)*vitesse*dt
		if collision_mask==INTERIEUR:
			mobile.global_position=passages.deplacement(mobile.global_position,essai)
		else:
			mobile.global_position+=essai
		var plan:=Portees.plan_lointain(mobile.global_position,paysage.plateau.CENTRE,paysage.plateau.RAYON)
		if absf(mobile.far-plan)>.01: mobile.far=plan
		if attente_pose:
			attente_pose = false
			_poser()
		clic_saut = false
	else:
		avancer(Basis(Vector3.UP,cap)*dir,COURSE if course else VITESSE,dt,clic_saut)
		clic_saut = false

func _poser() -> void:
	var p := mobile.global_position
	if collision_mask==INTERIEUR:
		var cible:Vector3=passages.appui(p)
		if cible.is_finite() and accessible(cible):
			camera.rotation=Vector3(tangage,cap,0.)
			basculer()
			position=cible
			pos_sure=cible
			_recaler_vue()
			fait.emit("pose",{"p":coordonnees(position)})
		else:
			conseil.emit("Sol indisponible    ·    Vise un emplacement dégagé dans la galerie")
		return
	if paysage.praticable(p):
		paysage.preparer_visite(p)
		p.y = paysage.logis.appui(p,paysage.altitude(p,true))
		# G descend vers un appui. Sous la dalle, le sol en plan peut être
		# des centaines de mètres au-dessus de la caméra libre.
		p.y = _assise(p)
		var dessous := p.y > mobile.global_position.y+.005
		p.y += .037
		if not dessous and accessible(p):
			camera.rotation = Vector3(tangage,cap,0)
			basculer()
			position = p
			pos_sure = p
			_recaler_vue()
			fait.emit("pose",{"p":coordonnees(p)})
			return
	paysage.preparer_visite(position)
	conseil.emit("Sol indisponible    ·    Vise un espace dégagé sur le plateau")

func accessible(p: Vector3, inclure_marches := true) -> bool:
	if collision_mask!=INTERIEUR and (not paysage.praticable(p) or paysage.plateau.hauts.bord_franchi(p)):
		return false
	var param := PhysicsShapeQueryParameters3D.new()
	var sonde:=capsules
	if passages and passages.ruines:
		var gabarit:Vector3=passages.ruines.passage_bas(p)
		if gabarit!=Vector3.ZERO or absf(capsules.radius-RAYON)>.0001:
			sonde=CapsuleShape3D.new()
			sonde.radius=gabarit.x if gabarit!=Vector3.ZERO else RAYON
			sonde.height=gabarit.y if gabarit!=Vector3.ZERO else HAUTEUR
	param.shape = sonde
	param.transform = Transform3D(Basis.IDENTITY,p+Vector3.UP*(sonde.height*.5+.019))
	param.collision_mask = INTERIEUR if collision_mask==INTERIEUR else (6 if inclure_marches else 2)
	return get_world_3d().direct_space_state.intersect_shape(param,1).is_empty()

func _franchir(plan: Vector3) -> void:
	# La capsule arrondie touche les nez de marche avant que son axe ne les surplombe.
	if plan.length_squared()<.000001 or velocity.y>0.0:
		return
	# Seuls les perrons peuvent déclencher la montée. La boîte englobe le
	# pas testé, ses 9,5 cm d'avance et la capsule debout ou accroupie.
	# Aux grandes vitesses conserver la sonde complète sans filtre.
	if collision_mask!=INTERIEUR and plan.length_squared()<=.25:
		perrons.transform=Transform3D(Basis.IDENTITY,global_position+Vector3.UP*1.1)
		if get_world_3d().direct_space_state.intersect_shape(perrons,1).is_empty(): return
	var hauteur_max := .219
	var contact := KinematicCollision3D.new()
	var pas_test := plan.normalized()*(plan.length()+.095)
	if not test_move(global_transform,pas_test,contact,.002):
		return
	var mur := contact.get_collider() as CollisionObject3D
	if not mur or mur.collision_layer!=(INTERIEUR if collision_mask==INTERIEUR else 4):
		return
	var haut := global_transform.translated(Vector3.UP*hauteur_max)
	if test_move(haut,plan):
		return
	var bas := haut.translated(pas_test)
	var retour := KinematicCollision3D.new()
	if test_move(bas,Vector3.DOWN*(hauteur_max+.012),retour) and retour.get_normal().y>.32:
		var h := hauteur_max+retour.get_travel().y
		if h>.009 and h<hauteur_max:
			position.y += h+.004
			if not mode_vr:
				hauteur_vue -= h

func posture(pli:Vector3) -> void:
	var h:=pli.y if pli!=Vector3.ZERO else HAUTEUR
	var r:=pli.x if pli!=Vector3.ZERO else RAYON
	if absf(capsules.height-h)<.00001 and absf(capsules.radius-r)<.00001: return
	# Une capsule a au moins deux rayons de haut. Rétrécir le rayon avant
	# la hauteur à la descente, rétablir les dimensions dans l'ordre inverse.
	if r<capsules.radius: capsules.radius=r
	capsules.height=h
	capsules.radius=r
	volume.position.y=h*.5

func _recaler_vue() -> void:
	var pli:Vector3=passages.ruines.passage_bas(position) if passages and passages.ruines else Vector3.ZERO
	if passages and passages.ruines: posture(pli)
	hauteur_vue=pli.z if pli!=Vector3.ZERO else YEUX
	vue_precedente=Vector3.INF
	camera.position=Vector3.UP*hauteur_vue

# La capsule reste sur la simulation physique. À l'écran seul le déplacement
# de l'œil est interpolé. La rotation de la souris est appliquée immédiatement.
func presenter() -> void:
	if mode_vr or libre: return
	var cible:=position+Vector3.UP*hauteur_vue
	var decalage:=Vector3.ZERO
	if vue_precedente.is_finite() and vue_precedente.distance_squared_to(cible)<.36:
		var f:=clampf(Engine.get_physics_interpolation_fraction(),0.,1.)
		decalage=(vue_precedente-cible)*(1.-f)
	camera.position=Vector3.UP*hauteur_vue+decalage

func avancer(direction: Vector3, vitesse: float, dt: float, saut := false) -> void:
	if not mode_vr: vue_precedente=position+Vector3.UP*hauteur_vue
	var p := position
	var barque:bool=passages!=null and passages.canaux!=null and position.y<1.079
	if barque: saut=false
	var pli:=Vector3.ZERO
	if passages and passages.ruines:
		pli=passages.ruines.passage_bas(position)
		posture(pli)
		if pli!=Vector3.ZERO:
			vitesse=minf(vitesse,1.31 if pli.y<1.78 else 1.843)
			saut=false
	var visee := direction.limit_length(1.)*vitesse
	var accelerer := 21.0 if is_on_floor() else 9.0
	if not mode_vr and is_on_floor():
		# Garder l’arrêt précis dans les encadrements, même en quittant la course.
		var avant:=Vector3(velocity.x,0.,velocity.z)
		accelerer=96. if visee.dot(avant)<avant.length_squared()-.01 else 43.
	var horizontale := Vector3(velocity.x,0.,velocity.z).move_toward(visee,accelerer*dt)
	velocity.x = horizontale.x
	velocity.z = horizontale.z
	if is_on_floor() and not saut and horizontale.is_zero_approx() and velocity.y<=0. and absf(hauteur_vue-YEUX)<.001 and absf(pos_sure.y-position.y-.021)<.002:
		velocity = Vector3.ZERO
		return
	if is_on_floor() and saut:
		velocity.y = 5.45
		fait.emit("saut",{"p":coordonnees(position)})
	elif not is_on_floor():
		velocity.y = maxf(velocity.y-GRAVITE*dt,-25.)
	else:
		velocity.y = -.13
		if collision_mask!=INTERIEUR or (passages.canaux and position.y<1.52): _franchir(horizontale*dt)
	var verticale:=velocity.y
	move_and_slide()
	# Le centre du disque est décalé par rapport à la place du village.
	var interieur:=collision_mask==INTERIEUR
	if not interieur and not paysage.praticable(position):
		var lateral:Vector3=paysage.plateau.longer(p,position)
		position = p
		velocity = lateral/dt+Vector3.UP*verticale
		move_and_slide()
		if not paysage.praticable(position):
			# Une paroi oblique peut dévier le glissement. Rendre uniquement
			# l'avancée horizontale et conserver la gravité sur place.
			position=p
			velocity=Vector3.UP*verticale
			move_and_slide()
			position.x=p.x
			position.z=p.z
		if not arrivee:
			conseil.emit("Bord du plateau" if paysage.plateau.distance_bord(position)<2. else "Eau profonde    ·    Cherche un gué ou un pont")
			fait.emit("limite",{"p":coordonnees(position)})
			arrivee=true
	elif arrivee and p.distance_squared_to(position)>.00001: arrivee=false
	if not interieur: paysage.plateau.mobiliser(position)
	if position.y < (pos_sure.y-1.42 if interieur else paysage.altitude(position,true)-1.0):
		position = pos_sure
		_recaler_vue()
		velocity = Vector3.ZERO
		fait.emit("reprise_sol",{"p":coordonnees(position)})
	if is_on_wall():
		nbr_collisions += 1
		if Time.get_ticks_msec() > delai_choc:
			delai_choc = Time.get_ticks_msec()+600
			fait.emit("obstacle",{"p":coordonnees(position),"normale":coordonnees(get_wall_normal())})
	if is_on_floor():
		var v := Vector2(position.x-p.x,position.z-p.z).length()
		distance += v
		pos_sure = position + Vector3.UP*.021
		var course:=vitesse>(3.32 if mode_vr else VITESSE)
		var foulee:=.936 if course else .765
		if not mode_vr:
			# Adapter l’intervalle à la vitesse réelle, y compris au petit débattement du stick.
			foulee=clampf(0.55+(v/dt)*.168,.765,2.1)
		cycle_pas += .0 if barque else v/foulee
		if cycle_pas >= 1.:
			pas.emit(position,passages.sol(position) if interieur else paysage.semelle(position),course)
			cycle_pas = .0 if mode_vr else fmod(cycle_pas,1.)
	if not mode_vr:
		var oeil:=pli.z if pli!=Vector3.ZERO else (1.12 if barque else YEUX)
		hauteur_vue = lerpf(hauteur_vue,oeil,1.-exp(-dt*(6.4 if barque else 13.0)))

func coordonnees(v: Vector3) -> Array:
	return [snappedf(v.x,.001),snappedf(v.y,.001),snappedf(v.z,.001)]
