extends Control

signal arrivee(indice: int)
signal survol(indice: int)

const Marche = preload("res://marche.gd")
var facteur := 1.568
var ids:Array=[]
var echelle:=50
const OR = Color("ffe9ab")
const ROUTE = Color("cdbb86")
const FEUILLE = Color("466853")
const ENCRE = Color("0d3034")
var profil := {}
var arbres := PackedVector3Array()
var origine := Vector2.ZERO
var position_joueur := Vector2.ZERO
var orientation := 0.0
var police: Font
var marqueurs:Dictionary={}
var selection:=-1
var prise:=-1
var pointeur:=-1

func initialiser(lieu: Node3D, p: Vector3, cap: float, f: Font, region:=1) -> void:
	clip_contents = true
	profil = lieu.donnees
	var detail:=region==Marche.MAISONS
	facteur=4.36 if detail else 1.568
	echelle=20 if detail else 50
	var centre:=Vector2(5.,0.) if detail else Vector2(42.,-12.)
	origine=size*.5-centre*facteur
	position_joueur = _local(p.x,p.z)
	orientation = cap
	police = f
	arbres=lieu.couvert.plan(centre,Vector2(83.,67.) if detail else Vector2(215.,184.))
	var sol := TextureRect.new()
	sol.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	sol.texture = lieu.terre.get_shader_parameter("masque")
	sol.position = origine-Vector2.ONE*lieu.largeur*facteur*.5
	sol.size = Vector2.ONE*lieu.largeur*facteur
	sol.show_behind_parent = true
	var m := ShaderMaterial.new()
	m.shader = preload("res://interface/plan.gdshader")
	sol.material = m
	add_child(sol)
	var decalages:=[Vector2(32,18),Vector2(-39,-1),Vector2(22,-40),Vector2(-34,-22),
		Vector2(-44,-22),Vector2(30,-16),Vector2(27,26),Vector2(26,-28),Vector2(-31,-22),
		Vector2(70,23),Vector2(27,-45)]
	ids=Marche.REGIONS[region][1]
	for j in ids.size():
		var a:Array=Marche.POINTS[ids[j]]
		if detail:
			# Les fiches donnent la destination au pied des marches et le toit visé.
			# Décaler les pastilles derrière le faîtage pour laisser visible le joueur.
			var mur:=_local(a[3],a[4])
			marqueurs[ids[j]]=mur+(_local(a[3],a[4])-_local(a[1],a[2])).normalized()*46.
		else:
			marqueurs[ids[j]]=_local(a[1],a[2])+decalages[j]
	mouse_exited.connect(func(): survol.emit(-1); pointeur=-1; prise=-1)
	queue_redraw()

func accentuer(id: int) -> void:
	selection=id
	queue_redraw()

func _choix(p: Vector2) -> int:
	for id in marqueurs:
		if p.distance_to(marqueurs[id])<16.: return id
	return -1

func _gui_input(e: InputEvent) -> void:
	if e is InputEventMouseButton and e.button_index==MOUSE_BUTTON_LEFT:
		var id:=_choix(e.position)
		if e.pressed: prise=id
		elif id!=-1 and id==prise: arrivee.emit(id)
		if not e.pressed: prise=-1
		accept_event()
	if e is InputEventMouseMotion:
		var id:=_choix(e.position)
		if id!=pointeur:
			pointeur=id
			survol.emit(id)
		mouse_default_cursor_shape=Control.CURSOR_POINTING_HAND if id!=-1 else Control.CURSOR_ARROW

func _local(x: float, z: float) -> Vector2:
	return origine + Vector2(x,z)*facteur

func _draw() -> void:
	if not police:
		return
	for a in arbres:
		draw_circle(_local(a[0],a[1]),a[2]*facteur,Color(FEUILLE,.75),true,-1.,true)
	for l in profil.barrieres:
		var ruban := PackedVector2Array()
		for q in l:
			ruban.append(_local(q[0],q[1]))
		draw_polyline(ruban,ENCRE,1.9,true)
	for b in profil.batis:
		var q: Array = b.plan
		draw_set_transform(_local(q[0],q[1]),q[4])
		var t := Vector2(q[2],q[3])*facteur
		draw_rect(Rect2(-t*.5,t),Color("ae6347"))
		draw_rect(Rect2(-t*.5,t),Color("633b32"),false,1.3,true)
		draw_line(Vector2(-t.x*.41,0),Vector2(t.x*.41,0),Color("713734"),1.2,true)
	draw_set_transform(Vector2.ZERO)
	draw_circle(_local(profil.eau[0],profil.eau[1]),profil.eau[2]*facteur,Color("3fafb4"),true,-1.,true)
	for s in [-1,1]:
		draw_circle(_local(-19+4.5*s,-55),3.12,Color("794235"),true,-1.,true)
	for j in marqueurs:
		var a: Array = Marche.POINTS[j]
		var p := _local(a[1],a[2])
		var b: Vector2 = marqueurs[j]
		var actif:bool=j==selection
		var visitable:=Marche.PORTES.has(j)
		draw_line(p,b,ENCRE,1.7,true)
		if visitable:
			var mur:=_local(a[3],a[4])
			draw_line(mur,p,OR,1.7,true)
			draw_circle(mur,4.6,ENCRE,true,-1.,true)
			draw_circle(mur,3.2,OR,true,-1.,true)
			draw_arc(b,17.1,0.,TAU,32,OR,2.4,true)
		draw_circle(b,15.2,ENCRE,true,-1.,true)
		draw_circle(b,13.7,Color("90ffec") if actif else OR,actif,-1. if actif else 1.,true)
		var numero:=ids.find(j)+1
		draw_string(police,b+Vector2(-12,5),"%02d"%numero,HORIZONTAL_ALIGNMENT_CENTER,24,14,ENCRE if actif else OR)
	var actuel := position_joueur.clamp(Vector2.ONE*14,size-Vector2.ONE*14)
	draw_set_transform(actuel,-orientation)
	draw_circle(Vector2.ZERO,11.,Color("105360"),true,-1.,true)
	draw_colored_polygon([Vector2(0,-11),Vector2(7,7),Vector2(0,4),Vector2(-7,7)],Color("90ffec"))
	draw_set_transform(Vector2.ZERO)
	draw_rect(Rect2(15,15,51,70),Color(ENCRE,.78))
	draw_string(police,Vector2(32,37),"N",HORIZONTAL_ALIGNMENT_LEFT,24,21,OR)
	draw_colored_polygon([Vector2(40,44),Vector2(52,71),Vector2(40,66),Vector2(28,71)],OR)
	draw_rect(Rect2(17,size.y-52,162,36),Color(ENCRE,.78))
	draw_line(Vector2(33,size.y-34),Vector2(33+echelle*facteur,size.y-34),OR,3.,true)
	draw_string(police,Vector2(124,size.y-28),"%d m"%echelle,HORIZONTAL_ALIGNMENT_LEFT,48,15,OR)
