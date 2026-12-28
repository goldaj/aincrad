extends "res://plateau/ensembles.gd"
## Les coordonnées du plateau et le profil de chaque travée sont communs au
## maillage Blender, aux rayons du marcheur et à la sélection des atterrissages.
const MAILLE := 160.
const RETRAIT := 91.
var liste: Array
var cases: Dictionary = {}
var arche: Dictionary = {}

func initialiser(lieu: Node3D) -> void:
	name="Ouvrages"
	dossier="res://art/ouvrages/"
	monde=lieu
	var brut: Dictionary=monde._json("ouvrages")
	if brut.get("format","")!="aincrad.ouvrages/1":
		erreurs+=1
		push_error("Tabliers incompatibles")
		return
	liste=brut.tabliers
	for d: Dictionary in liste:
		var azimut:=float(d.a)
		d.centre=Vector2(d.x,d.z)
		d.sens=Vector2.from_angle(azimut)
		d.rayon=.5*sqrt(d.longueur*d.longueur+d.largeur*d.largeur)+2.
		# La rive détaillée comprend le début de la piste, avant le bois.
		if d.genre=="jetee": d.rayon+=12.
		if d.genre=="pilotis": d.rayon+=6.
		if d.has("marches"):
			arche=d
			arche.appuis=_nez(d.marches)
			d.rayon=maxf(d.rayon,-d.marches[0][0]+2.)
		d.pied=Transform3D(Basis(Vector3.UP,-azimut),Vector3(d.x,d.profil[0],d.z))
		var lot:=str(d.genre)
		if lot=="ville": lot="pierre_"+str(floori(d.variante/3.))
		elif lot in ["jetee","amarre"]: lot="amarrages"
		d.banque=lot
		var m:=Vector2.ONE*float(d.rayon)
		var a:=Vector2i(((d.centre-m)/MAILLE).floor())
		var b:=Vector2i(((d.centre+m)/MAILLE).floor())
		for j in range(a.y,b.y+1):
			for i in range(a.x,b.x+1):
				var cle:=Vector2i(i,j)
				if not cases.has(cle): cases[cle]=[]
				cases[cle].append(d)

func _travee(p: Vector3) -> Dictionary:
	var a:=Vector2(p.x,p.z)
	var cle:=Vector2i((a/MAILLE).floor())
	if cases.has(cle):
		for d: Dictionary in cases[cle]:
			var delta:Vector2=a-d.centre
			if absf(delta.dot(d.sens))<=d.longueur*.5 and absf(delta.cross(d.sens))<=d.largeur*.5:
				return d
	return {}

func _niveau(p: Vector3,d: Dictionary) -> float:
	var delta:Vector2=Vector2(p.x,p.z)-d.centre
	return _profil(d,delta.dot(d.sens))

func _profil(d: Dictionary,x: float) -> float:
	var v:Array=d.profil
	var n:float=(x/d.longueur+.5)*(v.size()-1)
	var i:=clampi(floori(n),0,v.size()-2)
	return lerpf(v[i],v[i+1],n-i)

# Le talon d'une capsule ne peut pas suivre une arête vive sans décoller
# brièvement. Seuls les 18 cm de chaque côté du nez sont biseautés pour
# l'appui. Le centre de chaque dalle garde exactement sa hauteur Blender.
func _nez(marches: Array) -> Array:
	var appuis:=[]
	var fin:=-INF
	for i in marches.size():
		var a:Array=marches[i]
		var bord:float=a[0]+a[1]
		var y:float=a[3]
		var suite:=i+1<marches.size() and absf(marches[i+1][0]-bord)<.01
		var bas:float=marches[i+1][3] if suite else y-.156
		appuis.append([maxf(a[0],fin),bord-.18,y,y,a[2]])
		fin=bord+.18
		appuis.append([bord-.18,fin,y,bas,a[2]])
	return appuis

func escalier(p: Vector3) -> float:
	if arche.is_empty() or p.z<2489. or p.z>2537.: return -INF
	var delta:=Vector2(p.x,p.z)-Vector2(arche.centre)
	var x:float=delta.dot(arche.sens)
	var axe:float=absf(delta.cross(arche.sens))
	if x> -12. or x< -44. or axe>2.: return -INF
	for a in arche.appuis:
		if x>=a[0] and x<a[1] and axe<=a[4]*.5: return lerpf(a[2],a[3],(x-a[0])/(a[1]-a[0]))
	return -INF

func tablier(p: Vector3) -> float:
	var d:=_travee(p)
	return escalier(p) if d.is_empty() else _niveau(p,d)

