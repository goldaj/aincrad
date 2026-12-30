extends "res://rendu/fontaine.gd"
## Tolbana. Chaque vasque a son lit de pierre et sa propre surface.
## Les gouttelettes et l'échelle 1,56 sont communes aux deux places du bourg.

func initialiser(profil:Dictionary,bruit:Texture2D) -> void:
	super.initialiser(profil,bruit)
	# Le voile du tilleul lit la couleur opaque avec une priorité de 1.
	# Écrire ensuite l'eau, ses filets et ses gouttes dans cet ordre.
	nappes.render_priority=2
	filets.shader=preload("res://plateau/jet_tilleul.gdshader")
	filets.set_shader_parameter("bruit",bruit)
	filets.render_priority=3
	perles.render_priority=4

func _ecume() -> void:
	super._ecume()
	# Un seul lot de gouttes pour les deux vasques. Les impacts des jets
	# supérieurs suivent le rayon de _gerbe à t=1. Les huit sorties du
	# bas gardent des gouttes, y compris au premier niveau de détail.
	var lot:=gouttes.multimesh
	for i in lot.instance_count:
		var j:=i%BOUCHES
		var tranche:=i%(BOUCHES*5)
		if tranche<2*BOUCHES or tranche>=3*BOUCHES: continue
		var point:=lot.get_instance_transform(i).origin
		var direction:=Vector3(point.x,0.,point.z).normalized()
		var centre:=direction*(.029+_rayon_haut(j))+Vector3.UP*3.762
		lot.set_instance_transform(i,Transform3D(Basis.IDENTITY.scaled(Vector3.ONE*.642),centre/1.56))
	# Volume englobant des deux étages d'eau, rejaillissements compris.
	gouttes.custom_aabb=AABB(Vector3(-2.39,.602,-2.39),Vector3(4.78,2.1,4.78))

func _rayon_haut(k:int) -> float:
	return .55+.24*cos(7.*k)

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

func _point(st: SurfaceTool,u:Vector3,v:Vector3,t:float,angle:float,halo:=false) -> void:
	# La vitesse à l'arrivée accélère le filet et en réduit la section.
	# Débit légèrement variable, à arrivée fixe. Pour une durée de vol
	# T, la pesanteur vaut 9,81 T² / 2 dans ce temps normalisé.
	var sortie:=.147+.096*(u.x*u.z+u.x-.497*u.z)
	var chute:=2.694+sortie
	var versant:=sortie-2.*chute*t
	var centre:=u*(1.384+1.23*t)+Vector3.UP*(3.708+sortie*t-chute*t*t)
	var tangente:=(u*1.23+Vector3.UP*versant).normalized()
	var normal:=v*cos(angle*TAU)+tangente.cross(v)*sin(angle*TAU)
	var r:=.054*sqrt(1.23/sqrt(1.5129+versant*versant))
	r*=1.+.118*t*cos(3.*angle*TAU+13.*t+u.z*3.)
	if halo: r=.123+.173*t+.027*sin(u.x*4.+t*7.)
	st.set_uv(Vector2(angle+(2. if halo else 0.),t))
	st.set_normal(normal)
	st.add_vertex((centre+normal*r)/1.56)

func _gerbe(st:SurfaceTool,u:Vector3,v:Vector3,t:float,a:float,k:int,halo:=false) -> void:
	var h:=1.673+.423*sin(3.*k)
	var rayon:=_rayon_haut(k)
	var elevation:=4.87+h*t-t*t*(h+1.137)
	var centre:=u*(.029+rayon*t)+Vector3.UP*elevation
	var tangent:=(u*rayon+Vector3.UP*(h-(h+1.137)*t*2.)).normalized()
	var normale:=v*cos(a*TAU)+tangent.cross(v)*sin(a*TAU)
	var r:=lerpf(.061,.026,t)
	if halo: r=.116+.064*t
	st.set_uv(Vector2(a+(2. if halo else 0.),t))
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
		# Voile de gouttelettes entraînées avec le jet, dans le même lot.
		for j in 17:
			for k in 6:
				for pair: Vector2 in coins:
					_point(st,u,v,(j+pair.x)/17.,(k+pair.y)/6.,true)
				for pair: Vector2 in coins:
					_gerbe(st,u,v,(j+pair.x)/17.,(k+pair.y)/6.,i,true)
	# Filet central, vu de derrière et du haut du beffroi.
	for j in 28:
		for i in 15:
			for pair: Vector2 in coins:
				var t:float=(j+pair.x)/28.
				var a:float=(i+pair.y)/15.
				var n:=Vector3(cos(a*TAU),0,sin(a*TAU))
				var r:=.136-.051*sin(t*PI)+.062*smoothstep(.75,.959,t)-.197*smoothstep(.964,1.,t)
				st.set_normal(n)
				st.set_uv(Vector2(a,1.-t))
				st.add_vertex((n*r+Vector3.UP*(4.887+1.641*t))/1.56)
	_surface("Gerbe et rejaillissements",st,filets)
