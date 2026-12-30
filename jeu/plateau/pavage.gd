extends RefCounted
## Champ de distances CV02 commun aux pistes du 002 et aux sentiers du 003.
static func appliquer(prairie:ShaderMaterial,fichier:String) -> bool:
	var lignes:=FileAccess.get_file_as_bytes(fichier)
	# Index de tuiles en RG8, puis champ R8 avec un texel de recouvrement.
	if lignes.size()<32 or lignes.slice(0,4).get_string_from_ascii()!="CV02":
		push_error("Champ des chemins absent ou invalide · "+fichier)
		return false
	var taille:=Vector2i(lignes.decode_u32(12),lignes.decode_u32(16))
	var cote:=lignes.decode_u32(20)
	var page:=Vector2i(lignes.decode_u32(24),lignes.decode_u32(28))*(cote+2)
	var grille:=Vector2i(ceili(float(taille.x)/cote),ceili(float(taille.y)/cote))
	var debut:=32+2*grille.x*grille.y
	var adresses:=Image.create_from_data(grille.x,grille.y,false,Image.FORMAT_RG8,lignes.slice(32,debut))
	var carte:=Image.create_from_data(page.x,page.y,false,Image.FORMAT_R8,
		lignes.slice(debut).decompress(page.x*page.y,FileAccess.COMPRESSION_DEFLATE))
	prairie.set_shader_parameter("adresses",ImageTexture.create_from_image(adresses))
	prairie.set_shader_parameter("pas_tuile",float(cote))
	prairie.set_shader_parameter("chemins",ImageTexture.create_from_image(carte))
	prairie.set_shader_parameter("emprise",Vector4(lignes.decode_s32(4),lignes.decode_s32(8),taille.x*.5,taille.y*.5))
	return true
