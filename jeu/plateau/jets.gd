extends RefCounted
## Chaque rangée emploie la même trajectoire à 9,81 m/s². V est le temps
## de vol en secondes, pour que le filet accélère en retombant dans l'eau.

static func couronne(grille: SurfaceTool, indice: int, centre: Vector3, n: int, phase: float,
		r: float, y: float, vx: float, vy: float, duree: float, rayon: float, perte: float) -> int:
	for i in n:
		var a:=i*TAU/n+phase
		var v:=Vector3(cos(a),0.,sin(a))
		var w:=Vector3(-v.z,0.,v.x)
		for j in 17:
			var t:=duree*j/16.
			var debut:=centre+v*(r+vx*t)+Vector3.UP*(y+vy*t-4.905*t*t)
			var normale:=(v*(9.81*t-vy)+Vector3.UP*vx).normalized()
			for k in 7:
				var q:=k*TAU/6.
				var direction:=normale*cos(q)+w*sin(q)
				grille.set_uv(Vector2(float(k)/6.,t))
				grille.set_normal(direction)
				grille.add_vertex(debut+direction*(rayon-perte*t))
			if j==0: continue
			for k in 6:
				var p:=indice+(17*i+j-1)*7+k
				for id in [p,p+7,p+1,p+1,p+7,p+8]: grille.add_index(id)
	return indice+17*n*7
