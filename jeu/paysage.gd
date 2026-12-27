extends Node3D
## Le même terrain sert aux deux yeux, à la marche, à la carte et à la caméra.

const Panorama = preload("res://rendu/panorama.gd")
var foyer := preload("res://rendu/foyer.gd").new()
var frondaison := preload("res://rendu/frondaison.gd").new()
var atelier := preload("res://rendu/atelier.gd").new()
const HAMEAU = [preload("res://art/hameau.glb"),preload("res://art/accessoires.glb"),
	preload("res://art/modeles.glb"),preload("res://art/herbier.glb"),preload("res://art/horizons.glb")]
const Matieres = preload("res://rendu/matieres.gd")
const Terroir = preload("res://rendu/terroir.gd")
var terroir:=Terroir.new()
const Prairie = preload("res://rendu/prairie.gd")
const Herbier = preload("res://rendu/herbier.gd")
const PLANTES = ["Herbe","BotaFleurDesChampsLoin","Ble","Culture"]
const TUILE = 32
const CHAMP = 32.0
const BOIS = 40.0
const ESSENCES = ["Chene","Hetre","Pommier","Erable","Charme","Taillis"]
const HAUTEURS_CIMES = [2.525,2.887,2.061,2.458,2.91,2.51]
const RAYON_SOLIDE = 335

var donnees: Dictionary
var ambiance := Panorama.new()
var enduit := ShaderMaterial.new()
var feuilles := ShaderMaterial.new()
var terre := ShaderMaterial.new()
var arbres: Array
var herbier := Herbier.new()
var semis: Array[MultiMeshInstance3D] = []
var foret: Array[MultiMeshInstance3D] = []
var talus: Array[MultiMeshInstance3D] = []
var relief: Array[MeshInstance3D] = []
var modeles := {}
var statistiques := {}
var niveaux := PackedFloat32Array()
var prairie := Prairie.new()
var masque_gpu: Texture2D
var ornieres: Texture2D
var masque: Image
var grille: int
var pas: int
var demi: int
var largeur: float
var taille: int
var rayon: float
var debut_ms: int
var nombre_instances := 0

func _json(nom: String) -> Variant:
	return JSON.parse_string(FileAccess.get_file_as_string("res://monde/"+nom+".json"))

func construire() -> void:
	debut_ms = Time.get_ticks_msec()
	donnees = _json("quartier")
	pas = donnees.pas
	demi = donnees.demi
	grille = int(demi*2.0/pas)+1
	largeur = donnees.etendue
	taille = donnees.masque
	rayon = donnees.rayon
	niveaux = FileAccess.get_file_as_bytes("res://monde/relief.bin").to_float32_array()
	assert(niveaux.size()==grille*grille)
	terroir.charger(donnees.terroir)
	add_child(ambiance)
	ambiance.construire(donnees,_json("lanternes"))
	statistiques["lanternes"] = ambiance.lanternes.size()
	_matieres()
	_marque("matieres")
	_charger_village()
	if RenderingServer.get_current_rendering_method()=="forward_plus" and DisplayServer.get_name()!="headless":
		get_viewport().use_occlusion_culling=true
		_masquer()
	add_child(atelier)
	atelier.disposer(modeles,_json("pieces"))
	for m in [atelier.massif,atelier.suspensions]: m.set_shader_parameter("bruit",ambiance.bruit)
	statistiques["pieces"]=atelier.compte
	ambiance.hauteurs(modeles,_json("balcons"))
	add_child(frondaison)
	frondaison.assembler(modeles,atelier,ambiance)
	herbier.importer(modeles,ambiance.bruit,terre)
	statistiques["herbier"]=herbier.noms.size()
	add_child(prairie)
	prairie.initialiser(masque_gpu,niveaux,grille,pas,largeur,modeles,donnees.parcelles,ornieres,terroir)
	enduit.set_shader_parameter("terroir",terroir.texture)
	enduit.set_shader_parameter("intervalle",terroir.pas)
	enduit.set_shader_parameter("hauteurs",prairie.hauteurs)
	enduit.set_shader_parameter("pas",pas)
	_marque("batis")
	_sol()
	_marque("relief")
	_collisions()
	_marque("obstacles")
	_bois()
	_marque("bois")
	_herbages()
	_marque("semis")
	# Limiter la voxelisation au relief et au bâti. Les petites pièces, l'eau et
	# les végétaux animés gardent leurs propres ombres et leur éclairage direct.
	for objet in find_children("*","GeometryInstance3D",true,false):
		if objet is MultiMeshInstance3D or objet.name.begins_with("Fleurs_") or ambiance.is_ancestor_of(objet):
			objet.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	statistiques["lots"] = foret.size()+semis.size()+talus.size()
	statistiques["instances"] = nombre_instances

