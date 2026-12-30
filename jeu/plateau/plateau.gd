extends Node3D
## Relief du seul plateau actif. La physique suit le marcheur pendant le vol.
## Les données de conception utilisent les mêmes axes que le hameau (mètres).
const Portees = preload("res://rendu/portees.gd")
const COTE := 4096
const TUILE := 64
const PAS := 2.5
const METRES := PAS * TUILE
const ORIGINE := Vector2(-2240.,-5280.)
const CENTRE := Vector2(2834.,-218.)
const RAYON := 5000.
const MARGE_BORD := .44
const LOIN := Vector2i(-200,-200)
var description: Dictionary
var reseau: Dictionary
var monde: Node3D
var hauteurs: Texture2D
var masque: Texture2D
var couleurs: Image
var seuils: Image
var parvis: Texture2D
var usure: Texture2D
var niveaux: PackedFloat32Array
var seuil_haut:=0.
var eaux: PackedFloat32Array
var eau := ShaderMaterial.new()
var dessins: Array[ArrayMesh] = []
var grille: Dictionary = {}
var nappes: Dictionary = {}
var plein_lac: Dictionary = {}
var sols: Dictionary = {}
var actives: Dictionary = {}
var liquides: Dictionary = {}
var ancre := LOIN
var en_veille:=false
var position_vue := Vector3.INF
var marcheur := Vector3.ZERO
var charges := 0
var retraits := 0
var entree_sol := 0
var sortie_sol := 0
var erreurs := 0
var pic := 0
var cout_us := 0
var horizon := 750.
var detail := 0.
var qualite := 2
var seul := false
var ouvrages: Node3D
var dalhari: Node3D
var flore: Node3D
var bati: Node3D
var seuils_001: Node3D
var tables: Node3D
var hauts: Node3D
var parcs: Node3D
var berge:=preload("res://plateau/berge_ilot.gd").new()
var milieux: Array[Node3D] = []
var secteurs := Node3D.new()
var physique := Node3D.new()

func _ouvrir(nom: String, taille: int) -> PackedByteArray:
	var tampon := FileAccess.get_file_as_bytes("res://monde/"+nom+".bin").decompress(taille,FileAccess.COMPRESSION_DEFLATE)
	if tampon.size()!=taille:
		erreurs+=1
		push_error("Grille du plateau illisible · "+nom)
	return tampon

