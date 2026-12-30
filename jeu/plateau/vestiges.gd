extends "res://plateau/quartiers.gd"
## Une même matrice place la silhouette, son ornement et son appui.
## Les coques de collision ne sont jamais proposées au rendu.
var appuis:Dictionary={}

func _obstacles(cle:Vector2i) -> void:
	var triangles:=PackedVector3Array()
	for ligne:Array in jardin[cle]:
		var banque:String=ligne[0]
		if not appuis.has(banque): continue
		famille._charger(banque,true)
		if not famille.banques.has(banque): continue
		var modeles:Dictionary=famille.banques[banque]
		for nom:String in ligne[1]:
			var contact:="Appuis"+nom
			if not modeles.has(contact): continue
			var id:=banque+"/"+nom
			if not faces.has(id): faces[id]=modeles[contact].get_faces()
			var points:PackedVector3Array=faces[id]
			for poses:Array in ligne[1][nom].values():
				for j in range(0,poses.size(),7):
					triangles.append_array(_transformer(poses,j)*points)
	var corps:=StaticBody3D.new()
	corps.collision_layer=famille.COUCHE
	corps.collision_mask=0
	if not triangles.is_empty():
		var forme:=ConcavePolygonShape3D.new()
		forme.set_faces(triangles)
		forme.backface_collision=true
		var col:=CollisionShape3D.new()
		col.shape=forme
		corps.add_child(col)
	famille.salle.add_child(corps)
	contacts[cle]=corps