func _marque(id: String) -> void:
	var maintenant := Time.get_ticks_msec()
	statistiques[id+"_ms"] = maintenant-debut_ms
	debut_ms = maintenant

func _matieres() -> void:
	var brut := FileAccess.get_file_as_bytes("res://monde/sol.bin")
	var tampon := brut.decompress(taille*taille*4, FileAccess.COMPRESSION_DEFLATE)
	assert(tampon.size()==taille*taille*4)
	masque = Image.create_from_data(taille,taille,false,Image.FORMAT_RGBA8,tampon)
	masque.generate_mipmaps()
	enduit.shader = preload("res://rendu/enduit.gdshader")
	enduit.set_shader_parameter("bruit",ambiance.bruit)
	enduit.set_shader_parameter("vitrines",preload("res://art/vitrines.png"))
	_feuillage(false)
	terre.shader = preload("res://rendu/sol.gdshader")
	statistiques["matieres_octets"] = Matieres.monter([terre,enduit,ambiance.lointain])
	terre.set_shader_parameter("bruit",ambiance.bruit)
	masque_gpu=ImageTexture.create_from_image(masque)
	terre.set_shader_parameter("masque",masque_gpu)
	var marques:=FileAccess.get_file_as_bytes("res://monde/passage.bin")
	var traces:=Image.create_from_data(taille,taille,false,Image.FORMAT_RG8,marques.decompress(taille*taille*2,FileAccess.COMPRESSION_DEFLATE))
	traces.generate_mipmaps()
	ornieres=ImageTexture.create_from_image(traces)
	terre.set_shader_parameter("passage",ornieres)
	terre.set_shader_parameter("etendue",largeur)

# Des boîtes plus petites que les murs laissent les avant-toits, les seuils
# et les ouvertures visibles. Les deux vues OpenXR évitent ce calcul CPU.
func _masquer() -> void:
	for batiment in donnees.batis:
		var plan:Array=batiment.plan
		var taille:=Vector3(float(plan[2])-1.354,float(batiment.egout)-.241,
			float(plan[3])-2.*float(batiment.get("retrait",.68))-.114)
		var volume:=BoxOccluder3D.new()
		volume.size=taille
		var bloc:=OccluderInstance3D.new()
		bloc.occluder=volume
		bloc.name="Masque_"+str(batiment.id)
		bloc.position=Vector3(plan[0],float(batiment.sol)+taille.y*.5+.09,plan[1])
		bloc.rotation.y=-float(plan[4])
		add_child(bloc)

func _charger_village() -> void:
	var village := Node3D.new()
	village.name = "Village"
	for scene in HAMEAU:
		village.add_child(scene.instantiate())
	var batiments := 0
	for element in village.find_children("*","MeshInstance3D",true,false):
		var nom := str(element.name)
		var prototype := nom.begins_with("Modele_")
		# Les variantes MultiMesh ont besoin du matériau sur le maillage. Les
		# façades conservent les surfaces importées, partagées entre instances.
		var m: Mesh = element.mesh.duplicate() if prototype else element.mesh
		for i in m.get_surface_count():
			var original: Material = m.surface_get_material(i)
			var mat := feuilles if original and original.resource_name == "Dentelles" else enduit
			if prototype:
				m.surface_set_material(i,mat)
			else:
				element.set_surface_override_material(i,mat)
		if prototype:
			modeles[nom.trim_prefix("Modele_")] = m
			element.free()
		else:
			if nom.begins_with("Maison_"):
				batiments += 1
			if nom.begins_with("Fleurs_"):
				element.visibility_range_end = 107.0
				element.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			if nom.begins_with("Patine_"):
				element.visibility_range_end = 69.0
				element.visibility_range_end_margin = 8.0
			if nom=="Atre":
				element.add_child(foyer)
				foyer.installer(ambiance.bruit)
			if nom.begins_with("Porche_"):
				element.visibility_range_end = 198.0
				element.visibility_range_end_margin = 9.0
			if nom.begins_with("Seuil_"):
				element.visibility_range_end = 166.0
			element.lod_bias = 3.2 if nom == "Bassin" else 1.53
	statistiques["maisons"] = batiments
	statistiques["modeles"] = modeles.size()
	add_child(village)

