extends SceneTree
# Contrôle de charge synthétique. Aucun maillage / fenêtre, ni préférence personnelle.
const Index=preload("res://plateau/adresses_interieurs_001.gd")
var erreurs:=0
var tests:=0
func verifier(ok:bool,nom:String) -> void:
	tests+=1
	if not ok:
		erreurs+=1
		printerr("ECART ",nom)

func _initialize() -> void:
	var index:=Index.new()
	for i:int in range(20000):
		# 20 000 seuils répartis en cellules, y compris coordonnées négatives.
		var q:=Vector2(i%200*5.-500.,floori(i/200.)*5.-250.)
		index.ajouter(100001+i,q,true)
	index.ajouter(1300,Vector2(.11,.12),false)
	verifier(Index.identifiant("e17454")==117454 and Index.identifiant("r00611")==200611 and Index.identifiant("l01688")==301688,"plages stables")
	verifier(Index.identifiant("e00000")==-1 and Index.identifiant("../xx1")==-1,"clés invalides")
	var rng:=RandomNumberGenerator.new()
	rng.seed=45102
	var maximum:=0
	var t:=Time.get_ticks_usec()
	for i in 100:
		var q:=Vector2(rng.randf_range(-500.,500.),rng.randf_range(-250.,250.))
		var zone:=Rect2(q-Vector2.ONE*8.01,Vector2.ONE*16.02)
		var attendu:Array[int]=[]
		for id:int in index.points:
			if zone.has_point(index.points[id]): attendu.append(id)
		attendu.sort_custom(func(a:int,b:int):return index._plus_proche(a,b,q))
		var observe:=index.dans(zone)
		verifier(attendu==observe,"égalité exhaustive "+str(i))
		maximum=maxi(maximum,index.dernier_examen)
	var region:=Rect2(Vector2(-600.,-400.),Vector2(1200.,800.))
	var l:=index.dans(region,true,64)
	verifier(l.size()==64 and not 1300 in l,"limite des marqueurs primaires")
	verifier(maximum<64,"voisinage borné, maximum "+str(maximum))
	index.effacer()
	verifier(index.dans(region).is_empty(),"réinstallation")
	print("Index 001 : ",tests," contrôles ; ",erreurs," écarts ; max ",maximum," adresses examinées à un seuil / 20 001 ; ",(Time.get_ticks_usec()-t)/1000.," ms avec témoin exhaustif")
	quit(1 if erreurs else 0)
