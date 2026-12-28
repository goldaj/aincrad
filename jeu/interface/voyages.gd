extends Control
## Carte de voyage. La texture lit les mêmes quatre canaux que la promenade.
## Les numéros représentent des points de départ testables, jamais un lieu
## arbitraire où la capsule pourrait se retrouver dans l’eau ou dans un mur.
signal arrivee(indice: int)
signal survol(indice: int)

const Marche=preload("res://marche.gd")
const ENCRE=Color("0d3034")
const OR=Color("ffe1a0")
const SEL=Color("fff7db")
const MENTHE=Color("7dffdb")
const ORIGINE:=Vector2(2834.,-218.)
const RAYON:=5000.
const LOIN:=Vector2(-1e5,-1e5)
const NOMS={0:"Horunka",16:"Rēzeru",19:"Cité du Départ",28:"Rata",31:"Défilé",36:"Tolbana",42:"Labyrinthe",45:"Petit port",46:"Medai"}
var carte:=ShaderMaterial.new()
var centre:=ORIGINE
var pas:=1.
var police: Font
var gras: Font
var ici:=Vector2.ZERO
var cap:=0.
var reseau: Dictionary
var selection:=0
var indices: Array
var marqueurs: Dictionary={}
var region:=0
var prise:=LOIN
var ancre:=Vector2.ZERO
var glisse:=false
var chemins: Array=[]
var rues: Array=[]
var tabliers: Array=[]
var zoom_base:=1.
var sentier: RefCounted

func initialiser(lieu: Node3D, p: Vector3, direction: float, f: Font, g: Font, groupe: int) -> void:
	clip_contents=true
	mouse_filter=Control.MOUSE_FILTER_STOP
	police=f
	gras=g
	ici=Vector2(p.x,p.z)
	cap=direction
	region=groupe
	indices=Marche.REGIONS[groupe][1]
	selection=int(indices[0])
	var plateau:Node3D=lieu.plateau
	reseau=plateau.reseau
	for id in reseau.public:
		chemins.append(_ruban(reseau.routes[id]))
	for voie in reseau.rues:
		rues.append(_ruban(voie))
	for d: Dictionary in plateau.ouvrages.liste:
		var cote:Vector2=d.sens*d.longueur*.5
		tabliers.append(PackedVector2Array([d.centre-cote,d.centre+cote]))
	var fond:=ColorRect.new()
	fond.mouse_filter=Control.MOUSE_FILTER_IGNORE
	fond.show_behind_parent=true
	fond.size=size
	carte.shader=preload("res://interface/plateau.gdshader")
	carte.set_shader_parameter("regions",plateau.masque)
	carte.set_shader_parameter("parvis",plateau.parvis)
	carte.set_shader_parameter("altitudes",plateau.hauteurs)
	carte.set_shader_parameter("cadre",size)
	fond.material=carte
	add_child(fond)
	mouse_exited.connect(func(): survol.emit(-1))
	cadrer()

func _ruban(points: Array) -> PackedVector2Array:
	var pts:=PackedVector2Array()
	for q in points: pts.append(Vector2(q[0],q[1]))
	return pts

func lieu(id:int) -> Vector2:
	var q:Array=Marche.POINTS[id]
	return Vector2(q[1],q[2])

func montrer(trajet: RefCounted) -> void:
	sentier=trajet
	cadrer()

func cadrer() -> void:
	if sentier:
		var emprise:=Rect2(sentier.points[0],Vector2.ZERO)
		for p in sentier.points: emprise=emprise.expand(p)
		pas=maxf(.436,maxf(emprise.size.x/(size.x-162.),emprise.size.y/(size.y-144.)))
		centre=emprise.get_center()
	elif region==0:
		pas=RAYON*2./(size.y-56.)
		centre=ORIGINE
	else:
		var cadre:=Rect2(lieu(indices[0]),Vector2.ZERO)
		for id in indices: cadre=cadre.expand(lieu(id))
		pas=maxf(1.05,maxf(cadre.size.x/(size.x-139.),cadre.size.y/(size.y-137.)))
		centre=cadre.get_center()
	zoom_base=pas
	_refresh()

func recentrer() -> void:
	centre=ici
	pas=minf(zoom_base,2.1)
	_refresh()

func zoom(rapport: float, pivot: Vector2) -> void:
	var precedent:=pas
	pas=clampf(pas*rapport,.436,RAYON*2./(size.y-56.))
	centre+=(pivot-size*.5)*(precedent-pas)
	_refresh()

