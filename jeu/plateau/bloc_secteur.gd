extends RefCounted
## Format commun du terrain jouable et des plans locaux. Le lecteur de la
## carte dispose de son propre curseur et n'instancie ni décor ni collision.

static func ouvrir(nom:String,signature:String,plan:Dictionary,rayon:float) -> FileAccess:
	var flux:=FileAccess.open("res://monde/"+nom+".bin",FileAccess.READ)
	if not flux or flux.get_buffer(4).get_string_from_ascii()!=signature: return null
	if flux.get_32()!=int(plan.taille) or flux.get_32()!=int(plan.cote) or flux.get_32()!=int(rayon): return null
	return flux

static func lire(flux:FileAccess,fiche:Array,normales:bool) -> Array:
	var n:=int(fiche[3])
	var fin:=20*n+int(fiche[4])*4
	if n<=0 or int(fiche[4])<=0 or int(fiche[2])!=fin+12*n: return []
	flux.seek(int(fiche[0]))
	var bloc:=flux.get_buffer(int(fiche[1])).decompress(int(fiche[2]),FileAccess.COMPRESSION_DEFLATE)
	if bloc.size()!=int(fiche[2]): return []
	var a:=[]
	a.resize(Mesh.ARRAY_MAX)
	a[Mesh.ARRAY_VERTEX]=bloc.slice(0,12*n).to_vector3_array()
	a[Mesh.ARRAY_TEX_UV]=bloc.slice(12*n,20*n).to_vector2_array()
	a[Mesh.ARRAY_INDEX]=bloc.slice(20*n,fin).to_int32_array()
	if normales: a[Mesh.ARRAY_NORMAL]=bloc.slice(fin).to_vector3_array()
	return a
