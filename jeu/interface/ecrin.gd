extends Control

const IVOIRE = Color("fff7de")
const OR = Color("f5cd80")
const VERRE = Color("0d252f")
const EAU = Color("99dfcb")
var accueil := true

func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	resized.connect(queue_redraw)

func _losange(p: Vector2, r: float, couleur: Color) -> void:
	var v := PackedVector2Array([p+Vector2.UP*r,p+Vector2.RIGHT*r,p+Vector2.DOWN*r,p+Vector2.LEFT*r])
	draw_colored_polygon(v,couleur)

func _draw() -> void:
	if not accueil:
		draw_rect(Rect2(Vector2.ZERO,size),Color(.014,.048,.065,.51))
		return
	var hauteur := size.y
	var fond := PackedVector2Array()
	var couleurs := PackedColorArray()
	var paliers := [0.0,265.,428.,548.,661.,786.]
	var alpha := [.97,.89,.73,.47,.205,0.0]
	for k in range(paliers.size()-1):
		var a: float = paliers[k]
		var b: float = paliers[k+1]
		fond = PackedVector2Array([Vector2(a,0),Vector2(b,0),Vector2(b,hauteur),Vector2(a,hauteur)])
		couleurs = PackedColorArray([Color(VERRE,alpha[k]),Color(VERRE,alpha[k+1]),
			Color(Color("071d24"),alpha[k+1]),Color(Color("071d24"),alpha[k])])
		draw_polygon(fond,couleurs)
	draw_polygon(PackedVector2Array([Vector2(0,hauteur-101),Vector2(size.x,hauteur-101),
		Vector2(size.x,hauteur),Vector2(0,hauteur)]),PackedColorArray([Color(0,0,0,0),Color(0,0,0,0),Color(.018,.049,.037,.39),Color(.016,.047,.05,.33)]))
	var origine := Vector2(79.,(size.y-810.)*.5)
	var centre := origine+Vector2(34.,103.)
	var x := Vector2.RIGHT
	var y := Vector2.DOWN
	draw_arc(centre,30.,.21*PI,2.1*PI,88,Color(OR,.84),1.25,true)
	draw_arc(centre,25.,1.10*PI,1.9*PI,58,Color(OR,.52),1.0,true)
	for j in range(13):
		var t := PI+PI*j/12.0
		draw_line(centre+Vector2.from_angle(t)*32.,centre+Vector2.from_angle(t)*(37. if j%3==0 else 34.),OR,1.,true)
	draw_polyline(PackedVector2Array([centre-x*28+y,centre-x*9+y*4,centre+y*19,centre+x*9+y*4,centre+x*28+y]),OR,1.65,true)
	draw_line(centre-x*22,centre+x*22,OR,1.4,true)
	for j in range(7):
		var hauteur_pic: float = [6,12,8,21,14,9,5][j]
		var point := centre+x*(j-3)*4.7
		draw_line(point,point-y*hauteur_pic,OR,2.6,true)
	_losange(centre+y*26,3.8,OR)
	draw_line(origine+Vector2(2,257),origine+Vector2(362,257),Color(OR,.43),1.,true)
	_losange(origine+Vector2(2,257),3.,OR)
	_losange(origine+Vector2(362,257),3.,OR)