func initialiser(lieu: Node3D) -> void:
	monde = lieu
	name = "Plateau001"
	description = monde._json("plateau")
	reseau = monde._json("chemins")
	monde.donnees.sites = reseau.sites
	if description.get("format","")!="aincrad.plateau/1" or int(description.etage)!=1 or int(description.n)!=COTE or float(description.pas)!=PAS or int(description.tuile)!=TUILE or Vector2(description.origine[0],description.origine[1])!=ORIGINE or Vector2(description.horunka[0],description.horunka[1])!=-CENTRE:
		push_error("Repère du plateau incompatible")
		erreurs+=1
		return
	var parametres := OS.get_cmdline_user_args()
	seul = "--controle" in parametres and "--raccord-seul" in parametres
	var cote := COTE + 1
	var donnees := _ouvrir("plateau_sol",cote*cote*4)
	if erreurs: return
	berge.tracer(reseau)
	berge.revers(donnees,PAS,ORIGINE,COTE)
	niveaux = donnees.to_float32_array()
	seuil_haut=_interpoler(Vector3(-283.,0.,-1701.),niveaux)
	hauteurs = ImageTexture.create_from_image(Image.create_from_data(cote,cote,false,Image.FORMAT_RF,donnees))
	donnees = _ouvrir("plateau_sol_rgba",COTE*COTE*4)
	if erreurs: return
	berge.corriger_plan(donnees,PAS,ORIGINE,COTE)
	couleurs = Image.create_from_data(COTE,COTE,false,Image.FORMAT_RGBA8,donnees)
	couleurs.generate_mipmaps()
	masque = ImageTexture.create_from_image(couleurs)
	donnees = _ouvrir("parvis",3840*2816)
	if erreurs: return
	seuils=Image.create_from_data(3840,2816,false,Image.FORMAT_R8,donnees)
	seuils.generate_mipmaps()
	parvis=ImageTexture.create_from_image(seuils)
	monde.terre.set_shader_parameter("parvis",parvis)
	donnees = _ouvrir("usure",2048*2048*2)
	if erreurs: return
	usure=ImageTexture.create_from_image(Image.create_from_data(2048,2048,false,Image.FORMAT_RG8,donnees))
	monde.terre.set_shader_parameter("usure",usure)
	donnees = _ouvrir("plateau_eau",cote*cote*4)
	if erreurs: return
	eaux = donnees.to_float32_array()
	eau.shader = preload("res://plateau/rives.gdshader")
	var surface_eau:=ImageTexture.create_from_image(Image.create_from_data(cote,cote,false,Image.FORMAT_RF,donnees))
	eau.set_shader_parameter("bruit",monde.ambiance.bruit)
	for mat in [monde.terre,eau]:
		mat.set_shader_parameter("nappes",surface_eau)
		mat.set_shader_parameter("plateau",hauteurs)
		mat.set_shader_parameter("regions",masque)
	for v in description.tuiles:
		var cle := Vector2i(v[0],v[1])
		# L'aire centrale est le seul emplacement du terroir millimétrique.
		var p := ORIGINE + Vector2(cle)*METRES
		if p.x>=-160. and p.x<160. and p.y>=-160. and p.y<160.: continue
		grille[cle] = Vector2(v[2],v[3])
	for v in description.eau:
		nappes[Vector2i(v[0],v[1])] = true
	for v in description.get("plein_lac",[]):
		plein_lac[Vector2i(v[0],v[1])] = true
	for facteur in [1,2,4,8]:
		dessins.append(_modele(facteur))
	secteurs.name = "Relief"
	physique.name = "Appuis"
	add_child(secteurs)
	add_child(physique)
	ouvrages=preload("res://plateau/ouvrages.gd").new()
	milieux.append(ouvrages)
	flore=preload("res://plateau/flore.gd").new()
	milieux.append(flore)
	bati=preload("res://plateau/bati.gd").new()
	milieux.append(bati)
	milieux.append(preload("res://plateau/dalle.gd").new())
	dalhari=preload("res://plateau/dalhari.gd").new()
	milieux.append(dalhari)
	milieux.append(preload("res://plateau/dalhari.gd").new("Rocailles"))
	tables=preload("res://plateau/tables.gd").new()
	milieux.append(tables)
	hauts=preload("res://plateau/hauts.gd").new()
	milieux.append(hauts)
	parcs=preload("res://plateau/parcs.gd").new()
	milieux.append(parcs)
	milieux.append(berge)
	seuils_001=preload("res://plateau/entrees_001.gd").new()
	milieux.append(seuils_001)
	for module in milieux:
		add_child(module)
		module.initialiser(monde)
	for id:String in ["Lac","Ravin"]:
		if not tables.cours.has(id): continue
		var donnees_cours:Dictionary=tables.cours[id]
		var point:Array=donnees_cours.contact
		var source:Array=donnees_cours.origine
		eau.set_shader_parameter("saut_"+id.to_lower(),Vector3(point[0],donnees_cours.bas,point[1]))
		eau.set_shader_parameter("seuil_"+id.to_lower(),Vector4(source[0],donnees_cours.y,source[1],donnees_cours.largeur))
	mobiliser(Vector3.ZERO)

