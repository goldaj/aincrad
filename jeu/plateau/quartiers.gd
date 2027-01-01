extends RefCounted
## Groupes de modèles orientés par case. La portée d'un accessoire peut
## dépasser sa valeur normale en plein détail, tout en suivant l'horizon.
const Portees=preload("res://rendu/portees.gd")
const MAILLE=76.
const MARGE_OUVERTURE=86.
const MARGE_APPUI=36.
var cellules:Dictionary={}
var actifs:Dictionary={}
var visibles:=0
var portee:=0.
var detail:=0.
var famille:Node
var matiere:Callable
var reserve:=PackedByteArray()
var index:Dictionary={}
var jardin:Dictionary={}
var contacts:Dictionary={}
var faces:Dictionary={}
var rendu:=false

func installer(p:Node,documents:Dictionary,choix:Callable) -> Dictionary:
	famille=p
	rendu=DisplayServer.get_name()!="headless"
	matiere=choix
	var d:={"lots":{},"lumieres":[],"sources":[],"barque":false,"roues":{},"pertuis":[]}
	for fiche:Dictionary in documents.chantiers.values():
		d.lots.merge(fiche.lots)
		d.pertuis.append_array(fiche.get("pertuis",[]))
		d.roues.merge(fiche.get("roues",{}))
		d.lumieres.append_array(fiche.lumieres)
		d.sources.append_array(fiche.sources)
		if fiche.get("barque",false): d.barque=true
		for banque:String in fiche.instances:
			for nom:String in fiche.instances[banque]:
				var v:=nom.split("_")
				var k:=Vector2i(v[0].to_int(),v[1].to_int())
				if not cellules.has(k): cellules[k]=[]
				cellules[k].append([banque,fiche.instances[banque][nom]])
	return d

func annexer(nom:String) -> bool:
	var fichier:=FileAccess.open(nom,FileAccess.READ)
	if not fichier or fichier.get_buffer(4).get_string_from_ascii()!="RP01" or fichier.get_32()!=int(MAILLE): return false
	var taille:=fichier.get_32()
	if taille<=0 or taille>fichier.get_length()-fichier.get_position(): return false
	var table:Variant=JSON.parse_string(fichier.get_buffer(taille).get_string_from_utf8())
	if not table is Dictionary: return false
	# Un seul accès disque. Le petit flux reste comprimé et appartient
	# au même tirage que son index, même si l'atelier le régénère.
	reserve=fichier.get_buffer(fichier.get_length()-fichier.get_position())
	for nom_case:String in table:
		var coupe:Array=table[nom_case]
		if coupe.size()!=3 or coupe[0]<0 or coupe[1]<=0 or coupe[2]<=0: return false
		if coupe[0]+coupe[1]>reserve.size(): return false
		var v:=nom_case.split("_")
		var k:=Vector2i(v[0].to_int(),v[1].to_int())
		index[k]=table[nom_case]
		if not cellules.has(k): cellules[k]=[]
	return true

func _charger(k:Vector2i) -> void:
	if jardin.has(k): return
	var lots:Array=cellules[k].duplicate()
	if index.has(k):
		var f:Array=index[k]
		var debut:=int(f[0])
		var paquet:=reserve.slice(debut,debut+int(f[1])).decompress(int(f[2]),FileAccess.COMPRESSION_DEFLATE)
		var d:Variant=JSON.parse_string(paquet.get_string_from_utf8()) if paquet.size()==int(f[2]) else null
		if d is Dictionary:
			for banque:String in d: lots.append([banque,d[banque]])
		else:
			push_error("La cellule %s des rives est illisible"%str(k))
	jardin[k]=lots
	for ligne:Array in lots:
		if rendu or ligne[0]=="pierres": famille._preparer(ligne[0])

func regler(opt:Dictionary) -> void:
	portee=opt.horizon
	detail=Portees.detail(opt)
	for lot:Node3D in actifs.values():
		lot.get_parent().remove_child(lot)
		lot.queue_free()
	actifs.clear()
	visibles=0