func altitude(p: Vector3) -> float:
	if maxf(absf(p.x),absf(p.z))<=terroir.demi:
		return Terroir.hauteur(p,terroir.niveaux,terroir.grille,terroir.demi,terroir.pas)
	return Terroir.hauteur(p,niveaux,grille,demi,pas)

func surface(p: Vector3) -> Color:
	var i := clampi(int((p.x/largeur+.5)*taille),0,taille-1)
	var j := clampi(int((p.z/largeur+.5)*taille),0,taille-1)
	return masque.get_pixel(i,j)

func _sol() -> void:
	var indices := PackedInt32Array()
	var cote := TUILE+1
	for z in TUILE:
		for x in TUILE:
			var i := z*cote+x
			indices.append_array(PackedInt32Array([i,i+1,i+cote,i+cote,i+1,i+cote+1]))
	var normals := PackedVector3Array()
	normals.resize(grille*grille)
	for z in grille:
		for x in grille:
			var i := z*grille+x
			var dx := niveaux[i-1 if x>0 else i]-niveaux[i+1 if x<grille-1 else i]
			var dz := niveaux[i-grille if z>0 else i]-niveaux[i+grille if z<grille-1 else i]
			normals[i] = Vector3(dx,pas*2.0,dz).normalized()
	var lot := Node3D.new()
	lot.name = "Terrain"
	add_child(lot)
	for z in range(0,grille-1,TUILE):
		for x in range(0,grille-1,TUILE):
			var sommets := PackedVector3Array()
			var normales := PackedVector3Array()
			sommets.resize(cote*cote)
			normales.resize(cote*cote)
			for j in cote:
				for k in cote:
					var i := (j+z)*grille+x+k
					sommets[j*cote+k] = Vector3((x+k)*pas-demi,niveaux[i],(z+j)*pas-demi)
					normales[j*cote+k] = normals[i]
			var arrays := []
			arrays.resize(Mesh.ARRAY_MAX)
			arrays[Mesh.ARRAY_VERTEX] = sommets
			arrays[Mesh.ARRAY_NORMAL] = normales
			var select:=indices
			var x0:=x*pas-demi
			var z0:=z*pas-demi
			if maxi(x0,z0)<terroir.demi and mini(x0,z0)+TUILE*pas > -terroir.demi:
				select=PackedInt32Array()
				for j in TUILE:
					for k in TUILE:
						var u:=x0+k*pas
						var v:=z0+j*pas
						if u>=-terroir.demi and u<terroir.demi and v>=-terroir.demi and v<terroir.demi:
							continue
						var debut:=(j*TUILE+k)*6
						select.append_array(indices.slice(debut,debut+6))
			arrays[Mesh.ARRAY_INDEX] = select
			var m := ArrayMesh.new()
			m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES, arrays)
			var dalle := MeshInstance3D.new()
			dalle.mesh = m
			dalle.material_override = terre
			dalle.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			lot.add_child(dalle)
			relief.append(dalle)
	terroir.carreaux(lot,terre,niveaux,grille,pas,relief)
	var corps := StaticBody3D.new()
	corps.name = "Marche"
	corps.collision_layer = 1
	corps.collision_mask = 0
	terroir.marches(corps,niveaux,grille,pas)
	add_child(corps)

func _forme(corps: StaticBody3D, p: Vector3, forme: Shape3D, angle := 0.0) -> void:
	var i := corps.create_shape_owner(corps)
	corps.shape_owner_add_shape(i,forme)
	corps.shape_owner_set_transform(i,Transform3D(Basis(Vector3.UP,-angle),p))

func _cylindre(corps: StaticBody3D,p: Vector3,r: float,h: float) -> void:
	var forme := CylinderShape3D.new()
	forme.radius = r
	forme.height = h
	_forme(corps,p,forme)

func _obstacle(nom: String) -> StaticBody3D:
	var corps := StaticBody3D.new()
	corps.name = nom
	corps.collision_layer = 2
	corps.collision_mask = 0
	add_child(corps)
	return corps

func _collisions() -> void:
	var batis := _obstacle("Bati")
	var marches := _obstacle("Perrons")
	marches.collision_layer = 4
	var table: Array = _json("obstacles")
	for q in table:
		var p := Vector3(q[1],q[2],q[3])
		if q.size() == 7:
			_cylindre(batis,p,q[5],q[6])
		else:
			var forme := BoxShape3D.new()
			forme.size = Vector3(q[5],q[6],q[7])
			_forme(marches if q[0].ends_with("-marche") else batis,p,forme,q[4])
	statistiques["obstacles"] = table.size()