func _modele(facteur: int) -> ArrayMesh:
	# La bande extérieure conserve toujours son pas de 2,5 m. Rabattre les sommets
	# des cellules limitrophes en éventail évite de superposer des jupes verticales.
	var largeur := TUILE+1
	var indices := PackedInt32Array()
	var grille_locale := PackedVector3Array()
	var marque := PackedVector2Array()
	var ordre := {}
	for z in range(0,TUILE,facteur):
		for x in range(0,TUILE,facteur):
			var i := x+z*largeur
			var e := i+facteur
			var s := i+facteur*largeur
			var coin := s+facteur
			if facteur==1 or (x>0 and z>0 and x+facteur<TUILE and z+facteur<TUILE):
				indices.append_array(PackedInt32Array([i,e,s,s,e,coin]))
				continue
			var tour := PackedInt32Array()
			for k in range(facteur if z==0 else 1): tour.append(i+k)
			for k in range(facteur if x+facteur==TUILE else 1): tour.append(e+k*largeur)
			for k in range(facteur if z+facteur==TUILE else 1): tour.append(coin-k)
			for k in range(facteur if x==0 else 1): tour.append(s-k*largeur)
			var centre := i+floori(facteur*.5)*(largeur+1)
			for j in tour.size(): indices.append_array(PackedInt32Array([tour[j],tour[(j+1)%tour.size()],centre]))
	for k in indices.size():
		var identifiant := indices[k]
		if not ordre.has(identifiant):
			ordre[identifiant] = grille_locale.size()
			grille_locale.append(Vector3(identifiant%largeur,0.,floorf(identifiant/float(largeur)))*PAS)
			marque.append(Vector2(0.,1.))
		indices[k] = ordre[identifiant]
	var liste := []
	liste.resize(Mesh.ARRAY_MAX)
	liste[Mesh.ARRAY_VERTEX] = grille_locale
	liste[Mesh.ARRAY_TEX_UV2] = marque
	liste[Mesh.ARRAY_INDEX] = indices
	var maille := ArrayMesh.new()
	maille.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,liste)
	return maille

func _interpoler(p: Vector3, table: PackedFloat32Array) -> float:
	var u := clampf((p.x-ORIGINE.x)/PAS,0.,COTE)
	var v := clampf((p.z-ORIGINE.y)/PAS,0.,COTE)
	var x := mini(int(u),COTE-1)
	var z := mini(int(v),COTE-1)
	var i := z*(COTE+1)+x
	var a := u-x
	var b := v-z
	if a+b<=1.: return table[i]+a*(table[i+1]-table[i])+b*(table[i+COTE+1]-table[i])
	return table[i+COTE+2]+(1.-a)*(table[i+COTE+1]-table[i+COTE+2])+(1.-b)*(table[i+1]-table[i+COTE+2])

func altitude(p: Vector3, sous_les_pieds:=false) -> float:
	var h := _interpoler(p,niveaux)
	# Un repère en plan vise le tablier. Pour marcher ou se poser dans un
	# ravin, un appui au-dessus de la capsule ne constitue jamais son sol.
	var limite:=p.y+.42 if sous_les_pieds else INF
	if absf(p.x-2834.)<215. and absf(p.z-3842.)<101.:
		# La chaussée sur remblai est pleine. Même G sous la margelle ne
		# doit pas trouver un autre sol entre la maçonnerie et le fond.
		h=maxf(h,berge.palier(p))
	if tables and p.y>=tables.appui_min:
		var palier:float=tables.palier(p)
		if palier<=limite: h=maxf(h,palier)
	if hauts and p.y>=49.:
		var pente:float=hauts.palier(p)
		if pente<=limite: h=maxf(h,pente)
	if ouvrages:
		var tablier:float=ouvrages.tablier(p)
		if tablier<=limite: h=maxf(h,tablier)
	if dalhari and p.x>4946. and p.z< -1792.:
		var seuil:float=dalhari.palier(p)
		if seuil<=limite: h=maxf(h,seuil)
	if absf(p.x-2986.)<22. and absf(p.z+3347.)<22. and bati:
		var banc:float=bati.palier_theatre(p)
		if banc<=limite: h=maxf(h,banc)
	if p.x< -259. and p.z< -1704.:
		var pierre:=belvedere(p)
		if pierre<=limite: h=maxf(h,pierre)
	return h

# Dessus des appuis bas du lot Pas_Belvedere. Même origine sur le
# relief que dalhari_blender.belvedere, y compris si le seuil change.
func belvedere(p: Vector3) -> float:
	if p.x<= -289. or p.x>= -259. or p.z<= -1723. or p.z>= -1704.: return -INF
	var assise:=floori((-p.z-1707.035)/1.01)
	if assise>=0 and assise<9 and absf(p.x+283.)<(2.995 if assise%2==0 else 3.075):
		return seuil_haut+.084-assise*.008
	var centre:=Vector2(p.x+276.,p.z+1712.).rotated(.23)-Vector2(4.,0.)
	if centre.length_squared()<=1.31*1.31: return seuil_haut+.061
	if absf(centre.x)<5.845 and absf(centre.y)<3.93: return seuil_haut+.033
	return -INF

