extends ColorRect
## Repère commun aux deux cartes. Une unité du dessin des voies vaut un
## mètre du monde. Le déplacement de la carte ne redessine pas les voies.
const ENCRE=Color("0d3034")
const OR=Color("ffe1a0")
const MENTHE=Color("7dffdb")
var carte:=ShaderMaterial.new()
var voies:=Voies.new()

func initialiser(plateau: Node3D) -> void:
	mouse_filter=Control.MOUSE_FILTER_IGNORE
	carte.shader=preload("res://interface/plateau.gdshader")
	carte.set_shader_parameter("regions",plateau.masque)
	carte.set_shader_parameter("parvis",plateau.parvis)
	carte.set_shader_parameter("altitudes",plateau.hauteurs)
	material=carte
	voies.preparer(plateau)
	add_child(voies)

func cadrer(cadre: Vector2, centre: Vector2, pas: float, guide: RefCounted) -> void:
	if size!=cadre:
		size=cadre
		carte.set_shader_parameter("cadre",cadre)
	carte.set_shader_parameter("centre",centre)
	voies.position=cadre*.5-centre/pas
	if voies.pas!=pas:
		carte.set_shader_parameter("pas",pas)
		voies.pas=pas
		voies.scale=Vector2.ONE/pas
		voies.queue_redraw()
	if voies.sentier!=guide:
		voies.sentier=guide
		voies.queue_redraw()

class Voies extends Node2D:
	var chemins: Array[PackedVector2Array]=[]
	var rues: Array[PackedVector2Array]=[]
	var tabliers: Array[PackedVector2Array]=[]
	var pas:=0.
	var sentier: RefCounted

	func preparer(plateau: Node3D) -> void:
		var reseau:Dictionary=plateau.reseau
		for id in reseau.public:
			chemins.append(_ruban(reseau.routes[id]))
		for voie in reseau.rues:
			rues.append(_ruban(voie))
		for d: Dictionary in plateau.ouvrages.liste:
			var cote:Vector2=d.sens*d.longueur*.5
			tabliers.append(PackedVector2Array([d.centre-cote,d.centre+cote]))

	func _ruban(points: Array) -> PackedVector2Array:
		var pts:=PackedVector2Array()
		for q in points: pts.append(Vector2(q[0],q[1]))
		return pts

	func _draw() -> void:
		if pas<=0.: return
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
