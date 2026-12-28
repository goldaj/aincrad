extends Node3D
## La chaussée de la Cité empiète sur le coin nord-ouest du rectangle.
## Plan, contact des vagues, appui du pied et carte lisent le même bord.
const Portees = preload("res://rendu/portees.gd")
const Matieres = preload("res://rendu/matieres.gd")
const CENTRE := Vector3(2834.,0.,3842.)
const RIVE := 3751.
const OUEST := 2629.
const EST := 3039.
const SUD := 3933.
const DEBUT := 2619.
const FIN := 8.5
const TRANCHE := [-.114,-.114,-.052,-.052,-.122,-.153,-.153,-.12,.585,.63,.79,1.19,2.1,4.2,6.35,FIN]
const SOL := [7,8,10,11,14,15]
var nord := PackedFloat32Array()
var matiere := ShaderMaterial.new()
var horizon := 0.
var maille := ArrayMesh.new()
var forme_sol := ConcavePolygonShape3D.new()
var modele: MeshInstance3D
var sol: StaticBody3D
var points := PackedVector3Array()
var faces := PackedInt32Array()
var appui := PackedVector3Array()
var source := 0

func tracer(reseau: Dictionary) -> void:
	var rue := PackedVector2Array()
	for p:Array in reseau.routes["rue-01"]:
		if p[0]>2610. and p[0]<2890. and p[1]>3728. and p[1]<3788.:
			rue.append(Vector2(p[0],p[1]))
	if rue[0].x>rue[-1].x: rue.reverse()
	var k:=1
	for i in 256:
		var x:=DEBUT+i
		while k+1<rue.size() and rue[k].x<x: k+=1
		var t:=inverse_lerp(rue[k-1].x,rue[k].x,x)
		var d:=lerpf(rue[k-1].y,rue[k].y,t)+8.9-RIVE
		# Sur quelques mètres, le front de l'avenue rejoint le côté droit
		# sans casser la tangente au point de rencontre.
		var e:=maxf(0.,2.85-absf(d))
		nord.append(RIVE+maxf(0.,d)+e*e/11.4)

func ligne(x: float) -> float:
	if x>=DEBUT+255.: return RIVE
	var i:=clampf(x-DEBUT,0.,254.999)
	return lerpf(nord[int(i)],nord[int(i)+1],i-int(i))

# Positif côté promenade. Les arêtes à coupe d'onglet suivent le rectangle.
func distance(p: Vector3) -> float:
	return maxf(maxf(OUEST-p.x,p.x-EST),maxf(ligne(p.x)-p.z,p.z-SUD))

func couronne(x: float,z: float) -> float:
	return -.993+.262*(1.-smoothstep(2839.,2862.,x))*(1.-smoothstep(3779.,3801.,z))

func pierre(x: float,z: float,d: float) -> bool:
	return d<1.19 or (x>2627.35 and couronne(x,z)>-.871)

func cote(d: float) -> float:
	if d<=.585: return 0.
	if d<.79: return -.051*(d-.585)/.205
	if d<1.19: return -.051-.011*(d-.79)/.4
	if d<=6.35: return -.062-.004*(d-1.19)
	return -.08264-.176*(d-6.35)

func palier(p: Vector3) -> float:
	var d:=distance(p)
	if d<-.12 or d>FIN: return -INF
	return couronne(p.x,p.z)+cote(d)

# Une poche d'eau de la grille initiale restait isolée entre l'ancienne
# rive droite et le dos de l'avenue. Relever uniquement cette dépression
# sous le gazon, dans le tampon en mémoire commun à la carte et au sol.
func revers(tampon: PackedByteArray, pas: float, origine: Vector2, n: int) -> void:
	for j in range(ceili((3741.-origine.y)/pas),ceili((3769.-origine.y)/pas)):
		var z:=origine.y+j*pas
		for i in range(ceili((2623.-origine.x)/pas),ceili((2844.-origine.x)/pas)):
			var x:=origine.x+i*pas
			if z>ligne(x)-9.: continue
			var k:=(j*(n+1)+i)*4
			var h:=tampon.decode_float(k)
			if h<-.965:
				tampon.encode_float(k,-.965)
				source+=1

func corriger_plan(tampon: PackedByteArray, pas: float, origine: Vector2, n: int) -> void:
	for j in range(ceili((3744.-origine.y)/pas),ceili((3940.-origine.y)/pas)):
		var z:=origine.y+(j+.5)*pas
		for i in range(ceili((2621.-origine.x)/pas),ceili((3046.-origine.x)/pas)):
			var x:=origine.x+(i+.5)*pas
			var d:=distance(Vector3(x,0.,z))
			if d< -4. or (d>5. and (x>2855. or z>3779.)): continue
			var k:=(j*n+i)*4
			tampon[k+3]=roundi(255.*(1.-smoothstep(-1.35,1.35,d)))
			if d>0. and d<3.6 and pierre(x,z,d):
				tampon[k]=255
				tampon[k+1]=255

