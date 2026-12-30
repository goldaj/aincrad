extends RefCounted
## Les arbres du plateau restent à leur place lorsqu’on regarde la rue depuis un étage.
## Même semis, matrices et feuillage. Aucun second secteur ni corps de collision.
const Lecture=preload("res://plateau/flore_lecture.gd")
const FEUILLES=preload("res://plateau/arbres_logis.gdshader")

static func sol(p:Node3D,mat:ShaderMaterial,origine:Vector3) -> void:
	var masque:Texture2D
	var regions:Texture2D
	if p.monde!=null:
		masque=p.monde.plateau.parvis
		regions=p.monde.plateau.masque
	else:
		# Le contrôle de pièce isolée ne charge pas le plateau.
		var buffer:=FileAccess.get_file_as_bytes("res://monde/parvis.bin").decompress(3840*2816,FileAccess.COMPRESSION_DEFLATE)
		if buffer.size()!=3840*2816:
			push_error("Aucune emprise de rue")
			return
		var image:=Image.create_from_data(3840,2816,false,Image.FORMAT_R8,buffer)
		image.generate_mipmaps()
		masque=ImageTexture.create_from_image(image)
		if DisplayServer.get_name()!="headless":
			var zone:=FileAccess.get_file_as_bytes("res://monde/plateau_sol_rgba.bin").decompress(4096*4096*4,FileAccess.COMPRESSION_DEFLATE)
			if zone.size()!=4096*4096*4:
				push_error("Aucune voirie")
				return
			image=Image.create_from_data(4096,4096,false,Image.FORMAT_RGBA8,zone)
			image.generate_mipmaps()
			regions=ImageTexture.create_from_image(image)
	mat.set_shader_parameter("regions",regions)
	mat.set_shader_parameter("parvis",masque)
	mat.set_shader_parameter("ville",true)
	mat.set_shader_parameter("entree_rue",Vector2(origine.x,origine.z))

static func _modeles_sans_plateau(par_banque:Dictionary) -> Dictionary:
	var modeles:={}
	for famille:String in par_banque:
		var scene:PackedScene=load("res://art/flore_"+famille+".glb")
		if scene==null: continue
		var etat:=scene.get_state()
		for i in etat.get_node_count():
			var nom:=String(etat.get_node_name(i)).trim_prefix("Modele_")
			if not par_banque[famille].has(nom): continue
			for j in etat.get_node_property_count(i):
				if etat.get_node_property_name(i,j)==&"mesh":
					modeles[nom]=etat.get_node_property_value(i,j)
					break
	return modeles

static func _lire(p:Node3D,rue:Vector3,r:float) -> Dictionary:
	var info:Dictionary
	var table:Lecture
	if p.monde!=null:
		info=p.monde.plateau.flore.info
		table=p.monde.plateau.flore.table
	else:
		info=JSON.parse_string(FileAccess.get_file_as_string("res://monde/flore.json"))
		table=Lecture.new()
		if not table.ouvrir(info):
			push_error(table.erreur)
			return {}
	var lecture:Lecture=table.lot()
	for x in range(floori((rue.x-r)/Lecture.PAS),floori((rue.x+r)/Lecture.PAS)+1):
		for z in range(floori((rue.z-r)/Lecture.PAS),floori((rue.z+r)/Lecture.PAS)+1):
			if table.adresse(x,z,0):lecture.ajouter(Vector3i(x,0,z),1,false)
	if lecture.lots.is_empty():return {}
	lecture.lire()
	if not lecture.erreur.is_empty():
		push_error(lecture.erreur)
		return {}
	var arbres:={}
	var variantes:={}
	for v:Dictionary in info.get("variantes",[]):
		variantes[Vector3i(roundi(v.x*100.),v.parent,roundi(v.z*100.))]=v.nom
	for bloc:Array in lecture.reponse:
		for genre:int in bloc[1]:
			var lignes:PackedFloat32Array=bloc[1][genre]
			var famille:="bocage" if genre<6 else ("sylve" if genre<11 else ("rives" if genre<15 else "parcs"))
			for i in range(0,lignes.size(),16):
				var x:=lignes[i+3]
				var z:=lignes[i+11]
				var distance:=Vector2(x-rue.x,z-rue.z).length()
				if distance>r:continue
				var nom:String=variantes.get(Vector3i(roundi(x*100.),genre,roundi(z*100.)),info.noms[genre])
				nom+=("_Moyen" if distance<97. else "_Loin")
				if not arbres.has(famille): arbres[famille]={}
				if not arbres[famille].has(nom):arbres[famille][nom]=[]
				arbres[famille][nom].append(lignes.slice(i,i+16))
	return arbres

static func monter(p:Node3D,mat:ShaderMaterial,rue:Vector3,vers_piece:Transform3D,portee:float,mats:Dictionary) -> void:
	sol(p,mat,rue)
	var arbres:=_lire(p,rue,portee)
	if arbres.is_empty():return
	var modeles:Dictionary=p.monde.plateau.flore.modeles if p.monde!=null else _modeles_sans_plateau(arbres)
	var feuillage:=ShaderMaterial.new()
	feuillage.shader=FEUILLES
	feuillage.set_shader_parameter("frondaison",preload("res://art/feuillage.png"))
	feuillage.set_shader_parameter("branches",preload("res://art/ramures.png"))
	feuillage.set_shader_parameter("origine_piece",p.salle.position)
	mats.futaie=feuillage
	var ombres:=PackedVector4Array()
	for famille:String in arbres:
		for nom:String in arbres[famille]:
			if not modeles.has(nom):
				push_error("Arbre du 001 absent · "+nom)
				continue
			var poses:Array=arbres[famille][nom]
			var mm:=MultiMesh.new()
			mm.transform_format=MultiMesh.TRANSFORM_3D
			mm.use_custom_data=true
			mm.mesh=modeles[nom]
			mm.instance_count=poses.size()
			for i in poses.size():
				var l:PackedFloat32Array=poses[i]
				var t:=Transform3D(Vector3(l[0],l[4],l[8]),Vector3(l[1],l[5],l[9]),Vector3(l[2],l[6],l[10]),Vector3(l[3],l[7],l[11]))
				# Le terrain vu depuis la fenêtre reprend la rue sur le plan tangent au seuil.
				t.origin.y=rue.y-.052
				var geste:=vers_piece*t
				mm.set_instance_transform(i,geste)
				mm.set_instance_custom_data(i,Color(l[12],l[13],l[14],l[15]))
				if geste.origin.length()<92. and ombres.size()<16:
					ombres.append(Vector4(geste.origin.x,geste.origin.z,l[15],t.basis.x.length()))
			var pied:=MultiMeshInstance3D.new()
			pied.name=nom
			pied.multimesh=mm
			pied.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			pied.material_override=feuillage
			p.salle.add_child(pied)
	mat.set_shader_parameter("bosquets",ombres.size())
	ombres.resize(16)
	mat.set_shader_parameter("houppiers",ombres)