func _refresh() -> void:
	if pas>=RAYON*2./(size.y-56.)-.001:
		centre=ORIGINE
	elif centre.distance_to(ORIGINE)>RAYON:
		centre=ORIGINE+ORIGINE.direction_to(centre)*RAYON
	carte.set_shader_parameter("pas",pas)
	carte.set_shader_parameter("centre",centre)
	_repartir()
	queue_redraw()

func localiser(p: Vector2) -> Vector2:
	return (p-centre)/pas+size*.5

func _repartir() -> void:
	marqueurs.clear()
	if sentier: return
	# Séparer les épingles de la place, du parvis et du pont quand le
	# district est vu en entier. Le pied du filet désigne la vraie pose.
	for id in indices:
		var p:=localiser(lieu(id))
		if not Rect2(Vector2.ZERO,size).grow(-3.).has_point(p): continue
		var place:=p
		var prix:=INF
		for i in range(71):
			var q:Vector2=p if i==0 else p+Vector2.from_angle(2.4*i)*(12.+7.8*sqrt(i))
			if not Rect2(Vector2.ZERO,size).grow(-19.).has_point(q): continue
			var cout:=p.distance_to(q)
			if q.x<77. and q.y<91.: cout+=110.
			if q.x<171. and q.y>size.y-51.: cout+=110.
			if q.distance_to(localiser(ici))<32.: cout+=78.
			for autre: Vector2 in marqueurs.values():
				if q.distance_to(autre)<34.: cout+=200.
			if cout<prix:
				place=q
				prix=cout
				if prix<.01: break
		marqueurs[id]=place

func accentuer(id: int) -> void:
	selection=id
	queue_redraw()

func _choix(p: Vector2) -> int:
	for id in marqueurs:
		if p.distance_to(marqueurs[id])<18.: return id
	return -1

func _gui_input(e: InputEvent) -> void:
	if e is InputEventMouseButton:
		if e.button_index==MOUSE_BUTTON_LEFT:
			if e.pressed:
				prise=e.position
				ancre=centre
				glisse=false
			else:
				var repere:=_choix(e.position)
				if not glisse and prise!=LOIN and repere>=0 and repere==_choix(prise):
					arrivee.emit(repere)
				prise=LOIN
				glisse=false
		elif e.pressed:
			match e.button_index:
				MOUSE_BUTTON_WHEEL_UP: zoom(.74,e.position)
				MOUSE_BUTTON_WHEEL_DOWN: zoom(1./.74,e.position)
				MOUSE_BUTTON_RIGHT: cadrer()
		accept_event()
	elif e is InputEventMouseMotion:
		var id:=_choix(e.position)
		if prise!=LOIN and e.button_mask&MOUSE_BUTTON_MASK_LEFT:
			if glisse or e.position.distance_to(prise)>4.:
				glisse=true
				centre=ancre-(e.position-prise)*pas
				_refresh()
		else:
			if id!=selection: survol.emit(id)
		mouse_default_cursor_shape=Control.CURSOR_DRAG if glisse else Control.CURSOR_POINTING_HAND if id!=-1 else Control.CURSOR_ARROW

func _texte(a: Vector2, s: String, couleur: Color, taille: int, centrer:=false) -> void:
	var largeur:=gras.get_string_size(s,HORIZONTAL_ALIGNMENT_LEFT,-1,taille).x
	if centrer: a.x-=largeur*.5
	draw_string_outline(gras,a.round(),s,HORIZONTAL_ALIGNMENT_LEFT,-1,taille,4,Color(ENCRE,.78))
	draw_string(gras,a.round(),s,HORIZONTAL_ALIGNMENT_LEFT,-1,taille,couleur)

