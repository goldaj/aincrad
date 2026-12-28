extends RefCounted

## Le plan du hameau se raccorde exactement aux intervalles de 10 m de l'atlas.
## Même diagonale pour le maillage, la carte physique et la plantation.
const SEGMENTS := 64
const Portees = preload("res://rendu/portees.gd")
var pas: float
var demi: int
var grille: int
var niveaux: PackedFloat32Array
var texture: Texture2D

func charger(profil: Dictionary) -> void:
	pas=profil.pas
	demi=profil.demi
	grille=roundi(demi*2./pas)+1
	var donnees:=FileAccess.get_file_as_bytes("res://monde/terroir.bin")
	assert(donnees.size()==grille*grille*4 and (grille-1)%SEGMENTS==0)
	niveaux=donnees.to_float32_array()
	texture=ImageTexture.create_from_image(Image.create_from_data(grille,grille,false,Image.FORMAT_RF,donnees))

static func hauteur(p: Vector3, valeurs: PackedFloat32Array, largeur: int, rayon: int, intervalle: float) -> float:
	var u := clampf((p.x+rayon)/intervalle,0.,largeur-1.)
	var v := clampf((p.z+rayon)/intervalle,0.,largeur-1.)
	var x := mini(int(u),largeur-2)
	var z := mini(int(v),largeur-2)
	var i := z*largeur+x
	var a := u-x
	var b := v-z
	if a+b <= 1.0:
		return valeurs[i]+a*(valeurs[i+1]-valeurs[i])+b*(valeurs[i+largeur]-valeurs[i])
	return valeurs[i+largeur+1]+(valeurs[i+largeur]-valeurs[i+largeur+1])*(1.0-a)+(valeurs[i+1]-valeurs[i+largeur+1])*(1.0-b)

var patchs: Array[MeshInstance3D]=[]
var variantes: Array[ArrayMesh]=[]
var qualite := 2
var repere := Vector3.INF

func _modele(facteur: int) -> ArrayMesh:
	# La géométrie régulière est partagée par tous les carrés de vingt mètres.
	# Conserver un sommet tous les 31,25 cm sur tous les bords, y compris au loin.
	var cote:=SEGMENTS+1
	var points:=PackedVector3Array()
	var identifiants:=PackedVector2Array()
	var faces:=PackedInt32Array()
	identifiants.resize(cote*cote)
	identifiants.fill(Vector2.ONE)
	for z in cote:
		for x in cote:
			points.append(Vector3(x*pas,0.,z*pas))
	for z in range(0,SEGMENTS,facteur):
		for x in range(0,SEGMENTS,facteur):
			var i:=z*cote+x
			var suivant:=i+facteur
			var bas:=i+facteur*cote
			if facteur==1 or (x>0 and z>0 and x+facteur<SEGMENTS and z+facteur<SEGMENTS):
				faces.append_array(PackedInt32Array([i,suivant,bas,bas,suivant,bas+facteur]))
				continue
			# Éventail sur le bord, sans fissure lors d'un changement de densité.
			var centre:=i+floori(facteur*.5)*(cote+1)
			var tour:=PackedInt32Array()
			for k in range(facteur if z==0 else 1): tour.append(i+k)
			for k in range(facteur if x+facteur==SEGMENTS else 1): tour.append(suivant+k*cote)
			for k in range(facteur if z+facteur==SEGMENTS else 1): tour.append(bas+facteur-k)
			for k in range(facteur if x==0 else 1): tour.append(bas-k*cote)
			for j in tour.size():
				faces.append_array(PackedInt32Array([tour[j],tour[(j+1)%tour.size()],centre]))
	var arrays:=[]
	arrays.resize(Mesh.ARRAY_MAX)
	arrays[Mesh.ARRAY_VERTEX]=points
	arrays[Mesh.ARRAY_TEX_UV2]=identifiants
	arrays[Mesh.ARRAY_INDEX]=faces
	var terrain:=ArrayMesh.new()
	terrain.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,arrays)
	return terrain

var plein_detail:=.0

func portee(metres: float) -> void:
	plein_detail=metres
	repere=Vector3.INF

