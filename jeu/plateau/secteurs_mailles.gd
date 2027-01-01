extends "res://plateau/secteurs_hauts.gd"
## Chaque bloc comprimé contient positions, masques, indices et normales.
## Les collisions conservent les mêmes triangles en mode sans affichage.

func _lire(cle:int) -> Dictionary:
	var fiche:Array=plan.secteurs.get(str(cle),[])
	if fiche.is_empty(): return {}
	flux.seek(int(fiche[0]))
	var bloc:=flux.get_buffer(int(fiche[1])).decompress(int(fiche[2]),FileAccess.COMPRESSION_DEFLATE)
	var n:=int(fiche[3])
	var fin:=20*n+int(fiche[4])*4
	if bloc.size()!=int(fiche[2]) or bloc.size()!=fin+12*n:
		push_error("Secteur illisible · "+plan.nom+" · "+str(cle))
		return {}
	var objet:=Node3D.new()
	objet.name="Dalles_%d"%cle
	salle.add_child(objet)
	var a:=[]
	a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX]=bloc.slice(0,12*n).to_vector3_array()
	a[Mesh.ARRAY_TEX_UV]=bloc.slice(12*n,20*n).to_vector2_array()
	a[Mesh.ARRAY_INDEX]=bloc.slice(20*n,fin).to_int32_array()
	if capture: a[Mesh.ARRAY_NORMAL]=bloc.slice(fin).to_vector3_array()
	var sol:=ArrayMesh.new()
	sol.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)
	if capture:
		_volume(objet,sol,terre)
		if plan.has("nappes") and plan.nappes.has(str(cle)):
			_nappe(objet,plan.nappes[str(cle)],plan.niveau_eau)
	var d:={"noeud":objet,"corps":null,"sol":sol,"troncs":{}}
	actifs[cle]=d
	lectures+=1
	return d

## Le calcul des rives vient du maillage du terrain. Les emprises sont convexes.
## La nappe disparaît avec son secteur, sans collision ni seconde surface de sol.
func _nappe(objet:Node3D,coins:Array,niveau:float) -> void:
	var sommets:=PackedVector3Array()
	var normales:=PackedVector3Array()
	var uv:=PackedVector2Array()
	var indices:=PackedInt32Array()
	for q:Array in coins:
		sommets.append(Vector3(q[0],niveau,q[1]))
		normales.append(Vector3.UP)
		uv.append(Vector2.ZERO)
	for i in range(2,coins.size()):
		indices.append_array(PackedInt32Array([0,i-1,i]))
	var a:=[]
	a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX]=sommets
	a[Mesh.ARRAY_NORMAL]=normales
	a[Mesh.ARRAY_TEX_UV2]=uv
	a[Mesh.ARRAY_INDEX]=indices
	var nappe:=ArrayMesh.new()
	nappe.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)
	var reflet:=_volume(objet,nappe,eau)
	reflet.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF

func _contacts(d:Dictionary,_a:Vector3,_b:Vector3) -> void:
	if d.corps: return
	var corps:=StaticBody3D.new()
	corps.collision_layer=couche
	corps.collision_mask=0
	var relief:=CollisionShape3D.new()
	relief.shape=d.sol.create_trimesh_shape()
	corps.add_child(relief)
	d.noeud.add_child(corps)
	d.corps=corps
	nb_appuis+=1

func _bois(_d:Dictionary,_finesse:int) -> void:
	# La répartition des arbres de la forêt suit les mêmes cellules que
	# les linteaux voisins. Aucune seconde collision dans le sol.
	pass
