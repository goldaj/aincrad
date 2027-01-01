extends RefCounted
## N’examiner que les tronçons proches, à leur cote de fabrication.
const PAS=48.
var cases:Dictionary={}

func cle(q:Vector2) -> Vector2i:
	return Vector2i((q/PAS).floor())

func indexer(profils:Dictionary) -> void:
	cases.clear()
	for numero in profils:
		var voie:Array=profils[numero]
		for i in range(1,voie.size()):
			var p:Array=voie[i-1]
			var q:Array=voie[i]
			var a:=Vector2(p[0],p[2])
			var b:=Vector2(q[0],q[2])
			var largeur:=maxf(p[3],q[3])
			var rayon:=Vector2.ONE*largeur
			var debut:=cle(a.min(b)-rayon)
			var fin:=cle(a.max(b)+rayon)
			var troncon:=[int(numero),a,b-a,p[1],q[1],largeur*largeur,maxf(p[4],q[4])]
			for x in range(debut.x,fin.x+1):
				for z in range(debut.y,fin.y+1):
					var k:=Vector2i(x,z)
					if not cases.has(k): cases[k]=[]
					cases[k].append(troncon)

func voie(position:Vector3) -> int:
	var p:=Vector2(position.x,position.z)
	var ici:=cle(p)
	if not cases.has(ici): return -1
	var id:=-1
	var meilleur:=INF
	for t:Array in cases[ici]:
		var depart:Vector2=t[1]
		var axe:Vector2=t[2]
		var u:=clampf(axe.dot(p-depart)/maxf(axe.length_squared(),.00001),.0,1.)
		var d:=p.distance_squared_to(depart+axe*u)
		if d>t[5] or d>=meilleur: continue
		var h:=position.y-lerpf(t[3],t[4],u)
		if h<-.65 or h>t[6]: continue
		id=t[0]
		meilleur=d
	return id