func _parcelle(x: float,z: float) -> float:
	var u:=x+46.
	var v:=z-982.
	if absf(x-1834.)<191. and absf(z+1875.)<191.:
		u=x-1834.+1344.
		v=z+1875.+4032.
	elif u<0. or v<0.:
		var ouest:=u<0.
		var nord:=z< -2418.
		u=x-(-1238. if ouest else 3100. if nord else 3659.)
		v=z-(2508. if ouest else -3301. if nord else -668.)
		if maxf(absf(u),absf(v))>=191.: return 0.
		u+=192. if ouest else 576. if nord else 960.
		v+=4032.
	elif u>=5760. or v>=3840.: return 0.
	return seuils.get_pixel(floori(u/1.5),floori(v/1.5)).r

func _entree_jetee(p: Vector3) -> bool:
	var lac:=absf(p.x+514.)<5. and absf(p.z-2686.)<12.
	var port:=absf(p.x-4616.)<12. and absf(p.z-382.)<6.
	if not lac and not port: return false
	var q:=Vector2(p.z-2689.,-514.-p.x) if lac else Vector2(p.x-4621.,p.z-382.)
	var d:=clampf(-q.x/(11. if lac else 12.),0.,1.)
	var axe:float=.79*d-.643*d*(1.-d)*4. if lac else -.393*4.*d*(1.-d)
	var largeur:float=(.738 if lac else 1.174)+(.465 if lac else 1.115)*smoothstep(-3.35,.72,q.x)
	return q.x>=(-13.3 if lac else -12.5) and q.x<=2.2 and absf(q.y-axe)<largeur

func surface(p: Vector3) -> Color:
	var i := clampi(floori((p.x-ORIGINE.x)/PAS),0,COTE-1)
	var j := clampi(floori((p.z-ORIGINE.y)/PAS),0,COTE-1)
	var nuance := couleurs.get_pixel(i,j)
	if absf(p.x-2834.)<215. and absf(p.z-3842.)<101. and berge.palier(p)>=_interpoler(p,niveaux):
		var retrait:=berge.distance(p)
		if berge.pierre(p.x,p.z,retrait): return Color(1.,1.,0.,0.)
		return Color(1.,0.,0.,0.) if retrait<1.88 else Color(0.,0.,0.,0.)
	if _entree_jetee(p):
		nuance.r=1.
		nuance.g=0.
	var parcelle:=_parcelle(p.x,p.z)
	if parcelle>.266:
		nuance.r=1.
		if parcelle>.415 or p.z>=982. or p.z< -2418.: nuance.g=1.
	if p.z>=982. and p.z<4822. and p.x>=-46. and p.x<5714.:
		if absf(p.z-4498.)<3.12 and absf(p.x-2596.5)<56.:
			var rang:=clampf(roundf((p.x-2544.)/21.),0.,5.)
			if Vector2(p.x-2544.-21.*rang,p.z-4498.).length()<3.12:
				nuance.r=1.
				nuance.g=0.
		if absf(p.x-3956.)<36. and absf(p.z-3404.)<38.:
			# Partie dominante de terre_arriere dans empreintes.gdshaderinc.
			var q:=Vector2(p.x-3963.,p.z-3404.5)
			var est:=7.73-.293*maxf(0.,q.y-1.42)
			var cour:=absf(q.y)<26.1 and q.x> -18.51 and q.x<est-.41
			var porte:=absf(q.x+19.2)<6.8 and absf(q.y+9.5)<16.69
			var seuil:=((q+Vector2(14.3,25.9))/Vector2(7.5,6.32)).length()<.935
			var puits:=((q+Vector2(12.,-12.5))/Vector2(8.76,9.742)).length()<.954
			if p.x>3937.08 and (cour or porte or seuil or puits):
				nuance.r=1.
				nuance.g=0.
	# Dans la pente nue de Rēzeru, la terre et le schiste affleurent même
	# entre les venelles. Le contour suit pente_rezeru dans flore_pays.
	if p.x< -1059. and absf(p.z-2508.)<180.:
		var pente:=Vector2(p.x+1238.,p.z-2508.)
		if pente.length()+4.73*sin(.156*pente.x)+6.117*cos(.11*pente.y)<161.5:
			nuance.r=1.
			nuance.b=0.
	if p.x< -1171. and p.z>2440. and p.z<2610.:
		var s:=Vector2(p.x+1280.,p.z-2537.)
		var q:=Vector2(s.dot(Vector2(-.831,.556)),s.dot(Vector2(-.556,-.831)))
		var place:=((q-Vector2(32.,.4))/Vector2(27.,17.)).length()<.954 and q.x>10.
		if place or (absf(q.y-.28)<1.86 and q.x< -10. and q.x> -49.):
			nuance.r=1.
			nuance.g=1.
		# Le dallage du tablier ne se répète pas au fond de la combe.
		if absf(q.x)<9.8 and q.y> -16. and q.y<21. and p.y< -5.69:
			nuance.g=0.
	var pos:=Vector2(p.x,p.z)
	if (pos.distance_squared_to(Vector2(-441.,-1360.))<68. or pos.distance_squared_to(Vector2(-283.,-1701.))<68.
			or pos.distance_squared_to(Vector2(5126.,-1810.))<79. or pos.distance_squared_to(Vector2(4964.,-2009.))<79.):
		nuance.r=1.
		nuance.g=0.
	if dalhari and pos.x>4946. and pos.y< -1792. and is_finite(dalhari.palier(p)):
		nuance.r=1.
		nuance.g=1.
	if pos.distance_squared_to(Vector2(3074.,-3301.))<117.:
		nuance.r=0.
		nuance.g=0.
	if is_finite(belvedere(p)):
		nuance.r=1.
		nuance.g=1.
	return nuance

