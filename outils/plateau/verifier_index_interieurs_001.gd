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
	verifier(Index.identifiant("e17454")==117454 and Index.identifiant("r0611")==200611 and Index.identifiant("l1687")==301687 and Index.identifiant("r0000")==200000 and Index.identifiant("l0000")==300000,"plages stables")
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
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--inventaire="):
			_inventaire(arg.substr(13))
	quit(1 if erreurs else 0)

func _inventaire(fichier:String) -> void:
	# Projection prospective de toutes les portes non exclues ; pas une certification
	# des intérieurs encore inexistants ni un banc de FPS.
	var fichier_csv:=FileAccess.open(fichier,FileAccess.READ)
	if not fichier_csv:
		verifier(false,"inventaire CSV lisible")
		return
	var entete:=fichier_csv.get_csv_line()
	var champs:Array[int]=[]
	for nom in ["origin","entrance_id","status","threshold_x","threshold_z"]:
		champs.append(entete.find(nom))
	if -1 in champs:
		verifier(false,"colonnes d'inventaire")
		return
	var index:=Index.new()
	var nombre:=0
	var valides:=true
	while not fichier_csv.eof_reached():
		var ligne:=fichier_csv.get_csv_line()
		if ligne.size()<entete.size(): continue
		if ligne[champs[2]].begins_with("hors_perimetre"): continue
		var id:=int(ligne[champs[1]])
		var q:=Vector2(float(ligne[champs[3]]),float(ligne[champs[4]]))
		if Index.identifiant(ligne[champs[0]].to_lower())!=id or index.points.has(id) or not q.is_finite():
			valides=false
			continue
		index.ajouter(id,q,true)
		nombre+=1
	verifier(valides and nombre>0,"adresses uniques et finies de l'inventaire")
	var ancien:Variant=JSON.parse_string(FileAccess.get_file_as_string("res://monde/interieurs_001.json"))
	if not ancien is Dictionary or not ancien.get("lieux") is Dictionary:
		verifier(false,"ancien catalogue")
		return
	var historiques:=0
	for plan:Dictionary in ancien.lieux.values():
		var seuil:=Vector2(plan.seuil[0],plan.seuil[1])
		if index.points.has(int(plan.id)): valides=false
		index.ajouter(int(plan.id),seuil,true)
		historiques+=1
		for lien:Dictionary in plan.get("issues",[])+plan.get("traverses",[]):
			if index.points.has(int(lien.id)): valides=false
			index.ajouter(int(lien.id),Vector2(lien.seuil[0],lien.seuil[1]),false)
			historiques+=1
	verifier(valides and index.points.size()==nombre+historiques,"aucune collision historique")
	var adresses:=Index.lire_index()
	var plans_valides:=true
	for cle:String in adresses:
		var adresse:Dictionary=adresses[cle]
		var id:=int(adresse.id)
		var point:=Vector2(adresse.seuil[0],adresse.seuil[1])
		if not index.points.has(id) or point.distance_to(index.points[id])>.00021:
			plans_valides=false
			continue
		if adresse.has("pieces") or adresse.has("vues"): plans_valides=false
		var plan:=Index.lire_plan(cle,adresse)
		if plan.is_empty() or not plan.has("pieces") or not plan.has("vues"): plans_valides=false
	verifier(plans_valides,"adresses publiées et plans complets cohérents")
	var compteurs:Array[int]=[]
	var maxi:=0
	var maxi_rectangle:=0
	var max_cellule:=0
	for cellule:Array in index.cellules.values(): max_cellule=maxi(max_cellule,cellule.size())
	var declencheur:=Time.get_ticks_usec()
	for id:int in index.points:
		var q:Vector2=index.points[id]
		var zone:=Rect2(q-Vector2.ONE*8.01,Vector2.ONE*16.02)
		var observe:=index.dans(zone)
		# Contrôle exact : chaque centre est présent et ne peut pas être classé après un autre.
		if observe.is_empty() or id!=observe[0]: valides=false
		compteurs.append(index.dernier_examen)
		maxi=maxi(maxi,index.dernier_examen)
		maxi_rectangle=maxi(maxi_rectangle,observe.size())
	verifier(valides,"chaque centre retrouve son propre seuil")
	verifier(maxi<64,"voisinage borné sur les adresses réelles")
	var ids:Array=index.points.keys()
	var rng:=RandomNumberGenerator.new()
	rng.seed=45102
	for i in 50:
		var q:Vector2=index.points[ids[rng.randi_range(0,ids.size()-1)]]
		q+=Vector2(rng.randf_range(-4.,4.),rng.randf_range(-4.,4.))
		var zone:=Rect2(q-Vector2.ONE*8.01,Vector2.ONE*16.02)
		var attendu:Array[int]=[]
		for id:int in index.points:
			if zone.has_point(index.points[id]): attendu.append(id)
		var centre:=zone.get_center()
		attendu.sort_custom(func(a:int,b:int):return index._plus_proche(a,b,centre))
		verifier(index.dans(zone)==attendu,"inventaire / témoin exhaustif "+str(i))
	compteurs.sort()
	var p95:int=compteurs[floori(.95*(compteurs.size()-1))]
	print("Inventaire 001 : ",nombre," adresses potentielles, ",historiques," historiques, ",adresses.size()," plans publiés ; ",
		index.cellules.size()," cellules ; max cellule ",max_cellule,", max seuil ",maxi,", p95 ",p95,", max rectangle ",maxi_rectangle,
		"; ",(Time.get_ticks_usec()-declencheur)/1000.," ms avec témoin exhaustif")
	print("Index cumulé : ",tests," contrôles ; ",erreurs," écarts")