func _lot(objet: String, positions: Array, cellule: Vector2i, largeur_lot: float, niveau: int) -> MultiMeshInstance3D:
	var donnees_lot := PackedFloat32Array()
	donnees_lot.resize(positions.size()*12)
	for i in positions.size():
		var tr: Transform3D = positions[i]
		var b := tr.basis
		var m := 12*i
		donnees_lot[m] = b.x.x
		donnees_lot[m+1] = b.y.x
		donnees_lot[m+2] = b.z.x
		donnees_lot[m+3] = tr.origin.x
		donnees_lot[m+4] = b.x.y
		donnees_lot[m+5] = b.y.y
		donnees_lot[m+6] = b.z.y
		donnees_lot[m+7] = tr.origin.y
		donnees_lot[m+8] = b.x.z
		donnees_lot[m+9] = b.y.z
		donnees_lot[m+10] = b.z.z
		donnees_lot[m+11] = tr.origin.z
	return _instances(objet,donnees_lot,cellule,largeur_lot,niveau)

func _instances(objet: String, tampon: PackedFloat32Array, cellule: Vector2i, largeur_lot: float, niveau: int) -> MultiMeshInstance3D:
	var mm := MultiMesh.new()
	mm.transform_format = MultiMesh.TRANSFORM_3D
	mm.mesh = modeles[objet]
	mm.instance_count = floori(tampon.size()/12.0)
	mm.buffer = tampon
	nombre_instances += mm.instance_count
	var m := MultiMeshInstance3D.new()
	m.multimesh = mm
	# Calcul natif des bornes à partir des transformations. On ajoute le débattement
	# des feuilles au vent. La forêt rassemble ensuite tous ses niveaux dans une boîte commune.
	m.extra_cull_margin = .79 if largeur_lot == BOIS else .31
	m.name = "%s_%d_%d_%d" % [objet,cellule.x,cellule.y,niveau]
	m.set_meta("niveau",niveau)
	m.set_meta("plante",objet)
	m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(m)
	return m

