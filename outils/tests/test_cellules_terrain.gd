extends SceneTree
## Même visite avec et sans fenêtre de présélection. Pas de rendu matériel.
const Complet=preload("res://plateau/vestiges.gd")
const Fenetre=preload("res://plateau/cellules_terrain.gd")


class Repere:
	extends Node
	var salle:=Node3D.new()
	const COUCHE=4


func _initialize() -> void:
	var a:=Complet.new()
	var b:=Fenetre.new()
	var r:=Repere.new()
	var nombre:=0
	var ecarts:=0
	r.add_child(r.salle)
	for x in range(-34,35):
		for z in range(-32,33,2):
			if (x*x+z*13)%7!=0:
				a.cellules[Vector2i(x,z)]=[]
	b.cellules=a.cellules.duplicate()
	for profil in [0.,228.,877.,32768.]:
		for t in [a,b]:
			t.famille=r
			t.rendu=profil>.0
			t.portee=profil
		var toutes:Dictionary=b.cellules
		for i in range(16):
			var p:=Vector3(-1520.+(i*487)%3603,10.,-1900.+i*411.)
			var q:=p+Vector3(10.,31.,-418.) if i%2 else p
			if i>=10:
				# Bords des cellules, franchissement et retour en vol.
				var d:float=[35.99,36.,62.01,profil+86.,profil+115.,profil+120.01][i-10]
				q=Vector3(-152.+d,100.,0.)
				p=Vector3(456.+d,8.,-152.)
			a.suivre(q,p)
			b.suivre(q,p)
			if not is_same(toutes,b.cellules): ecarts+=1
			for paire in [[a.cellules,b.cellules],[a.actifs,b.actifs],[a.contacts,b.contacts],[a.jardin,b.jardin]]:
				var gauche:Dictionary=paire[0]
				var droite:Dictionary=paire[1]
				nombre+=1
				if gauche.size()!=droite.size() or not gauche.has_all(droite.keys()):
					ecarts+=1
		for t in [a,b]: t.replier()
	r.free()
	print("Cases · ",nombre," comparaisons · ",ecarts," écarts")
	quit(0 if ecarts==0 else 1)