func ajuster(position: Vector3, profil: int) -> void:
	if plein_detail==Portees.SANS_LIMITE:
		# Une seule mise en place, quelle que soit la distance du vol.
		if not repere.is_finite():
			for carre in patchs: carre.mesh=variantes[0]
			repere=position
		return
	if qualite==profil and repere.distance_squared_to(position)<16.:
		return
	repere=position
	qualite=profil
	var detail:float=[25.,31.,46.,74.,129.][profil]
	var moyen:float=[49.,66.,92.,128.,269.][profil]
	if plein_detail>0.:
		# 14,15 m de demi-diagonale et jusqu’à 4 m avant actualisation.
		detail=maxf(detail,plein_detail+19.)
		moyen=maxf(moyen,detail+32.)
	for carre in patchs:
		var d:=position.distance_squared_to(carre.position+Vector3(10.,3.,10.))
		var modele:=variantes[0 if d<detail*detail else 1 if d<moyen*moyen else 2]
		if carre.mesh!=modele:
			carre.mesh=modele

func carreaux(parent: Node3D, matiere: ShaderMaterial, atlas: PackedFloat32Array, n: int, maille: int, lots: Array) -> void:
	repere=Vector3.INF
	if variantes.is_empty():
		for facteur in [1,2,4]: variantes.append(_modele(facteur))
	var largeur:=pas*SEGMENTS
	var pas_carte:=roundi(largeur/maille)
	var depart:=floori((n-1)*.5-demi/float(maille))
	var nombre:=roundi((grille-1)/float(SEGMENTS))
	matiere.set_shader_parameter("terroir",texture)
	matiere.set_shader_parameter("intervalle",pas)
	for z in nombre:
		for x in nombre:
			var bas:=INF
			var haut:=-INF
			for i in pas_carte+1:
				for j in pas_carte+1:
					var v:=atlas[(depart+z*pas_carte+i)*n+depart+x*pas_carte+j]
					bas=minf(bas,v)
					haut=maxf(haut,v)
			var carre:=MeshInstance3D.new()
			carre.mesh=variantes[0]
			carre.position=Vector3(x*largeur-demi,0.,z*largeur-demi)
			# L'écart maximal de 1,125 m est testé lors de la préparation.
			carre.custom_aabb=AABB(Vector3(0.,bas-1.13,0.),Vector3(largeur,haut-bas+2.26,largeur))
			carre.material_override=matiere
			carre.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			parent.add_child(carre)
			lots.append(carre)
			patchs.append(carre)

func appui(corps: StaticBody3D) -> void:
	# La grille RF conserve les hauteurs signées. L’échelle de la forme
	# s’applique aux trois axes, convertir les mètres verticaux en cellules.
	var image:=Image.create_from_data(grille,grille,false,Image.FORMAT_RF,niveaux.to_byte_array())
	var forme:=HeightMapShape3D.new()
	forme.update_map_data_from_image(image,0.,1./pas)
	var volume:=CollisionShape3D.new()
	volume.shape=forme
	volume.scale=Vector3.ONE*pas
	corps.add_child(volume)

static func collision(corps: StaticBody3D, valeurs: PackedFloat32Array, n: int, pas_sol: float,
		x0: int,z0: int,x1: int,z1: int) -> void:
	var taille:=x1-x0+1
	var profondeur:=z1-z0+1
	var brut:=PackedFloat32Array()
	for z in range(z0,z1+1):
		brut.append_array(valeurs.slice(z*n+x0,z*n+x1+1))
	for i in brut.size():
		brut[i]/=pas_sol
	var forme:=HeightMapShape3D.new()
	forme.map_width=taille
	forme.map_depth=profondeur
	forme.map_data=brut
	var volume:=CollisionShape3D.new()
	volume.shape=forme
	volume.position=Vector3((x0+x1-n+1)*.5,0.,(z0+z1-n+1)*.5)*pas_sol
	volume.scale=Vector3.ONE*pas_sol
	corps.add_child(volume)

func marches(corps: StaticBody3D, atlas: PackedFloat32Array, n: int, maille: float) -> void:
	# Quatre bandes jointives, sans deuxième sol caché sous la grille proche.
	var fin:=n-1
	var a:=roundi(fin*.5-demi/maille)
	var b:=fin-a
	collision(corps,atlas,n,maille,0,0,fin,a)
	collision(corps,atlas,n,maille,0,b,fin,fin)
	collision(corps,atlas,n,maille,0,a,a,b)
	collision(corps,atlas,n,maille,b,a,fin,b)
	collision(corps,niveaux,grille,pas,0,0,grille-1,grille-1)