func distance_bord(p: Vector3) -> float:
	return RAYON-Vector2(p.x,p.z).distance_to(CENTRE)

func praticable(p: Vector3) -> bool:
	if distance_bord(p)<MARGE_BORD or erreurs: return false
	if absf(p.x-2834.)<206. and absf(p.z-3842.)<92.:
		return _profondeur(p)<.31
	var y := _interpoler(p,eaux)
	return y< -50. or y-altitude(p,true)<.31

func _profondeur(p: Vector3) -> float:
	# À la margelle, la limite suit le parement vertical. Une distance
	# continue garde le glissement tangent de longer, y compris dans l'arc.
	if absf(p.x-2834.)<206. and absf(p.z-3842.)<92.:
		var bord:=berge.distance(p)
		if bord<.61 and bord> -4.:
			var pont:float=ouvrages.tablier(p)
			if not is_finite(pont) or pont>p.y+.42: return .31+.04-bord
	return _interpoler(p,eaux)-altitude(p,true)

func longer(depart: Vector3, visee: Vector3) -> Vector3:
	# Déplacement horizontal encore possible après un pas interdit. Le saut
	# et l'atterrissage restent entièrement du ressort de la capsule.
	var p:=visee
	if distance_bord(p)<MARGE_BORD:
		var rayon:=Vector2(p.x,p.z)-CENTRE
		# Deux millimètres absorbent les arrondis aux coordonnées du disque.
		var bord:=CENTRE+rayon.limit_length(RAYON-MARGE_BORD-.002)
		p.x=bord.x
		p.z=bord.y
	else:
		# Sur une berge, garder la composante parallèle à l'isobathe locale.
		# Ne suivre ni la surface du lac, ni un pont situé au-dessus du pied.
		var est:=Vector3.RIGHT*.14
		var sud:=Vector3.BACK*.14
		var normale:=Vector3(_profondeur(p+est)-_profondeur(p-est),0.,
			_profondeur(p+sud)-_profondeur(p-sud))
		if normale.length_squared()<.000001: return Vector3.ZERO
		p=depart+(visee-depart).slide(normale.normalized())
		# La tangente peut toucher la section voisine. Garder moins d'un
		# millimètre d'eau en réserve pour le mouvement sur le sol incliné.
		var retrait:=maxf(.0,_profondeur(p)-.3092)
		p-=(normale*(.28*retrait/normale.length_squared())).limit_length(.017)
	# À l'angle d'un ouvrage ou à la rencontre de deux berges, le nouveau
	# point peut lui aussi être interdit.
	if not praticable(p): return Vector3.ZERO
	return Vector3(p.x-depart.x,0.,p.z-depart.z)