func initialiser(lieu: Node3D) -> void:
	name="BergeTroisIlots"
	matiere.shader=preload("res://plateau/berge_ilot.gdshader")
	matiere.set_shader_parameter("bruit",lieu.ambiance.bruit)
	for parametre in Matieres.PLANS.values():
		matiere.set_shader_parameter(parametre,lieu.terre.get_shader_parameter(parametre))
	var arc:=Image.create_from_data(256,1,false,Image.FORMAT_RF,nord.to_byte_array())
	lieu.plateau.eau.set_shader_parameter("arc_ilot",ImageTexture.create_from_image(arc))
	_preparer()

func regler(o: Dictionary) -> void:
	horizon=o.horizon
	matiere.set_shader_parameter("limite",horizon)
	matiere.set_shader_parameter("plein_detail",Portees.portee_shader(Portees.detail(o)))
	matiere.set_shader_parameter("qualite",Portees.niveau(o))
	matiere.set_shader_parameter("soleil",get_parent().monde.ambiance.soleil.global_basis.z)
	matiere.set_shader_parameter("soir",o.soir)
	matiere.set_shader_parameter("vent",o.vent)

func _point(cote_rive: int, t: float, d: float) -> Vector2:
	var gauche:=OUEST-d
	var droite:=EST+d
	match cote_rive:
		0:
			var x:=lerpf(gauche,droite,t)
			return Vector2(x,ligne(x)-d)
		1: return Vector2(droite,lerpf(RIVE-d,SUD+d,t))
		2: return Vector2(lerpf(droite,gauche,t),SUD+d)
		_: return Vector2(gauche,lerpf(SUD+d,ligne(gauche)-d,t))

func _relief(i: int,d: float,y: float) -> float:
	match i:
		0: return -2.54
		1: return -1.32
		2: return -1.271
		3: return y-.184
		4: return y-.154
		5: return y-.127
		6: return y-.037
		9: return y-.034
	return y+cote(d)

func _quad(a: int,b: int,c: int,f: int) -> void:
	faces.append_array(PackedInt32Array([a,b,c,c,b,f]))

func _construire(uv: PackedVector2Array, repere: PackedVector2Array) -> void:
	var taille:=TRANCHE.size()
	for rive in 4:
		var nombre:int=[256,56,128,80][rive]
		var ancien:=_point(rive,0.,0.)
		var abscisse:=0.
		for k in nombre+1:
			var t:=float(k)/nombre
			var axe:=_point(rive,t,0.)
			abscisse+=axe.distance_to(ancien)
			ancien=axe
			var debut:=points.size()
			for i in taille:
				var d:float=TRANCHE[i]
				var p:=_point(rive,t,d)
				var haut:=couronne(p.x,p.y)
				var y:=_relief(i,d,haut)
				points.append(Vector3(p.x,y,p.y)-CENTRE)
				uv.append(Vector2(abscisse,d))
				repere.append(Vector2(y-haut,i))
				if k>0 and i>0:
					var v:=debut+i-1
					_quad(v-taille,v-taille+1,v,v+1)
			if k==0: continue
			for i in range(SOL.size()-1):
				var a:int=debut+SOL[i]
				var b:int=debut+SOL[i+1]
				appui.append_array(PackedVector3Array([points[a-taille],points[b-taille],points[a],
					points[a],points[b-taille],points[b]]))

func _preparer() -> void:
	# Préparer les deux gabarits une seule fois au démarrage. Le franchissement
	# de l'horizon remet uniquement en place les instances nécessaires.
	var uv:=PackedVector2Array()
	var repere:=PackedVector2Array()
	_construire(uv,repere)
	var donnees:=[]
	donnees.resize(Mesh.ARRAY_MAX)
	donnees[Mesh.ARRAY_VERTEX]=points
	donnees[Mesh.ARRAY_INDEX]=faces
	donnees[Mesh.ARRAY_TEX_UV]=uv
	donnees[Mesh.ARRAY_TEX_UV2]=repere
	maille.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,donnees)
	forme_sol.set_faces(appui)
	points.clear()
	faces.clear()
	appui.clear()

func _afficher() -> void:
	modele=MeshInstance3D.new()
	modele.position=CENTRE
	modele.mesh=maille
	modele.material_override=matiere
	modele.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	modele.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	add_child(modele)

func _appui() -> void:
	var forme:=CollisionShape3D.new()
	forme.shape=forme_sol
	sol=StaticBody3D.new()
	sol.position=CENTRE
	sol.collision_layer=1
	sol.collision_mask=0
	sol.add_child(forme)
	add_child(sol)

func suivre(oeil: Vector3,pied: Vector3,_force:=false) -> void:
	var pres:=maxf(absf(pied.x-CENTRE.x)-205.,absf(pied.z-CENTRE.z)-91.)
	# Le voile du plateau devient opaque à l'horizon + 45 m. Considérer
	# le point le plus proche de l'emprise du quai, ourlet intérieur inclus.
	var vue:=Vector2(maxf(0.,absf(oeil.x-CENTRE.x)-205.-FIN),
		maxf(0.,absf(oeil.z-CENTRE.z)-91.-FIN)).length()
	if not modele and vue<horizon+52.: _afficher()
	if not sol and pres<62.: _appui()
	if sol and pres>94.:
		sol.collision_layer=0
		sol.queue_free()
		sol=null
	if modele and vue>horizon+93.:
		modele.queue_free()
		modele=null

func bilan() -> Dictionary:
	return {"visible":modele!=null,"collision":sol!=null,"revers":source}