func matiere(p: Vector3) -> String:
	if absf(escalier(p)-p.y)<.146: return "pierre"
	var d:=_travee(p)
	if d.is_empty() or absf(_niveau(p,d)-p.y)>.145: return ""
	return "pierre" if d.genre in ["ville","arche","jardin"] else "bois"

func _mur(parent: Node3D, p: Vector3, taille: Vector3, angle:=0.) -> void:
	var volume:=CollisionShape3D.new()
	var forme:=BoxShape3D.new()
	forme.size=taille
	volume.shape=forme
	volume.position=p
	volume.rotation.z=angle
	parent.add_child(volume)

func _quai(parent: Node3D, d: Dictionary, p: Vector3, taille: Vector3) -> void:
	p.y+=_profil(d,p.x)-float(d.profil[0])
	_mur(parent,p,taille)

func _voute(parent: Node3D,d: Dictionary) -> void:
	# L'intrados a une épaisseur. Les claveaux ne sont ni un second
	# plancher ni une barrière horizontale sous le tablier.
	var coupe:Dictionary=d.voute
	var blocs:=int(coupe.blocs)
	var rayon:float=coupe.axe-coupe.retrait
	var rive:float=d.largeur*.5-coupe.rive
	var zero:=float(d.profil[0])
	var avant:=PackedVector3Array()
	for i in range(blocs+1):
		var a:=PI*i/blocs
		var x:=-cos(a)*rayon
		var y:=_profil(d,x)-zero
		var bas:=y+lerpf(coupe.bas,coupe.clef,sin(a))
		var coupe_i:=PackedVector3Array([Vector3(x,bas,-rive),Vector3(x,bas,rive),
				Vector3(x,y-.18,-rive),Vector3(x,y-.18,rive)])
		if i>0:
			var forme:=ConvexPolygonShape3D.new()
			forme.points=avant+coupe_i
			var volume:=CollisionShape3D.new()
			volume.shape=forme
			parent.add_child(volume)
		avant=coupe_i
	for k in [-1.,1.]:
		var debut:float=k*rayon
		var fin:float=k*(d.longueur*.5+.085)
		var x:=.5*(debut+fin)
		var y:=.5*(_profil(d,debut)+_profil(d,fin))-zero
		var angle:=atan((_profil(d,fin)-_profil(d,debut))/(fin-debut))
		_mur(parent,Vector3(x,y-2.36,0.),Vector3(absf(fin-debut),3.98,d.largeur-.18),angle)
		for cote in [-1.,1.]:
			x=k*coupe.axe
			_mur(parent,Vector3(x,_profil(d,x)-zero-2.78,cote*(d.largeur*.5-.19)),Vector3(1.05,4.87,.97))

func _obstacles(d: Dictionary) -> Node3D:
	var racine:=Node3D.new()
	racine.name=d.nom
	racine.transform=d.pied
	var sol:=StaticBody3D.new()
	sol.collision_layer=1
	sol.collision_mask=0
	var bords:=StaticBody3D.new()
	bords.collision_layer=2
	bords.collision_mask=0
	var v: Array=d.profil
	var l:=float(d.longueur)
	var w:=float(d.largeur)
	var pas:=l/(v.size()-1)
	# Sur les boulevards de 22 m, un triangle très allongé laissait parfois
	# la capsule descendre de 6 cm sur un pas. Garder les sections, la pente
	# et un seul corps de collision. Contrôler avec --controle --boulevards.
	var bandes:=4 if w>4.*pas else 1
	var triangles:=PackedVector3Array()
	var quai:bool=d.genre in ["jetee","amarre"]
	for i in range(v.size()-1):
		var a:=Vector3(-l*.5+pas*i,v[i]-v[0],0.)
		var b:=Vector3(-l*.5+pas*(i+1),v[i+1]-v[0],0.)
		for j in bandes:
			var u:=Vector3.BACK*(w*j/bandes-w*.5)
			var t:=Vector3.BACK*(w*(j+1)/bandes-w*.5)
			triangles.append_array(PackedVector3Array([a+u,b+u,a+t,a+t,b+u,b+t]))
		if quai: continue
		var haut:=1.066 if d.genre=="ville" else .89
		var epaisseur:=.5 if d.genre=="ville" else .384 if d.genre=="arche" else .248
		for k in [-1,1]:
			var milieu:Vector3=(a+b)*.5+Vector3(0.,haut*.44,(w*.5-.165)*k)
			_mur(bords,milieu,Vector3(a.distance_to(b)+.01,haut*1.14,epaisseur),atan2(b.y-a.y,pas))
	if d.has("marches"):
		var volees:=StaticBody3D.new()
		volees.collision_layer=4
		volees.collision_mask=0
		var seuils:=PackedVector3Array()
		for q in d.appuis:
			var amont:=Vector3(q[0],q[2]-v[0],0.)
			var aval:=Vector3(q[1],q[3]-v[0],0.)
			var cote:=Vector3(0.,0.,q[4]*.5)
			seuils.append_array(PackedVector3Array([amont-cote,aval-cote,amont+cote,amont+cote,aval-cote,aval+cote]))
		var corps_marche:=CollisionShape3D.new()
		var appui:=ConcavePolygonShape3D.new()
		appui.set_faces(seuils)
		corps_marche.shape=appui
		volees.add_child(corps_marche)
		racine.add_child(volees)
	if d.has("voute"):
		_voute(bords,d)
	if quai:
		for p in d.pilotis:
			_quai(bords,d,Vector3(p[0],.21,p[1]),Vector3(.32,.43,.32))
		if d.genre=="jetee":
			if d.variante==0:
				_quai(bords,d,Vector3(5.67,1.,1.265),Vector3(5.21,2.06,.25))
				_quai(bords,d,Vector3(-4.123,.32,-1.05),Vector3(.58,.64,.86))
			else:
				_quai(bords,d,Vector3(-13.26,1.,2.41),Vector3(4.93,2.06,.25))
				_quai(bords,d,Vector3(-5.695,.32,1.62),Vector3(1.34,.64,.86))
				_quai(bords,d,Vector3(13.14,.32,-1.68),Vector3(.58,.64,.86))
				for x in [13.51,21.62]:
					_quai(bords,d,Vector3(x,1.,2.42 if x<16. else -2.445),Vector3(.22,2.14,.22))
	var volume:=CollisionShape3D.new()
	var forme:=ConcavePolygonShape3D.new()
	forme.set_faces(triangles)
	volume.shape=forme
	sol.add_child(volume)
	racine.add_child(sol)
	racine.add_child(bords)
	add_child(racine)
	apports+=1
	return racine

