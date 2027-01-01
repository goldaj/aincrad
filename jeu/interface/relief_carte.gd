extends Node2D
## Relief de rue dérivé du même sol que la marche, borné à l'emprise du plan.
## Une translation du joueur dans les mêmes secteurs ne refait aucun maillage.
const Bloc=preload("res://plateau/bloc_secteur.gd")
const Encre=preload("res://interface/relief_carte.gdshader")
# Le point de vue du lac de Talpha ouvre un rectangle de cinq cases sur trois.
const MAX_SECTEURS=16
var flux:FileAccess
var actifs:={}
var lectures:=0
var plateau:=0
var dernier:=Rect2i()

func _init() -> void:
	show_behind_parent=true
	hide()

func _draw() -> void:
	# Le secteur d'extrémité peut finir avant le bord de l'écran.
	draw_rect(Rect2(-8192.,-8192.,16384.,16384.),Color("0a222d"))

func vider() -> void:
	hide()
	dernier=Rect2i()
	for tuile:MeshInstance2D in actifs.values():
		tuile.hide()
		tuile.queue_free()
	actifs.clear()
	flux=null

func _encre(d:Dictionary,coins:Array) -> ShaderMaterial:
	var mat:=ShaderMaterial.new()
	mat.shader=Encre
	mat.set_shader_parameter("rayon",float(d.rayon))
	mat.set_shader_parameter("plateau",plateau)
	if coins.is_empty(): return mat
	# Quatre demi-plans, même trapèze ou rectangle que pour l'eau en 3D.
	var bords:=PackedVector3Array()
	var milieu:=Vector2.ZERO
	for q:Array in coins: milieu+=Vector2(q[0],q[1])*.25
	for i in 4:
		var a:=Vector2(coins[i][0],coins[i][1])
		var b:Array=coins[(i+1)%4]
		var normale:=(Vector2(b[0],b[1])-a).orthogonal().normalized()
		if normale.dot(milieu-a)<0.: normale=-normale
		bords.append(Vector3(normale.x,normale.y,-normale.dot(a)))
	mat.set_shader_parameter("bords",bords)
	mat.set_shader_parameter("niveau",float(d.niveau_eau))
	mat.set_shader_parameter("nappe",true)
	return mat

func _ajouter(cle:int,d:Dictionary) -> bool:
	var a:=Bloc.lire(flux,d.secteurs[str(cle)],false)
	var eau:Array=d.get("nappes",{}).get(str(cle),[])
	if a.is_empty() or (not eau.is_empty() and eau.size()!=4): return false
	var sol:PackedVector3Array=a[Mesh.ARRAY_VERTEX]
	# Conserver l'indexation et les flottants XYZ. Le masque (deux valeurs par
	# sommet) fournit l'attribut VERTEX, le shader retrouve XYZ par VERTEX_ID.
	# Évite une boucle de projection sur plusieurs centaines de milliers de points.
	var lignes:=ceili(sol.size()/256.)
	var source:=sol.to_byte_array()
	source.resize(lignes*256*12)
	var image:=Image.create_from_data(256,lignes,false,Image.FORMAT_RGBF,source)
	var mat:=_encre(d,eau)
	mat.set_shader_parameter("sommets",ImageTexture.create_from_image(image))
	a[Mesh.ARRAY_VERTEX]=a[Mesh.ARRAY_TEX_UV]
	a[Mesh.ARRAY_TEX_UV]=null
	var forme:=ArrayMesh.new()
	forme.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)
	# Le masquage hors champ utilise la case en mètres, jamais les UV.
	var n:=int(d.cote)
	var cote:=float(d.taille)
	var pos:=Vector2(cle%n,floori(float(cle)/n))*cote-Vector2.ONE*(n*cote*.5)
	forme.custom_aabb=AABB(Vector3(pos.x,pos.y,-1.),Vector3(cote,cote,2.))
	var tuile:=MeshInstance2D.new()
	tuile.mesh=forme
	tuile.material=mat
	add_child(tuile)
	actifs[cle]=tuile
	lectures+=1
	return true

func afficher(d:Dictionary,site:String,rang:int,centre:Vector2,taille:Vector2,pas:float,sous:bool) -> bool:
	if pas<=0. or pas>2. or sous or not d.has("secteurs"):
		if flux: vider()
		return false
	var n:=int(d.cote)
	var cote:=float(d.taille)
	var origine:=Vector2.ONE*(cote*n*.5)
	var demi:=taille*(pas*.5)
	var fin:=Vector2i(n,n)
	var a:=Vector2i(((centre+origine-demi)/cote).floor()).clamp(Vector2i.ZERO,fin)
	var b:=(Vector2i(((centre+origine+demi)/cote).floor())+Vector2i.ONE).clamp(Vector2i.ZERO,fin)
	var limites:=Rect2i(a,b-a)
	if not limites.has_area() or limites.get_area()>MAX_SECTEURS:
		if flux: vider()
		return false
	position=taille*.5-centre/pas
	scale=Vector2.ONE/pas
	if dernier==limites: return visible
	if not flux:
		plateau=rang
		# Les anciens disques à secteurs précèdent la convention P007, P008…
		var signature:String={5:"KR5N",6:"ST6N"}.get(rang,"P%03d"%rang)
		flux=Bloc.ouvrir(site.to_lower(),signature,d,d.rayon)
		if not flux: return false
	var vus:={}
	for j in range(a.y,b.y):
		for i in range(a.x,b.x):
			var cle:=i+n*j
			if not d.secteurs.has(str(cle)): continue
			vus[cle]=true
			if not actifs.has(cle) and not _ajouter(cle,d):
				vider()
				return false
	for cle:int in actifs.keys():
		if vus.has(cle): continue
		var tuile:MeshInstance2D=actifs[cle]
		tuile.hide()
		tuile.queue_free()
		actifs.erase(cle)
	dernier=limites
	visible=not actifs.is_empty()
	return visible
