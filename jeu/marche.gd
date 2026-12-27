extends CharacterBody3D

signal pas(p: Vector3, sol: String, course: bool)
signal fait(nom: String, infos: Dictionary)
signal conseil(message: String)

const YEUX = 1.67
const HAUTEUR = 1.79
const RAYON = .31
const VITESSE = 3.32
const COURSE = 6.25
const GRAVITE = 18.0
const POINTS = [
	["Place",1.17,14.4,-3.48,-7.3],
	["Bassin",-11.53,10.99,-5.7,3.8],
	["Restaurant",2.3,-1.7,-1.,-9.],
	["Auberge",-35.42,-14.5,-41.,-25.],
	["Porte du bois",-15.59,-40.38,-19.,-55.],
	["Verger",28.,-70.,41.9,-91.],
	["Champs",0.,66.4,8.,80.],
	["Enclos",76.,2.15,59.,-9.],
	["Lisière",217.,-48.,191.,-36.],
]

var camera := Camera3D.new()
var mobile := Camera3D.new()
var paysage: Node3D
var capsules := CapsuleShape3D.new()
var libre := false
var mode_vr := false
var options := {}
var pos_sure := Vector3.ZERO
var volume := CollisionShape3D.new()
var metre := 0.0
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

func installer(lieu: Node3D, pref: Dictionary, xr: bool) -> void:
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
	volume.position.y = HAUTEUR*.5
	add_child(volume)
	camera.name = "Marche"
	camera.position.y = YEUX
	mobile.name = "Libre"
	add_child(camera)
	add_child(mobile)
	for c: Camera3D in [camera,mobile]:
		c.near = .054
		c.far = 6480.
	appliquer(pref)
	if not xr:
		camera.current = true
	repartir(0)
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

func repartir(index: int) -> void:
	var q: Array = POINTS[index]
	var p := Vector3(q[1],0,q[2])
	p.y = paysage.altitude(p)+.041
	position = p
	pos_sure = p
	_recaler_vue()
	velocity = Vector3.ZERO
	tangage = .044 if index==0 else .009
	cap = atan2(p.x-float(q[3]),p.z-float(q[4]))
	camera.rotation = Vector3(tangage,cap,0)
	metre = 0.0
	arrivee = false
	if libre:
		basculer()
	fait.emit("repere", {"lieu":q[0],"p":coordonnees(p)})

func basculer() -> void:
	if mode_vr:
		return
	libre = not libre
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
		course = false
	else:
		_regard(_stick(JOY_AXIS_RIGHT_X,JOY_AXIS_RIGHT_Y)*dt*options.sensibilite*2.35)
	avance = avance.limit_length(1.0)
	var dir := Vector3(avance.x,0,avance.y)
	if libre:
		var vitesse := vitesse_libre*(3.25 if course else 1.0)
		var dd := mobile.global_basis*dir + Vector3.UP*axe_y
		mobile.global_position += dd.limit_length(1.0)*vitesse*dt
		if attente_pose:
			attente_pose = false
			_poser()
		clic_saut = false
	else:
		avancer(Basis(Vector3.UP,cap)*dir,COURSE if course else VITESSE,dt,clic_saut)
		clic_saut = false

func _poser() -> void:
	var p := mobile.global_position
	if Vector2(p.x,p.z).length() <= paysage.rayon:
		p.y = paysage.altitude(p)+.037
		if accessible(p):
			camera.rotation = Vector3(tangage,cap,0)
			basculer()
			position = p
			pos_sure = p
			_recaler_vue()
			fait.emit("pose",{"p":coordonnees(p)})
			return
	conseil.emit("Sol indisponible    ·    Vise un espace dégagé dans les 300 m du village")

func accessible(p: Vector3, inclure_marches := true) -> bool:
	if Vector2(p.x,p.z).length() > paysage.rayon:
		return false
	var param := PhysicsShapeQueryParameters3D.new()
	param.shape = capsules
	param.transform = Transform3D(Basis.IDENTITY,p+Vector3.UP*(capsules.height*.5+.019))
	param.collision_mask = 6 if inclure_marches else 2
	return get_world_3d().direct_space_state.intersect_shape(param,1).is_empty()

func _franchir(plan: Vector3) -> void:
	# La capsule arrondie touche les nez de marche avant que son axe ne les surplombe.
	if plan.length_squared()<.000001 or velocity.y>0.0:
		return
	var hauteur_max := .219
	var contact := KinematicCollision3D.new()
	var pas_test := plan.normalized()*(plan.length()+.095)
	if not test_move(global_transform,pas_test,contact,.002):
		return
	var mur := contact.get_collider() as CollisionObject3D
	if not mur or mur.collision_layer!=4:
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

func _recaler_vue() -> void:
	hauteur_vue=YEUX
	vue_precedente=Vector3.INF
	camera.position=Vector3.UP*YEUX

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
	var visee := direction.limit_length(1.)*vitesse
	var accelerer := 21.0 if is_on_floor() else 9.0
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
		_franchir(horizontale*dt)
	move_and_slide()
	var dist := Vector2(position.x,position.z).length()
	if dist > paysage.rayon:
		var d: Vector2 = Vector2(position.x,position.z).normalized() * (paysage.rayon-.003)
		position.x = d.x
		position.z = d.y
		velocity = Vector3.ZERO
	if dist > paysage.rayon-13.0 and not arrivee:
		arrivee = true
		conseil.emit("Lisière du secteur    ·    F   survoler au-delà    ·    R   revenir sur la place")
		fait.emit("limite",{"p":coordonnees(position)})
	if dist < paysage.rayon-18.0:
		arrivee = false
	if position.y < paysage.altitude(position)-1.0:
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
		metre += v
		distance += v
		pos_sure = position + Vector3.UP*.021
		if metre > (.936 if vitesse > VITESSE else .765):
			var type: Color = paysage.surface(position)
			pas.emit(position,"pierre" if type.r>.36 and type.g>.5 else ("terre" if type.r>.39 else "herbe"),vitesse>VITESSE)
			metre = 0.
	if not mode_vr:
		hauteur_vue = lerpf(hauteur_vue,YEUX,1.-exp(-dt*13.0))

func coordonnees(v: Vector3) -> Array:
	return [snappedf(v.x,.001),snappedf(v.y,.001),snappedf(v.z,.001)]