func _bois() -> void:
	var cases := {}
	var corps := {}
	arbres = _json("arbres")
	var solides := 0
	for arbre in arbres:
		var p := Vector3(arbre[0],arbre[5],arbre[1])
		var r: float = arbre[2]
		var variete: int = arbre[3]
		var pomme: bool = arbre[4] != 0
		var cle := Vector2i(floori(p.x/BOIS),floori(p.z/BOIS))
		if not cases.has(cle):
			var tiroirs := []
			for _i in ESSENCES.size()+1:
				tiroirs.append([])
			cases[cle] = tiroirs
		var jeune := variete>=256
		var famille: int = 2 if pomme else 5 if jeune else [0,1,3,4][variete%4]
		var hauteur := (.947+.0133*(variete%13)+.169*sin(p.x*3.153+p.z*1.217))*r
		var large := r*(.916+.187*cos(p.x*.357-p.z*.173))
		var angle := variete*2.39996323+.26*sin(p.x*2.48+p.z*.411)
		if pomme:
			hauteur = r*.943
			large = r
			angle = variete*.3941
		var tour := Basis(Vector3.UP,angle)
		var t := Transform3D(tour.scaled_local(Vector3(r,hauteur,large)),p)
		cases[cle][famille].append(t)
		frondaison.planter(ESSENCES[famille],t)
		# La cime distante suit la hauteur de chaque essence et la même orientation.
		t.basis.y *= float(HAUTEURS_CIMES[famille])/2.591
		cases[cle][ESSENCES.size()].append(t)
		if p.length() < RAYON_SOLIDE:
			if not corps.has(cle):
				corps[cle] = _obstacle("Bosquet_%s_%s"%[cle.x,cle.y])
			var h := minf(6.1, hauteur*float(HAUTEURS_CIMES[famille])*.872)
			_cylindre(corps[cle],p+Vector3.UP*(h*.5-.093),maxf(.095,r*.053) if jeune else maxf(.19,.102*r),h)
			solides += 1
	for cle: Vector2i in cases:
		var groupes: Array = cases[cle]
		# La caméra volante doit voir les cimes à toute altitude. Les différents dessins
		# partagent le même centre pour se relayer sans trou aux changements de portée.
		var debut := foret.size()
		for i in ESSENCES.size():
			if groupes[i].size() > 0:
				foret.append(_lot(ESSENCES[i],groupes[i],cle,BOIS,0))
		foret.append(_lot("Bois",groupes[ESSENCES.size()],cle,BOIS,1))
		foret.append(_lot("Loin",groupes[ESSENCES.size()],cle,BOIS,2))
		var bornes: AABB = foret[debut].multimesh.get_aabb()
		for i in range(debut+1,foret.size()):
			bornes=bornes.merge(foret[i].multimesh.get_aabb())
		for i in range(debut,foret.size()):
			foret[i].custom_aabb=bornes
	statistiques["arbres"] = arbres.size()
	statistiques["troncs"] = solides
	statistiques["replants"] = donnees.replants
	var cailloux: Array = _json("talus")
	var ensembles := {}
	for item in cailloux:
		var p := Vector3(item[0],item[5],item[1])
		var r: float = item[2]
		var type: int = item[4]
		if type==0: r*=1.178
		var cle := Vector3i(floori(p.x/CHAMP),type,floori(p.z/CHAMP))
		var b: Basis=Basis(Vector3.UP,item[3])*herbier.inclinaisons[type]
		if type==42 or type==43:
			var d:=.128
			var pente:=Vector3(altitude(p-Vector3.RIGHT*d)-altitude(p+Vector3.RIGHT*d),
				2.*d,altitude(p-Vector3.BACK*d)-altitude(p+Vector3.BACK*d)).normalized()
			b=Basis(Quaternion(Vector3.UP,pente))*b
			if type==42:
				b=b*Basis.from_scale(Vector3(1.,.876+.316*cos(p.z*17.61),.907+.304*sin(p.x*19.711)))
		var t := Transform3D(b.scaled(Vector3.ONE*r),p)
		if type==0 or (type>=7 and type<=41):
			var famille:=0 if type==0 else 2 if type<=10 else 3 if type<=16 else 4 if type<=22 else 5 if type<=30 else 6
			var pousse:=Basis(Vector3.UP,item[3]).scaled(Vector3.ONE*r)
			frondaison.semer(famille,Transform3D(pousse,p))
		if not ensembles.has(cle):
			ensembles[cle] = []
		ensembles[cle].append(t)
		if type>=1 and type<=6 and r > .635:
			var groupe := Vector2i(floori(p.x/BOIS),floori(p.z/BOIS))
			if not corps.has(groupe):
				corps[groupe] = _obstacle("Talus_%s_%s"%[groupe.x,groupe.y])
			var h: float=[0.,.61,.511,.57,.67,.734,.956][type]
			var rayon_roche: float=[0.,.87,.45,.516,.704,.82,.836][type]
			_cylindre(corps[groupe],p+Vector3.UP*h*.48*r,r*rayon_roche,r*h)
	for famille: Vector3i in ensembles:
		var cellule:=Vector2i(famille.x,famille.z)
		var type: int=famille.y
		var m:=_lot(herbier.noms[type],ensembles[famille],cellule,CHAMP,type)
		talus.append(m)
	statistiques["talus"] = cailloux.size()

func _herbages() -> void:
	var f := FileAccess.open("res://monde/semis.bin",FileAccess.READ)
	var fin := f.get_length()
	var plantes := 0
	while f.get_position()<fin:
		var cle := Vector2i(f.get_buffer(2).decode_s16(0),f.get_buffer(2).decode_s16(0))
		var espece := f.get_32()
		var n := f.get_32()
		var brut := f.get_buffer(n*20).to_float32_array()
		var tampon := PackedFloat32Array()
		tampon.resize(n*12)
		for j in n:
			var k := j*5
			var h := j*12
			var a := brut[k+3]
			var s := brut[k+4]
			var v := s*sin(a)
			var u := s*cos(a)
			tampon[h] = u
			tampon[h+2] = v
			tampon[h+3] = brut[k]
			tampon[h+5] = s
			tampon[h+7] = brut[k+1]
			tampon[h+8] = -v
			tampon[h+10] = u
			tampon[h+11] = brut[k+2]
			if espece==1:
				frondaison.semer(1,Transform3D(Basis(Vector3.UP,a).scaled(Vector3.ONE*s),Vector3(brut[k],brut[k+1],brut[k+2])))
		var semence:=_instances(PLANTES[espece],tampon,cle,8.0 if espece==3 else CHAMP,espece)
		semis.append(semence)
		if espece==3:
			var rosette:=_instances("Rosette",tampon,cle,8.0,4)
			var bornes := semence.multimesh.get_aabb().merge(rosette.multimesh.get_aabb())
			semence.custom_aabb=bornes
			rosette.custom_aabb=bornes
			semis.append(rosette)
			var commun: AABB=semis[-2].multimesh.get_aabb().merge(semis[-1].multimesh.get_aabb())
			semis[-1].custom_aabb=commun
			semis[-2].custom_aabb=commun
		plantes += n
	f.close()
	statistiques["touffes"] = plantes

