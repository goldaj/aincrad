@abstract
extends RefCounted
## Secteurs centrés sur le repère du plan. En vol, conserver séparément les
## contacts sous le joueur et sous la caméra en prévision du retour au sol.
const Portees=preload("res://rendu/portees.gd")
var plan:Dictionary
var salle:Node3D
var flux:FileAccess
var soleil:DirectionalLight3D
var terre:=ShaderMaterial.new()
var eau:=ShaderMaterial.new()
var plafond:=ShaderMaterial.new()
var climat:Environment
var actifs:Dictionary={}
var couche:=0
var portee:=0.
var detail:=0.
var capture:=false
var vue:=Vector3.INF
var marche:=Vector3.INF
var brume:Color
var profondeur:=0.
var courbe:=1.
var heure:=0.
var lectures:=0
var nb_appuis:=0

@abstract func _lire(cle:int) -> Dictionary
@abstract func _contacts(d:Dictionary,a:Vector3,b:Vector3) -> void
@abstract func _bois(d:Dictionary,finesse:int) -> void

func _volume(parent:Node3D,modele:Mesh,mat:Material) -> MeshInstance3D:
	var m:=MeshInstance3D.new()
	m.mesh=modele
	m.material_override=mat
	m.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	parent.add_child(m)
	return m

func _retirer_appuis(d:Dictionary) -> void:
	if not d.corps: return
	d.noeud.remove_child(d.corps)
	d.corps.queue_free()
	d.corps=null
	d.troncs.clear()
	nb_appuis-=1

func _autour(q:Vector3,rayon:float,cibles:Dictionary) -> void:
	var pas:=float(plan.taille)
	var largeur:=int(plan.cote)
	var demi:=pas*largeur*.5
	var point:=Vector2(q.x,q.z)
	var i0:=maxi(0,floori((q.x-rayon+demi)/pas))
	var i1:=mini(largeur-1,floori((q.x+rayon+demi)/pas))
	var j0:=maxi(0,floori((q.z-rayon+demi)/pas))
	var j1:=mini(largeur-1,floori((q.z+rayon+demi)/pas))
	for j in range(j0,j1+1):
		for i in range(i0,i1+1):
			var bas:=Vector2(i*pas-demi,j*pas-demi)
			var dist:=point.distance_to(point.clamp(bas,bas+Vector2.ONE*pas))
			if dist<=rayon:
				var cle:=j*largeur+i
				cibles[cle]=minf(dist,cibles.get(cle,INF))

func _secteurs(oeil:Vector3,pied:Vector3,force:bool) -> void:
	if not force and vue.distance_squared_to(oeil)<100. and marche.distance_squared_to(pied)<100.: return
	vue=oeil
	marche=pied
	var proches:={}
	_autour(oeil,minf(portee+44.,12000.) if capture else 44.,proches)
	_autour(pied,44.,proches)
	for cle:int in proches:
		var d:Dictionary=actifs[cle] if actifs.has(cle) else _lire(cle)
		if d.is_empty(): continue
		var distance:float=proches[cle]
		if distance<43.: _contacts(d,oeil,pied)
		elif distance>70.: _retirer_appuis(d)
		if capture: _bois(d,2 if distance<detail else (1 if distance<maxf(305.,detail) else 0))
	for cle:int in actifs.keys():
		if proches.has(cle): continue
		var d:Dictionary=actifs[cle]
		_retirer_appuis(d)
		salle.remove_child(d.noeud)
		d.noeud.queue_free()
		actifs.erase(cle)
