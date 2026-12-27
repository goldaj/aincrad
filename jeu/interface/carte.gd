extends Control

const Marche = preload("res://marche.gd")
const FACTEUR = 1.568
const OR = Color("ffe9ab")
const ROUTE = Color("cdbb86")
const FEUILLE = Color("466853")
const ENCRE = Color("0d3034")
var profil := {}
var arbres: Array = []
var origine := Vector2.ZERO
var position_joueur := Vector2.ZERO
var orientation := 0.0
var police: Font

func initialiser(lieu: Node3D, p: Vector3, cap: float, f: Font) -> void:
	clip_contents = true
	profil = lieu.donnees
	origine = size*.5-Vector2(42.,-12.)*FACTEUR
	position_joueur = _local(p.x,p.z)
	orientation = cap
	police = f
	for a in lieu.arbres:
		if absf(a[0]-42.)<215 and absf(a[1]+12.)<184.:
			arbres.append(a)
	var sol := TextureRect.new()
	sol.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
	sol.texture = lieu.terre.get_shader_parameter("masque")
	sol.position = origine-Vector2.ONE*lieu.largeur*FACTEUR*.5
	sol.size = Vector2.ONE*lieu.largeur*FACTEUR
	sol.show_behind_parent = true
	var m := ShaderMaterial.new()
	m.shader = preload("res://interface/plan.gdshader")
	sol.material = m
	add_child(sol)
	queue_redraw()

func _local(x: float, z: float) -> Vector2:
	return origine + Vector2(x,z)*FACTEUR

func _draw() -> void:
	if not police:
		return
	for a in arbres:
		draw_circle(_local(a[0],a[1]),a[2]*FACTEUR,Color(FEUILLE,.75),true,-1.,true)
	for l in profil.barrieres:
		var ruban := PackedVector2Array()
		for q in l:
			ruban.append(_local(q[0],q[1]))
		draw_polyline(ruban,ENCRE,1.9,true)
	for b in profil.batis:
		var q: Array = b.plan
		draw_set_transform(_local(q[0],q[1]),q[4])
		var t := Vector2(q[2],q[3])*FACTEUR
		draw_rect(Rect2(-t*.5,t),Color("ae6347"))
		draw_rect(Rect2(-t*.5,t),Color("633b32"),false,1.3,true)
		draw_line(Vector2(-t.x*.41,0),Vector2(t.x*.41,0),Color("713734"),1.2,true)
	draw_set_transform(Vector2.ZERO)
	draw_circle(_local(profil.eau[0],profil.eau[1]),profil.eau[2]*FACTEUR,Color("3fafb4"),true,-1.,true)
	for s in [-1,1]:
		draw_circle(_local(-19+4.5*s,-55),3.12,Color("794235"),true,-1.,true)
	var decalages := [Vector2(32,18),Vector2(-39,-1),Vector2(22,-40),Vector2(-34,-22),
		Vector2(-44,-22),Vector2(30,-16),Vector2(27,26),Vector2(26,-28),Vector2(-31,-22)]
	for j in Marche.POINTS.size():
		var a: Array = Marche.POINTS[j]
		var p := _local(a[1],a[2])
		var b: Vector2 = p+decalages[j]
		draw_line(p,b,ENCRE,1.7,true)
		draw_circle(b,14.4,ENCRE,true,-1.,true)
		draw_circle(b,13.7,OR,false,1.,true)
		draw_string(police,b+Vector2(-12,5),"%02d"%(j+1),HORIZONTAL_ALIGNMENT_CENTER,24,14,OR)
	var actuel := position_joueur.clamp(Vector2.ONE*14,size-Vector2.ONE*14)
	draw_set_transform(actuel,-orientation)
	draw_circle(Vector2.ZERO,11.,Color("105360"),true,-1.,true)
	draw_colored_polygon([Vector2(0,-11),Vector2(7,7),Vector2(0,4),Vector2(-7,7)],Color("90ffec"))
	draw_set_transform(Vector2.ZERO)
	draw_rect(Rect2(15,15,51,70),Color(ENCRE,.78))
	draw_string(police,Vector2(32,37),"N",HORIZONTAL_ALIGNMENT_LEFT,24,21,OR)
	draw_colored_polygon([Vector2(40,44),Vector2(52,71),Vector2(40,66),Vector2(28,71)],OR)
	draw_rect(Rect2(17,size.y-52,162,36),Color(ENCRE,.78))
	draw_line(Vector2(33,size.y-34),Vector2(33+50*FACTEUR,size.y-34),OR,3.,true)
	draw_string(police,Vector2(124,size.y-28),"50 m",HORIZONTAL_ALIGNMENT_LEFT,48,15,OR)
