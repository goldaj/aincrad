extends SceneTree
## Sans monde, éclairage, audio ni image de référence.
const Profil=preload("res://rendu/profil_de_marche.gd")
var total:=0
var echecs:=PackedStringArray()


func _ok(vrai:bool,cas:String) -> void:
	total+=1
	if not vrai: echecs.append(cas)


func _initialize() -> void:
	var p:=Profil.new()
	var ligne:=[[2,5],[5,9],[5,9],[11,9]]
	_ok(p.preparer(ligne,{"0":1.,"1":6.,"2":6.,"3":3.},true),"trace avec doublon")
	_ok(is_equal_approx(p.longueur,11.),"abscisse horizontale")
	_ok(p.position_a(-3.)==Vector3(2,1,5),"avant le départ")
	_ok(p.position_a(2.5).is_equal_approx(Vector3(3.5,3.5,7)),"montée")
	_ok(p.position_a(5.)==Vector3(5,6,9),"sommet")
	_ok(p.position_a(9.)==Vector3(9,4,9),"descente")
	_ok(p.position_a(27.)==Vector3(11,3,9),"après la fin")
	_ok(p.direction(8.,.0,false,2.,1.).is_equal_approx(Vector2.RIGHT),"en avant")
	_ok(p.direction(8.,PI*.5,true,2.,1.).is_equal_approx(Vector2.UP),"angle au retour")
	_ok(p.direction(5.,.0,true,4.,.0).is_equal_approx(Vector2(-.6,-.8)),"virage au retour")
	_ok(not p.preparer(ligne,{},true),"repères absents")
	_ok(not p.preparer(ligne,{0:0,1:1,2:1,4:2}),"index manquant")
	_ok(not p.preparer([[0,1],[0,1]],{0:2,1:4}),"paroi verticale")
	_ok(not p.preparer([[0,1],[0,1]]),"longueur nulle")
	_ok(not p.preparer([[0,1],[2,1]],{0:INF,1:4}),"hauteur infinie")
	_ok(not p.preparer([[0,1],[2,1]],{0:true,1:4}),"cote non numérique")
	_ok(not p.preparer([[0,NAN],[2,1]]),"sommet non fini")
	_ok(p.preparer([[0,0],[1,0],[1,1],[0,0]]),"boucle sans cote")
	_ok(p.direction(1.).is_equal_approx(Vector2.DOWN),"tangente en boucle")
	_ok(p.direction(1.,.0,true).is_equal_approx(Vector2.LEFT),"tangente au retour")
	print("Profil de marche · %d contrôles, %d écarts."%[total,echecs.size()])
	for echec in echecs: printerr(echec)
	quit(0 if echecs.is_empty() else 1)