func _draw() -> void:
	if not police: return
	var centre_plateau:=localiser(ORIGINE)
	draw_set_transform(localiser(Vector2.ZERO),0.,Vector2.ONE/pas)
	if pas<12.:
		for ruban in rues:
			if ruban.size()>1: draw_polyline(ruban,Color("f9d79daf"),maxf(2.,pas*1.1),true)
	for ruban in chemins:
		if ruban.size()>1: draw_polyline(ruban,Color("7d502db3"),maxf(3.9,pas*2.35),true)
	for ruban in chemins:
		if ruban.size()>1: draw_polyline(ruban,Color("ffe9ab"),maxf(2.8,pas*1.17),true)
	if pas<13.:
		for tablier in tabliers:
			draw_polyline(tablier,ENCRE,pas*3.1,true)
			draw_polyline(tablier,OR,pas*1.55,true)
	if sentier:
		var trace:PackedVector2Array=sentier.points
		draw_polyline(trace,Color(ENCRE,.97),maxf(2.4,pas*6.4),true)
		draw_polyline(trace,MENTHE,maxf(1.4,pas*3.4),true)
	draw_set_transform(Vector2.ZERO)
	draw_arc(centre_plateau,RAYON/pas+3.,0.,TAU,720,Color(OR,.93),1.6,true)
	draw_arc(centre_plateau,RAYON/pas+8.,0.,TAU,720,Color(OR,.44),.75,true)
	if not sentier and region==0 and pas>19.:
		for i in 72:
			var u:=Vector2.from_angle(i*TAU/72.)
			draw_line(centre_plateau+u*(RAYON/pas+5.),centre_plateau+u*(RAYON/pas+(16. if i%6==0 else 8.)),Color(OR,.69),1.,true)
	# Filet du nord, échelle graphique, puis pastilles des itinéraires.
	draw_rect(Rect2(13,13,51,70),Color(ENCRE,.78))
	_texte(Vector2(38,35),"N",OR,19,true)
	draw_colored_polygon([Vector2(38,40),Vector2(49,70),Vector2(38,64),Vector2(27,70)],OR)
	draw_colored_polygon([Vector2(38,40),Vector2(49,70),Vector2(38,64)],Color("bf9459"))
	var long:=1000.
	for m in [2000.,1000.,500.,250.,100.,50.,20.]:
		if m/pas<94.:
			long=m
			break
	var y:=size.y-31.
	draw_rect(Rect2(13,y-17,154,34),Color(ENCRE,.85))
	var x:=25.+long/pas
	draw_polyline(PackedVector2Array([Vector2(25,y-3),Vector2(25,y+3),Vector2(x,y+3),Vector2(x,y-3)]),OR,2.,true)
	_texte(Vector2(x+8,y+5),"%d km"%(long/1000.) if long>=1000. else "%d m"%long,SEL,13)
	for id: int in marqueurs:
		var b:Vector2=marqueurs[id]
		var p:=localiser(lieu(id))
		if b.distance_to(p)>15.:
			draw_line(p,b,ENCRE,2.,true)
			draw_circle(p,3.,ENCRE,true,-1.,true)
			draw_circle(p,1.52,OR,true,-1.,true)
		if region==0 and pas>18. and NOMS.has(id):
			var titre:String=NOMS[id]
			var gauche:=id in [0,16,31,42,19]
			var v:=gras.get_string_size(titre,HORIZONTAL_ALIGNMENT_LEFT,-1,14).x
			var a:=b+Vector2(-20.-v if gauche else 20.,5.)
			_texte(a,titre,SEL,14)
		var actuel:bool=id==selection
		var couleur:=MENTHE if actuel else OR
		draw_circle(b,16. if actuel else 13.6,ENCRE,true,-1.,true)
		draw_circle(b,14.4 if actuel else 12.5,couleur,actuel,-1. if actuel else 1.15,true)
		draw_string(gras,b+Vector2(-11,5),str(indices.find(id)+1),HORIZONTAL_ALIGNMENT_CENTER,22,14,ENCRE if actuel else couleur)
	if sentier:
		for extremite in [0,-1]:
			var q:=localiser(sentier.points[extremite])
			if not Rect2(Vector2.ZERO,size).grow(16.).has_point(q): continue
			if q.distance_to(localiser(ici))<29.:
				var decalage:=Vector2(0.,-37. if q.y>56. else 37.)
				draw_line(q,q+decalage,ENCRE,2.,true)
				q+=decalage
			draw_circle(q,17.,ENCRE,true,-1.,true)
			draw_circle(q,14.,OR if extremite==-1 else MENTHE,true,-1.,true)
			draw_string(gras,q+Vector2(-12,5),"A" if extremite==0 else "B",HORIZONTAL_ALIGNMENT_CENTER,24,15,ENCRE)
	var p:=localiser(ici)
	if Rect2(Vector2.ZERO,size).grow(-11).has_point(p):
		draw_set_transform(p,-cap)
		draw_circle(Vector2.ZERO,11.,ENCRE,true,-1.,true)
		draw_colored_polygon([Vector2(0,-11),Vector2(7,7),Vector2(0,4),Vector2(-7,7)],MENTHE)
		draw_set_transform(Vector2.ZERO)
	draw_rect(Rect2(Vector2.ZERO,size),Color(OR,.39),false,1.5,true)
