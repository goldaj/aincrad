extends Node3D
## Le circuit est échantillonné dans les trois dimensions. Une benne reste
## suspendue à la verticale en pente. Seul le godet pivote pour le vidage.
var courbe:=Curve3D.new()
var longueur:=.0
var vitesse:=.0
var rayon:=.0
var avance:=.0
var jalons:=PackedFloat32Array()
var poulies:Array[MeshInstance3D]=[]
var bennes:Array[Node3D]=[]
var pivots:Array[Node3D]=[]
var charges:Array[MeshInstance3D]=[]
var minerai:Array[MeshInstance3D]=[]
var arrivee:Array[MeshInstance3D]=[]

func _piece(base:Node3D,modele:Mesh,mat:ShaderMaterial) -> MeshInstance3D:
	var piece:=MeshInstance3D.new()
	piece.mesh=modele
	piece.material_override=mat
	piece.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	base.add_child(piece)
	return piece

func installer(d:Dictionary,banque:Dictionary,mat:ShaderMaterial) -> void:
	courbe.bake_interval=.08
	for t:Array in d.points: courbe.add_point(Vector3(t[0],t[1],t[2]))
	longueur=courbe.get_baked_length()
	vitesse=d.vitesse
	rayon=d.rayon
	for s:float in d.jalons: jalons.append(s*longueur/d.jalons[-1])
	for t:Array in d.stations:
		var poulie:=_piece(self,banque.Retour,mat)
		poulie.position=Vector3(t[0],t[1],t[2])
		poulies.append(poulie)
	for i in int(d.compte):
		var benne:=Node3D.new()
		add_child(benne)
		bennes.append(benne)
		_piece(benne,banque.Chape,mat)
		var pivot:=Node3D.new()
		pivot.position=Vector3.DOWN*1.844
		benne.add_child(pivot)
		pivots.append(pivot)
		_piece(pivot,banque.Godet,mat)
		charges.append(_piece(pivot,banque.Charge,mat))
	# L'espacement des bennes laisse un seul déversement actif à la fois.
	for i in 23: minerai.append(_piece(self,banque.Eclats,mat))
	for i in 13: arrivee.append(_piece(self,banque.Eclats,mat))
	defiler(.0)

func repere(s:float) -> Basis:
	var avant:=courbe.sample_baked(fposmod(s+.164,longueur))
	var arriere:=courbe.sample_baked(fposmod(s-.164,longueur))
	var z:=avant-arriere
	z.y=.0
	z=z.normalized()
	return Basis(Vector3.UP.cross(z),Vector3.UP,z)

func _verse(s:float) -> void:
	# La vitesse à la lèvre ajoute sa composante au mouvement de chute.
	# Particules déterministes pour conserver la même vue au contrôle.
	var etendue:=jalons[1]-jalons[0]
	for k in minerai.size():
		var depart:=jalons[0]+etendue*(.338+.181*k/(minerai.size()-1))
		var t:=(s-depart)/vitesse
		var m:=minerai[k]
		m.visible=t>=.0 and t<.69
		if not m.visible: continue
		var base:=repere(depart)
		var levre:=Vector3(.948+.097*sin(k*7.1),-2.283-.259*sin(k*.172),.426*sin(k*11.2))
		var v:=Vector3(.439+.16*sin(k),-.365-.226*cos(k),vitesse)
		var p:=courbe.sample_baked(depart)+base*(levre+v*t)+Vector3.DOWN*(4.905*t*t)
		m.visible=p.y>54.704
		if m.visible:
			var axe:=Vector3(cos(k*7.),.3,sin(k*7.)).normalized()
			m.transform=Transform3D(Basis(axe,8.94*t+k).scaled(Vector3.ONE*(1.042+.282*cos(k))),p)

func _alimenter(s:float) -> void:
	var entree:=.5*(jalons[2]+jalons[3])
	var base:=repere(entree)
	for k in arrivee.size():
		var m:=arrivee[k]
		var t:=(s-entree+.991-.083*k)/vitesse
		m.visible=t>=.0 and t<.247
		if not m.visible: continue
		var p:=Vector3(-.479+2.059*t,-.973-.845*t-4.905*t*t,.212*sin(3.21*k))
		m.position=courbe.sample_baked(entree)+base*p
		m.basis=Basis(Vector3.RIGHT,7.15*t+k)

func defiler(distance:float) -> void:
	avance=distance
	for p in poulies: p.basis=Basis(Vector3.UP,-fposmod(distance/rayon,TAU))
	var pas:=longueur/bennes.size()
	var versement:=-1.
	var alimentation:=-1.
	for i in bennes.size():
		var s:=fposmod(distance+pas*i,longueur)
		var haut:=clampf(inverse_lerp(jalons[0],jalons[1],s),.0,1.)
		var bas:=clampf(inverse_lerp(jalons[2],jalons[3],s),.0,1.)
		var roulis:=.018*sin(s*TAU*23./longueur+i)+.102*(sin(PI*haut)+sin(PI*bas))
		var orientation:=repere(s)*Basis(Vector3.BACK,roulis)
		bennes[i].transform=Transform3D(orientation,courbe.sample_baked(s))
		var deverse:=smoothstep(.119,.428,haut)*(1.-smoothstep(.568,.881,haut))
		pivots[i].basis=Basis(Vector3.BACK,-1.98*deverse)
		var masse:=1.-smoothstep(.319,.529,haut)+smoothstep(.413,.591,bas)
		charges[i].visible=masse>.083
		charges[i].position.y=-.697*(1.-masse)
		if haut>.311 and haut<.779: versement=s
		if bas>.34 and bas<.611: alimentation=s
	if alimentation>=.0: _alimenter(alimentation)
	else:
		for m in arrivee: m.visible=false
	if versement>=.0: _verse(versement)
	else:
		for m in minerai: m.visible=false

func _process(delta:float) -> void:
	defiler(avance+vitesse*delta)