func _feuillage(fin: bool) -> void:
	var variante := preload("res://rendu/vegetation_fine.gdshader") if fin else preload("res://rendu/vegetation.gdshader")
	if feuilles.shader == variante:
		return
	feuilles.shader = variante
	feuilles.set_shader_parameter("botanique",preload("res://art/botanique.png"))
	feuilles.set_shader_parameter("feuillage",preload("res://art/feuillage.png"))
	feuilles.set_shader_parameter("ramures",preload("res://art/ramures.png"))
	feuilles.set_shader_parameter("campagne",preload("res://art/campagne.png"))

var profil_sol:=2

func _process(_dt: float) -> void:
	var cam:=get_viewport().get_camera_3d()
	if cam: terroir.ajuster(cam.global_position,profil_sol)

func regler(o: Dictionary) -> void:
	profil_sol=o.qualite
	_feuillage(o.vegetation >= 3)
	ambiance.regler(o)
	atelier.regler(o)
	frondaison.regler(o,feuilles,ambiance.futaie)
	foyer.regler(o)
	prairie.regler(o)
	herbier.regler(o,frondaison.BAS[o.vegetation])
	feuilles.set_shader_parameter("densite_ombre",[.0,.243,.418,.778,1.][o.ombres])
	feuilles.set_shader_parameter("prairie",Prairie.HERBE[o.vegetation])
	feuilles.set_shader_parameter("froment",Prairie.BLE[o.vegetation])
	for mat in [terre,enduit,ambiance.lointain]:
		mat.set_shader_parameter("qualite",o.qualite)
	enduit.set_shader_parameter("soir",o.soir)
	enduit.set_shader_parameter("vent",o.vent)
	feuilles.set_shader_parameter("vent",o.vent)
	feuilles.set_shader_parameter("soir",o.soir)
	terre.set_shader_parameter("soir",o.soir)
	for mat in [terre,enduit,feuilles]:
		mat.set_shader_parameter("limite",float(o.horizon))
		mat.set_shader_parameter("soleil",ambiance.soleil.global_basis.z)
	terre.set_shader_parameter("vent",o.vent)
	var q: int = o.vegetation
	var distances := [0.0,[48.0,54.0,67.0,97.0,165.0][q],[135.0,161.0,218.0,309.0,476.0][q],float(o.horizon)+71.0]
	for m in foret:
		var i: int = m.get_meta("niveau")
		var debut: float = distances[i]
		m.visible = debut < o.horizon+71.0
		m.visibility_range_begin = debut
		m.visibility_range_end = maxf(debut+1.0,minf(distances[i+1],o.horizon+71.0))
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON if ((i == 0 and o.ombres != 0) or (i == 1 and o.ombres>=3)) else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	for m in talus:
		var famille: int=m.get_meta("niveau")
		var roc:=famille>0 and famille<=6
		var buisson:=famille==0
		var fougere:=famille>=7 and famille<=10
		var d: float=[39.,45.,53.,66.,91.][q]
		if roc or buisson: d=[75.,93.,118.,152.,219.][q]
		elif fougere: d=[47.,59.,66.,87.,116.][q]
		m.lod_bias=[.37,.54,.79,1.12,1.76][q]
		m.visibility_range_end = minf(d,o.horizon+29.0)
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON if o.ombres>=2 and (roc or buisson or (o.ombres>=3 and fougere) or o.ombres>=4) else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	for m in semis:
		var i: int = m.get_meta("niveau")
		var champ := i >= 2
		var couverture := float([.18,.36,.63,.85,1.0][q])
		if champ:
			couverture = .776 if q==0 else .914 if q==1 else 1.0
		m.multimesh.visible_instance_count = ceili(m.multimesh.instance_count*couverture)
		m.visibility_range_end = minf([44.0,57.0,74.0,95.0,133.0][q] if not champ else 178.0,o.horizon+23.0)
		if i==3 or i==4:
			var details: float=[8.,12.,16.,31.,54.][q]
			if i==3: m.visibility_range_begin=details
			else: m.visibility_range_end=details
		m.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON if (champ and o.ombres >= 3) or (i==4 and o.ombres>=2) else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
