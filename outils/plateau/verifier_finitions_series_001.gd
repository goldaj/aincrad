extends SceneTree
# Temoins synthetiques. Aucun fichier de maison ni rendu graphique.
const Interieurs=preload("res://plateau/interieurs_001.gd")
var controles:int=0
var ecarts:int=0

func verifier(ok:bool,nom:String) -> void:
	controles+=1
	if not ok:
		ecarts+=1
		printerr("ECART ",nom)

func triangle(codes:Array) -> ArrayMesh:
	var a:Array=[]
	a.resize(Mesh.ARRAY_MAX)
	var sommets:=PackedVector3Array()
	var uv:=PackedVector2Array()
	for i:int in codes.size():
		sommets.append(Vector3(float(i%2),0.,float(i)/2.))
		uv.append(Vector2(float(codes[i]),0.))
	a[Mesh.ARRAY_VERTEX]=sommets
	a[Mesh.ARRAY_TEX_UV2]=uv
	a[Mesh.ARRAY_INDEX]=PackedInt32Array([0,1,2])
	var mesh:=ArrayMesh.new()
	mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,a)
	return mesh

func _initialize() -> void:
	verifier(Interieurs.a_bois_local(triangle([1.99986219406128,1.99986219406128,1.99986219406128])),"UV2 quantifiee dans classe shader")
	verifier(Interieurs.a_bois_local(triangle([1.5001,2.,2.4999])),"interieur de classe 2")
	for codes:Array in [[1.5,2.,2.],[2.5,2.,2.],[1.4999,2.,2.],[2.5001,2.,2.],[9.,9.,9.],[21.,21.,21.],[2.,9.,2.]]:
		verifier(not Interieurs.a_bois_local(triangle(codes)),"classe non garantie "+str(codes))
	var banque:Dictionary={"Banc":triangle([2.,2.,2.]),"Autre":triangle([9.,9.,9.]),"Mixte":triangle([2.,9.,2.]),"Inutilise":triangle([9.,9.,9.,2.])}
	var d:Dictionary={"series":{"Banc":[[0.,0.,0.,0.],[1.,0.,0.,0.]],"Autre":[[0.,0.,0.,0.]],"Mixte":[[0.,0.,0.,0.]],"Inutilise":[[0.,0.,0.,0.]]}}
	verifier(Interieurs.finitions_locales(d,banque)=={},"ancienne maison sans opt-in")
	d["finitions_series"]=[{"serie":"Banc","instance":0,"bois_pente":0.}]
	var resultat:Variant=Interieurs.finitions_locales(d,banque)
	verifier(resultat=={"Banc":{0:0.}},"selection unique")
	verifier(resultat is Dictionary and not resultat.get("Banc",{}).has(1) and not resultat.has("Autre"),"aucune selection soeur")
	# Opt-in invalide: pas de retour partiel.
	for nom:String in ["Autre","Mixte","Inutilise","absent"]:
		d["finitions_series"]=[{"serie":nom,"instance":0,"bois_pente":0.}]
		verifier(Interieurs.finitions_locales(d,banque)==null,"sans triangle bois "+nom)
	for i:Variant in [-1,2,0.5,true,"0"]:
		d["finitions_series"]=[{"serie":"Banc","instance":i,"bois_pente":0.}]
		verifier(Interieurs.finitions_locales(d,banque)==null,"instance invalide "+str(i))
	for x:Variant in [true,"0",-0.01,1.01,NAN,INF]:
		d["finitions_series"]=[{"serie":"Banc","instance":0,"bois_pente":x}]
		verifier(Interieurs.finitions_locales(d,banque)==null,"pente invalide "+str(x))
	d["finitions_series"]=[{"serie":"Banc","instance":0,"bois_pente":0.},{"serie":"Banc","instance":0,"bois_pente":1.}]
	verifier(Interieurs.finitions_locales(d,banque)==null,"doublon")
	d["finitions_series"]=[{"serie":"Banc","instance":0,"bois_pente":0.,"extra":true}]
	verifier(Interieurs.finitions_locales(d,banque)==null,"cle supplementaire")
	print("Finitions series 001 : ",controles," controles ; ",ecarts," ecarts")
	quit(1 if ecarts else 0)
