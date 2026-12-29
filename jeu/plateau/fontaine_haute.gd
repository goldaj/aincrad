extends "res://rendu/fontaine.gd"
## Tolbana. Chaque vasque a son lit de pierre et sa propre surface.
## Les gouttelettes et l'échelle 1,56 sont communes aux deux places du bourg.

func _bassins() -> void:
	var st:=SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	st.set_normal(Vector3.UP)
	st.set_uv(Vector2.ZERO)
	for g: Vector3 in [Vector3(3.873,1.023,1.153),Vector3(1.195,3.762,.267)]:
		var segments:=24 if g.x>2 else 8
		for i in 96:
			var a:=Vector3(cos(i*TAU/96),0,sin(i*TAU/96))
			var b:=Vector3(cos((i+1)*TAU/96),0,sin((i+1)*TAU/96))
			for j in segments:
				var p:=Vector3.UP*g.y
				var x:=lerpf(g.z,g.x,j/float(segments))
				var y:=lerpf(g.z,g.x,(j+1.)/segments)
				for v in [a*x,a*y,b*y,b*y,b*x,a*x]:
					st.add_vertex((p+v)/1.56)
	_surface("Bassin et vasque",st,nappes)

func _point(st: SurfaceTool,u:Vector3,v:Vector3,t:float,angle:float) -> void:
	# La vitesse à l'arrivée accélère le filet et en réduit la section.
	var versant:=.128-5.644*t
	var centre:=u*(1.384+1.23*t)+Vector3.UP*(3.708+.128*t-2.822*t*t)
	var tangente:=(u*1.23+Vector3.UP*versant).normalized()
	var normal:=v*cos(angle*TAU)+tangente.cross(v)*sin(angle*TAU)
	var r:=.049*sqrt(1.231/sqrt(1.513+versant*versant))
	st.set_uv(Vector2(angle,t))
	st.set_normal(normal)
	st.add_vertex((centre+normal*r)/1.56)

func _gerbe(st:SurfaceTool,u:Vector3,v:Vector3,t:float,a:float,k:int) -> void:
	var h:=1.456+.212*sin(3.*k)
	var rayon:=.55+.24*cos(7.*k)
	var elevation:=4.87+h*t-t*t*(h+1.137)
	var centre:=u*(.029+rayon*t)+Vector3.UP*elevation
	var tangent:=(u*rayon+Vector3.UP*(h-(h+1.137)*t*2.)).normalized()
	var normale:=v*cos(a*TAU)+tangent.cross(v)*sin(a*TAU)
	var r:=lerpf(.044,.018,t)
	st.set_uv(Vector2(a,t))
	st.set_normal(normale)
	st.add_vertex((centre+normale*r)/1.56)

func _verse() -> void:
	var st:=SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var coins:=[Vector2(0,0),Vector2(1,0),Vector2(1,1),Vector2(1,1),Vector2(0,1),Vector2(0,0)]
	for i in BOUCHES:
		var u:=Vector3(cos(i*TAU/BOUCHES),0,sin(i*TAU/BOUCHES))
		var v:=u.cross(Vector3.UP)
		for j in 28:
			for k in 9:
				for pair: Vector2 in coins:
					_point(st,u,v,(j+pair.x)/28.,(k+pair.y)/9.)
				for pair: Vector2 in coins:
					_gerbe(st,u,v,(j+pair.x)/28.,(k+pair.y)/9.,i)
	# Filet central, seconde chute plus fine que les jets extérieurs.
	for j in 28:
		for i in 15:
			for pair: Vector2 in coins:
				var t:float=(j+pair.x)/28.
				var a:float=(i+pair.y)/15.
				var n:=Vector3(cos(a*TAU),0,sin(a*TAU))
				var r:=.093-.045*sin(t*PI)+.028*smoothstep(.86,.95,t)-.12*smoothstep(.97,1.,t)
				st.set_normal(n)
				st.set_uv(Vector2(a,1.-t))
				st.add_vertex((n*r+Vector3.UP*(4.887+1.641*t))/1.56)
	_surface("Gerbe et rejaillissements",st,filets)
