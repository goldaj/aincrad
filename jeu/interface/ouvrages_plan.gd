extends RefCounted
## Empreintes des maillages fixes. Les coordonnées sont stockées en centimètres
## et les triangles sont déjà découpés autour des cours par l'outil d'atelier.
const TEINTES=[Color("bdab8e"),Color("7d7d87"),Color("ad845e"),Color("8b8779"),Color("9d7bb5"),Color("82bfb9")]
const ENCRE=Color("34333c",.83)

class Lot:
	var bas:bool
	var cadre:Rect2
	var formes:Array
	var points:=PackedVector2Array()
	var faces:=PackedInt32Array()
	var tons:=PackedColorArray()
	var bords:Array[PackedVector2Array]=[]

	func preparer() -> void:
		for forme:Array in formes:
			var couleur:Color=TEINTES[int(forme[0])]
			var coords:Array=forme[1]
			var debut:=points.size()
			for i in range(0,coords.size(),2):
				points.append(Vector2(coords[i],coords[i+1])*.01)
				tons.append(couleur)
			for indice in forme[2]: faces.append(debut+int(indice))
			var depart:=debut
			for fin in forme[3]:
				var ligne:=points.slice(depart,debut+int(fin))
				ligne.append(ligne[0])
				bords.append(ligne)
				depart=debut+int(fin)
		formes.clear()

var lots:Array[Lot]=[]

func _init(site:String) -> void:
	var chemin:="res://monde/emprises_"+site.to_lower()+".json"
	# Un nouveau plateau peut avoir un plan et des routes avant ses volumes.
	if not FileAccess.file_exists(chemin): return
	var donnees:Array=JSON.parse_string(FileAccess.get_file_as_string(chemin))
	for source:Array in donnees:
		var lot:=Lot.new()
		lot.bas=bool(source[0])
		var q:Array=source[2]
		lot.cadre=Rect2(q[0]*.01,q[1]*.01,(q[2]-q[0])*.01,(q[3]-q[1])*.01)
		lot.formes=source[3]
		lots.append(lot)

func dessiner(c:Control,zone:Rect2,bas:bool) -> void:
	var vue:=Transform2D(0.,Vector2.ONE/c.pas,0.,c.localiser(Vector2.ZERO))
	var largeur:=.73 if c.mini else 1.05
	var cadre:=zone.grow(c.pas*1.5)
	for lot:Lot in lots:
		if lot.bas!=bas or not cadre.intersects(lot.cadre): continue
		if not lot.formes.is_empty(): lot.preparer()
		RenderingServer.canvas_item_add_triangle_array(c.get_canvas_item(),lot.faces,vue*lot.points,lot.tons)
		for ligne:PackedVector2Array in lot.bords:
			c.draw_polyline(vue*ligne,ENCRE,largeur,true)