func regler(o: Dictionary) -> void:
	horizon=float(o.horizon)
	detail=Portees.etendre([75.,92.,128.,193.,271.][Portees.niveau(o)],o)
	regard=Vector2.INF

func suivre(oeil: Vector3, pied: Vector3, force:=false) -> void:
	var vue:=Vector2(oeil.x,oeil.z)
	var sol:=Vector2(pied.x,pied.z)
	if not force and attentes.is_empty() and regard.distance_squared_to(vue)<49. and marche.distance_squared_to(sol)<49.:
		return
	regard=vue
	marche=sol
	var demandes:={}
	for nom: String in attentes.keys():
		_charger(nom,false)
	for d: Dictionary in liste:
		var id:=str(d.nom)
		var besoin:float=sol.distance_to(d.centre)-d.rayon
		if besoin<260. and not corps.has(id):
			corps[id]=_obstacles(d)
		if besoin>318. and corps.has(id):
			var racine:Node3D=corps[id]
			for b:StaticBody3D in racine.get_children(): b.collision_layer=0
			racine.queue_free()
			corps.erase(id)
			restitutions+=1
		var distance:float=vue.distance_to(d.centre)-d.rayon
		if distance>horizon+RETRAIT:
			if objets.has(id):
				objets[id].queue_free()
				objets.erase(id)
				sorties+=1
			continue
		demandes["silhouettes"]=true
		var pres:=distance<detail+12.
		if distance<detail+RETRAIT:
			demandes[d.banque]=true
			_charger(d.banque,force and pres)
		if distance>horizon+12. and not objets.has(id):
			_charger("silhouettes",false)
			continue
		var lot:=str(d.banque) if pres and banques.has(d.banque) else "silhouettes"
		_charger(lot,force)
		if not banques.has(lot): continue
		if not banques[lot].has(id):
			_erreur(id)
			return
		var obj:MeshInstance3D=objet(d)
		var maille:Mesh=banques[lot][id]
		if obj.mesh!=maille:
			obj.mesh=maille
			obj.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if pres else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	for nom in banques.keys():
		if not demandes.has(nom): banques.erase(nom)

func objet(d: Dictionary) -> MeshInstance3D:
	if objets.has(d.nom): return objets[d.nom]
	var obj:=MeshInstance3D.new()
	obj.name="Vue_"+str(d.nom)
	obj.transform=d.pied
	obj.material_override=monde.enduit
	obj.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	objets[d.nom]=obj
	add_child(obj)
	entrees+=1
	return obj

func bilan() -> Dictionary:
	return {"ouvrages":objets.size(),"appuis":corps.size(),"banques":banques.size(),
			"attentes":attentes.size(),"entrees":entrees,"sorties":sorties,"erreurs":erreurs,
			"apports":apports,"restitutions":restitutions}
