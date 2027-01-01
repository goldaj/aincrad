extends RefCounted
## Coupes d'atelier en mètres sur une polyligne XZ. L'altitude facultative
## sert à placer la sonde au bon niveau. Le jeu cherche ensuite l'appui réel.
## Même abscisse en plan pour la vue, la cote et le nom de la capture.
var _points:=PackedVector3Array()
var _cumuls:=PackedFloat64Array()
var longueur:=.0


func preparer(trace:Array,cotes:Dictionary={},exiger_cotes:bool=false) -> bool:
	_points.clear()
	_cumuls.clear()
	longueur=.0
	var mesurer:=exiger_cotes or not cotes.is_empty()
	if trace.size()<2 or (mesurer and cotes.size()!=trace.size()): return false
	for i in trace.size():
		var xy:Array=trace[i]
		if xy.size()<2: return false
		var h:=.0
		if mesurer:
			# Les clés JSON sont des chaînes. Les tests construits en mémoire
			# peuvent aussi conserver leurs indices entiers.
			var valeur:Variant=cotes.get(str(i),cotes.get(i))
			if typeof(valeur) not in [TYPE_INT,TYPE_FLOAT]: return false
			h=float(valeur)
		var p:=Vector3(xy[0],h,xy[1])
		if not p.is_finite(): return false
		if not _points.is_empty():
			var delta:=p-_points[-1]
			var pas:=Vector2(delta.x,delta.z).length()
			if pas==.0:
				if delta.y!=.0: return false
				continue
			longueur+=pas
		_points.append(p)
		_cumuls.append(longueur)
	return longueur>.0


func position_a(d:float) -> Vector3:
	if d<=.0: return _points[0]
	if d>=longueur: return _points[-1]
	var i:=_cumuls.bsearch(d)
	return _points[i-1].lerp(_points[i],inverse_lerp(_cumuls[i-1],_cumuls[i],d))


func direction(d:float,angle:float=.0,retour:bool=false,devant:float=12.,derriere:float=4.) -> Vector2:
	# La lucarne s'inverse elle aussi au retour. Pour une boucle plus courte
	# que la visée, se rabattre sur la tangente locale.
	var sens:float=-1. if retour else 1.
	var delta:=position_a(d+sens*devant)-position_a(d-sens*derriere)
	var axe:=Vector2(delta.x,delta.z)
	if axe.length_squared()<.000001:
		var i:=clampi(_cumuls.bsearch(d,retour),1,_points.size()-1)
		delta=_points[i]-_points[i-1]
		axe=Vector2(delta.x,delta.z)*sens
	return axe.normalized().rotated(angle)
