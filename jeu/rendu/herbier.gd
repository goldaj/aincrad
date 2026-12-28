extends RefCounted

const Portees = preload("res://rendu/portees.gd")

## Le numéro d'un modèle dans les secteurs du couvert dépend de l'ordre des familles et des
## noms d'objets dans les sources glTF figées dans sources/horunka/nature.json.
const NOMS = ["rock_moss_set_02","fern_02","periwinkle_plant","nettle_plant","flower_gazania","shrub_sorrel_01"]
const NOMBRES = [6,4,6,6,8,11]
var noms := ["BotaFourreLoin"]
var matieres: Array[ShaderMaterial] = []
var inclinaisons := [Basis.IDENTITY]

func importer(modeles: Dictionary,bruit: Texture2D,terre: ShaderMaterial) -> void:
	for i in NOMS.size():
		var id: String=NOMS[i]
		var prefixe: String="res://art/nature/%s/"%id
		var m:=ShaderMaterial.new()
		var cartes={"diffuse":"diff","arm":"arm"}
		if i==0:
			m.shader=preload("res://rendu/roche.gdshader")
			m.set_shader_parameter("bruit",bruit)
			for plan in ["pigments","normales","epaisseur","reponse"]:
				m.set_shader_parameter(plan,terre.get_shader_parameter(plan))
			cartes["normale_scan"]="nor_gl"
		else:
			m.shader=preload("res://rendu/nature.gdshader")
			cartes["normales"]="nor_gl"
			if i!=2: cartes["contour"]="alpha"
			else: m.set_shader_parameter("pervenche",true)
		for k in cartes:
			var texture: Texture2D=load(prefixe+"textures/%s_%s_2k.jpg"%[id,cartes[k]])
			m.set_shader_parameter(k,texture)
		matieres.append(m)
		var source: PackedScene=load(prefixe+id+".gltf")
		var noeud=source.instantiate()
		var table: Dictionary={}
		for piece in noeud.find_children("*","MeshInstance3D",true,false):
			table[str(piece.name)]=piece
		var cles=table.keys()
		cles.sort()
		# Le bloc 13 est une coupe verticale, inadaptée aux accotements.
		for j in NOMBRES[i]:
			var nom: String=cles[j]
			var objet: MeshInstance3D=table[nom]
			var mesh: Mesh=objet.mesh.duplicate()
			for k in mesh.get_surface_count():
				mesh.surface_set_material(k,m)
			modeles[nom]=mesh
			noms.append(nom)
			inclinaisons.append(objet.basis.orthonormalized())
		noeud.free()
	for k in ["Galets","Humus"]:
		noms.append(k)
		inclinaisons.append(Basis.IDENTITY)

func regler(o: Dictionary, seuil: float) -> void:
	matieres[0].set_shader_parameter("qualite",4 if Portees.detail(o)>0. else Portees.niveau(o))
	matieres[0].set_shader_parameter("plein_detail",Portees.portee_shader(Portees.detail(o)))
	for m in matieres:
		if m!=matieres[0]:
			m.set_shader_parameter("joint",seuil)
			m.set_shader_parameter("vent",o.vent)
		m.set_shader_parameter("soir",o.soir)