func _appui(cle: Vector2i) -> StaticBody3D:
	var i := (cle.y*(COTE+1)+cle.x)*TUILE
	var brut := PackedFloat32Array()
	for z in TUILE+1:
		var k := i+z*(COTE+1)
		brut.append_array(niveaux.slice(k,k+TUILE+1))
	for k in brut.size(): brut[k]/=PAS
	var forme := HeightMapShape3D.new()
	forme.map_width = TUILE+1
	forme.map_depth = TUILE+1
	forme.map_data = brut
	var volume := CollisionShape3D.new()
	volume.shape = forme
	volume.scale = Vector3.ONE*PAS
	var corps := StaticBody3D.new()
	corps.collision_layer = 1
	corps.collision_mask = 0
	var p := ORIGINE+(Vector2(cle)+Vector2(.5,.5))*METRES
	corps.position = Vector3(p.x,0.,p.y)
	corps.add_child(volume)
	physique.add_child(corps)
	entree_sol+=1
	return corps

func mobiliser(p: Vector3) -> void:
	marcheur=p
	var cle := Vector2i(((Vector2(p.x,p.z)-ORIGINE)/METRES).floor())
	if cle==ancre or erreurs: return
	ancre=cle
	# Au moins 320 m de sol avant le marcheur, et la totalité des sondes historiques.
	for z in range(cle.y-2,cle.y+3):
		for x in range(cle.x-2,cle.x+3):
			var id := Vector2i(x,z)
			if not sols.has(id) and grille.has(id):
				sols[id] = _appui(id)
	for id: Vector2i in sols.keys():
		if absi(id.x-cle.x)>2 or absi(id.y-cle.y)>2:
			var corps: StaticBody3D=sols[id]
			corps.collision_layer=0
			corps.queue_free()
			sols.erase(id)
			sortie_sol+=1

func _dalle(id: Vector2i, indice: int, liquide: bool) -> MeshInstance3D:
	var instance := MeshInstance3D.new()
	var limites: Vector2 = grille[id]
	var base := ORIGINE + Vector2(id)*METRES
	instance.position = Vector3(base.x,0.,base.y)
	instance.mesh = dessins[indice]
	instance.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	instance.gi_mode = GeometryInstance3D.GI_MODE_DISABLED
	instance.material_override = eau if liquide else monde.terre
	instance.custom_aabb = AABB(Vector3(0.,limites.x-1.,0.),Vector3(METRES,limites.y-limites.x+5.,METRES))
	secteurs.add_child(instance)
	return instance

var disque_charge:=false
var disque_fin:=false
var voisinage:=Rect2i()

