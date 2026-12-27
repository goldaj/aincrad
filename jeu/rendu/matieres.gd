extends RefCounted

## Le numéro de couche suit sources/horunka/surfaces.json. Les quatre tableaux
## restent partagés entre les objets, le sol et les roches des balcons célestes.
const NOMS = ["poutre","ecorce","enduit","muret","tuiles","ardoise","chaume","roche",
	"mousse","pave","galet","piste","gazon","sous_bois"]
const PLANS = {"albedo":"pigments","normal":"normales","arm":"reponse","hauteur":"epaisseur"}

static func monter(destinations: Array) -> int:
	if DisplayServer.get_name() == "headless":
		return 0
	var octets := 0
	for plan in PLANS:
		var tranche: Array[Image] = []
		for nom in NOMS:
			var chemin := "res://art/surfaces/%s/%s.jpg"%[nom,plan]
			var source: Texture2D = load(chemin)
			if not source:
				push_error("Texture manquante "+chemin)
				return -1
			var carte := source.get_image()
			if carte == null or carte.is_empty():
				push_error("Texture illisible "+chemin)
				return -1
			tranche.append(carte)
			octets += carte.get_data_size()
		var tableau := Texture2DArray.new()
		var code := tableau.create_from_images(tranche)
		if code != OK:
			push_error("Plan %s indisponible (%s)"%[plan,error_string(code)])
			return -1
		for mat: ShaderMaterial in destinations:
			mat.set_shader_parameter(PLANS[plan],tableau)
	return octets