func _ouvrir(cle:Vector2i) -> void:
	var racine:=Node3D.new()
	famille.salle.add_child(racine)
	actifs[cle]=racine
	for ligne:Array in jardin[cle]:
		var banque:String=ligne[0]
		famille._charger(banque,true)
		if not famille.banques.has(banque): continue
		var donnees:Dictionary=ligne[1]
		for nom:String in donnees:
			if not famille.banques[banque].has(nom):
				push_error("Modèle absent · "+banque+" / "+nom)
				continue
			var modele:Mesh=famille.banques[banque][nom]
			for limite:String in donnees[nom]:
				var poses:Array=donnees[nom][limite]
				var m:=MultiMesh.new()
				m.transform_format=MultiMesh.TRANSFORM_3D
				m.mesh=modele
				m.instance_count=poses.size()/7
				for i in m.instance_count:
					m.set_instance_transform(i,_transformer(poses,i*7))
				var objet:=MultiMeshInstance3D.new()
				objet.multimesh=m
				objet.material_override=matiere.call(nom)
				objet.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
				objet.extra_cull_margin=1.6
				if nom.begins_with("Cascade") or nom.begins_with("Ecume") or nom.begins_with("Brumisation"):
					objet.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
				racine.add_child(objet)
				var fin:=portee if limite=="0" else minf(portee,maxf(detail,limite.to_float()))
				objet.visibility_range_end=Portees.fin_visible(fin+.5*objet.get_aabb().size.length())
				visibles+=m.instance_count

static func _transformer(poses:Array,j:int) -> Transform3D:
	var p:=Vector3(poses[j],poses[j+1],poses[j+2])
	var base:=Basis(Vector3.UP,-poses[j+3])*Basis.from_scale(Vector3(poses[j+4],poses[j+5],poses[j+6]))
	return Transform3D(base,p)

func _obstacles(cle:Vector2i) -> void:
	# La silhouette des corniches tient lieu de collision. Appliquer la
	# transformation au triangle évite les contacts de boîtes invisibles.
	var triangles:=PackedVector3Array()
	for ligne:Array in jardin[cle]:
		if ligne[0]!="pierres": continue
		famille._charger(ligne[0],true)
		if not famille.banques.has(ligne[0]): continue
		var pierres:Dictionary=famille.banques[ligne[0]]
		for nom:String in ligne[1]:
			if not faces.has(nom): faces[nom]=pierres[nom].get_faces()
			var points:PackedVector3Array=faces[nom]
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

func replier() -> void:
	for liste:Dictionary in [actifs,contacts]:
		for objet:Node3D in liste.values():
			objet.get_parent().remove_child(objet)
			objet.queue_free()
		liste.clear()
	visibles=0
	jardin.clear()

func _cases_a_suivre(_oeil:Vector3,_pied:Vector3) -> Dictionary:
	return cellules

func suivre(oeil:Vector3,pied:Vector3) -> void:
	var q:=Vector2(oeil.x,oeil.z)
	var corps:=Vector2(pied.x,pied.z)
	var attente:=[]
	var sol:=[]
	for cle:Vector2i in _cases_a_suivre(oeil,pied):
		var bas:=Vector2(cle)*MAILLE
		var d:=q.distance_to(q.clamp(bas,bas+Vector2.ONE*MAILLE))
		var distance_pied:=minf(d,corps.distance_to(corps.clamp(bas,bas+Vector2.ONE*MAILLE)))
		if actifs.has(cle):
			if d>portee+115.:
				var lot:Node3D=actifs[cle]
				for m:MultiMeshInstance3D in lot.get_children(): visibles-=m.multimesh.instance_count
				lot.get_parent().remove_child(lot)
				lot.queue_free()
				actifs.erase(cle)
		elif rendu and d<=portee+MARGE_OUVERTURE:
			_charger(cle)
			attente.append(cle)
		if contacts.has(cle):
			if distance_pied>62.:
				var bloc:StaticBody3D=contacts[cle]
				bloc.get_parent().remove_child(bloc)
				bloc.queue_free()
				contacts.erase(cle)
		elif distance_pied<MARGE_APPUI:
			_charger(cle)
			sol.append(cle)
		if distance_pied>maxf(portee+120.,70.): jardin.erase(cle)
	for k:Vector2i in attente: _ouvrir(k)
	for k:Vector2i in sol: _obstacles(k)