func _vue(p: Vector3) -> void:
	position_vue = p
	var centre := Vector2(p.x,p.z)
	var origine := (centre-ORIGINE)/METRES
	var vue := minf(595.,horizon) if seul else horizon
	var rayon := ceili(vue/METRES)+2
	var voulu := {}
	var bas := maxf([69.,84.,115.,178.,271.][qualite],detail)
	var moyen := maxf(356.,bas)
	var lointain := maxf(1225.,moyen)
	var tout := vue==Portees.SANS_LIMITE
	var tuile := Vector2i(origine.floor())
	var domaine := Rect2i(0,0,COTE/TUILE,COTE/TUILE)
	var cadre := Rect2i(tuile-Vector2i.ONE*rayon,Vector2i.ONE*(2*rayon+1))
	if tout:
		# Une fois le disque chargé, seuls les carrés voisins de l’ancien
		# ou du nouveau regard peuvent changer de maillage. Les 114 m
		# couvrent la demi-diagonale et les 18 m la marge du premier niveau.
		var fin := detail>=vue
		if disque_charge and disque_fin and fin: return
		var r := ceili((maxf(lointain,bas+18.)+114.)/METRES)
		var nouveau := Rect2i(tuile-Vector2i.ONE*r,Vector2i.ONE*(2*r+1))
		cadre=voisinage.merge(nouveau) if disque_charge else domaine
		voisinage=nouveau
		disque_fin=fin
	disque_charge=tout
	# En vol hors du rebord, borner la grille elle-même et non le rayon
	# centré sur la caméra. Le bord opposé doit rester atteignable.
	cadre=cadre.intersection(domaine)
	for z in range(cadre.position.y,cadre.end.y):
		for x in range(cadre.position.x,cadre.end.x):
			var id := Vector2i(x,z)
			if not grille.has(id): continue
			var q := ORIGINE+(Vector2(id)+Vector2(.5,.5))*METRES
			var d := centre.distance_to(q)-114.
			if not tout:
				if d>vue+75.: continue
				voulu[id]=true
			# Garder le relief et l’eau sur la même grille. Seuls les fonds
			# entièrement immergés passent au dernier niveau, bords intacts.
			var humide := nappes.has(id)
			var rive := humide and (d<lointain or not plein_lac.has(id))
			var indice := 0 if d<bas+18. or rive else 1 if d<moyen else 2 if d<lointain else 3
			if not actives.has(id):
				actives[id] = _dalle(id,indice,false)
				charges+=1
				if humide: liquides[id] = _dalle(id,indice,true)
			else:
				var dalle: MeshInstance3D=actives[id]
				if dalle.mesh!=dessins[indice]:
					dalle.mesh=dessins[indice]
					if humide: liquides[id].mesh=dessins[indice]
	if tout: return
	for id: Vector2i in actives.keys():
		if voulu.has(id): continue
		actives[id].queue_free()
		actives.erase(id)
		retraits+=1
		if liquides.has(id):
			liquides[id].queue_free()
			liquides.erase(id)

func suspendre() -> void:
	if en_veille: return
	en_veille=true
	# Le jeu conserve les index et les ressources communes de l'atelier.
	# Rendre les instances du sol, de l'eau, de la végétation et des quartiers.
	for dalle:MeshInstance3D in actives.values(): dalle.queue_free()
	for rive:MeshInstance3D in liquides.values(): rive.queue_free()
	for corps:StaticBody3D in sols.values():
		corps.collision_layer=0
		corps.queue_free()
	retraits+=actives.size()
	sortie_sol+=sols.size()
	actives.clear()
	liquides.clear()
	sols.clear()
	disque_charge=false
	disque_fin=false
	ancre=LOIN
	position_vue=Vector3.INF
	flore.suspendre()
	bati.suspendre()
	seuils_001.suspendre()
	monde.logis.suspendre()

func suivre(oeil: Vector3, pied: Vector3, force: bool=false) -> void:
	if en_veille: return
	if erreurs: return
	var t := Time.get_ticks_usec()
	mobiliser(pied)
	var regard:=Portees.regard_des_secteurs(oeil,CENTRE,horizon)
	if force or regard.distance_squared_to(position_vue)>196.: _vue(regard)
	for module in milieux: module.suivre(regard,pied,force)
	cout_us = Time.get_ticks_usec()-t
	if not force: pic=maxi(pic,cout_us)

func regler(o: Dictionary) -> void:
	horizon = float(o.horizon)
	detail = Portees.detail(o)
	qualite = Portees.niveau(o)
	eau.set_shader_parameter("limite",horizon)
	eau.set_shader_parameter("soir",o.soir)
	eau.set_shader_parameter("vent",o.vent)
	eau.set_shader_parameter("soleil",monde.ambiance.soleil.global_basis.z)
	var options:=o.duplicate() if seul else o
	if seul: options.horizon=minf(595.,horizon)
	for module in milieux: module.regler(options)
	monde.terre.set_shader_parameter("limite_touffes",maxf(1.,flore.niveaux[-1].y-detail))
	var cam := get_viewport().get_camera_3d()
	suivre(cam.global_position if cam else marcheur,marcheur,true)

func bilan() -> Dictionary:
	var b := {"relief":actives.size(),"rives":liquides.size(),"appuis":sols.size(),
		"entrees":charges,"sorties":retraits,"entrees_sol":entree_sol,"sorties_sol":sortie_sol,
		"erreurs":erreurs,"cout_us":cout_us,"pic_us":pic,"horizon":horizon,"plein_detail":detail}
	for module in milieux: b[str(module.name)] = module.bilan()
	return b
