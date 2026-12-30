extends RefCounted
## Petites fourches basses sur des arbres déjà implantés. Les sections
## tournent avec le rameau. Le tronc et ses greffes partagent le même vent.

const TIGE := Color(.214,.163,.098)
const MOUSSE := Color(.137,.209,.061)
const ECORCE := Vector2(5.,0.)
const FEUILLE := Vector2(46.,0.)

static func _sommet(outil:SurfaceTool,p:Vector3,uv:Vector2,teinte:Color,groupe:Vector2) -> void:
	outil.set_uv(uv)
	outil.set_uv2(groupe)
	outil.set_color(teinte)
	outil.add_vertex(p)

static func _fibre(outil:SurfaceTool,ligne:Array[Vector3],rayons:Array[float],n:int) -> void:
	var precedent:=PackedVector3Array()
	var u:=Vector3.RIGHT
	var h:=0.
	for i in ligne.size():
		var axe:=(ligne[mini(i+1,ligne.size()-1)]-ligne[maxi(i-1,0)]).normalized()
		u=(u-axe*u.dot(axe)).normalized()
		var v:=axe.cross(u)
		var actuel:=PackedVector3Array()
		for j in n:
			var a:=TAU*float(j)/float(n)
			var rayon:=rayons[i]*(1.+.096*cos(5.*a+.23*i)+.047*sin(3.*a-.14*i))
			actuel.append(ligne[i]+(u*cos(a)+v*sin(a))*rayon)
		if i:
			var k:=h+ligne[i].distance_to(ligne[i-1])
			for j in n:
				var p:=(j+1)%n
				var a:=float(j)/float(n)
				var b:=float(j+1)/float(n)
				var couleur:=TIGE.lerp(MOUSSE,.46+.393*sin(j*2.35))
				_sommet(outil,precedent[j],Vector2(a,h),couleur,ECORCE)
				_sommet(outil,actuel[j],Vector2(a,k),couleur,ECORCE)
				_sommet(outil,actuel[p],Vector2(b,k),couleur,ECORCE)
				_sommet(outil,precedent[j],Vector2(a,h),couleur,ECORCE)
				_sommet(outil,actuel[p],Vector2(b,k),couleur,ECORCE)
				_sommet(outil,precedent[p],Vector2(b,h),couleur,ECORCE)
			h=k
		precedent=actuel

static func _bourgeons(outil:SurfaceTool,sommet:Vector3,direction:Vector3,germe:int) -> void:
	for i in 9:
		var a:=float(germe)+2.4*i
		var rayon:=Vector3(cos(a),.25+.51*sin(1.7*a),sin(a)).normalized()
		var t:=float(i)*.111
		var pied:=sommet-direction*t*.29
		var pointe:=pied+.096*rayon+.031*direction
		var milieu:=pied.lerp(pointe,.476)+Vector3.UP*.011
		var cote:=rayon.cross(Vector3.UP).normalized()*.022
		var vert:=Color(.047,.154,.018).lerp(Color(.349,.481,.062),.51+.39*cos(a))
		for sens in [-1.,1.]:
			var q:Vector3=milieu+cote*sens
			_sommet(outil,pied,Vector2(.5,.0),MOUSSE,FEUILLE)
			_sommet(outil,pointe,Vector2(.5,1.),vert,FEUILLE)
			_sommet(outil,q,Vector2(.5+sens*.5,.436),vert,FEUILLE)

static func fourche(support:Node3D,monde:Node3D,peau:ShaderMaterial,pied:Vector2,axe:Vector3,bas:float,largeur:float,h:float,germe:int) -> void:
	var outil:=SurfaceTool.new()
	outil.begin(Mesh.PRIMITIVE_TRIANGLES)
	var o:=Vector3.UP*bas
	var u:=axe.rotated(Vector3.UP,.278*sin(germe*.91)).normalized()
	var v:=Vector3.UP
	var f:=Vector3.UP.cross(u)
	var a:=o+u*.17+v*.163+f*.024
	var b:=o+u*.31+v*.449+f*.063
	var c:=o+u*.461+v*.948+f*.182
	var d:=o+u*.681+v*1.41+f*.273
	var e:=o+u*.79+v*1.91+f*.194
	_fibre(outil,[o,a,b,c,d,e],[largeur,largeur*.805,largeur*.68,largeur*.534,largeur*.31,.029],14)
	_fibre(outil,[e,e+f*.378+v*.56,e+f*.418+v*.969],[.032,.021,.001],6)
	_fibre(outil,[b,b+f*.166+v*.102,b+f*.26+v*.367+u*.113],[.036,.022,.0004],8)
	for s in [-1,1]:
		var depart:=c if s>0 else d
		var q:Vector3=depart+f*.31*s+u*.23+v*.25
		var r:Vector3=q+v*.33+u*.167+f*.23*s
		_fibre(outil,[depart,q,r],[.043,.021,.0005],7)
		_bourgeons(outil,r,(r-q).normalized(),germe+s)
	_monter(support,monde,peau,pied,h,outil)

static func tilleul(support:Node3D,monde:Node3D,peau:ShaderMaterial,pied:Vector2) -> void:
	# Jonction entre le tilleul du semis et les treize bouquets du Verger.
	# Tracé métrique de bati_tilleul.tilleul. Le bas des fourches est
	# immergé dans le bois et le haut se prolonge à l'intérieur des branches.
	var outil:=SurfaceTool.new()
	outil.begin(Mesh.PRIMITIVE_TRIANGLES)
	for i in 13:
		var a:=TAU*(i+.083*sin(i*1.7))/13.
		var dir:=Vector3(cos(a),0.,sin(a))
		var cote:=Vector3.UP.cross(dir)
		var noeud:=dir*1.739+Vector3(.895,4.981+.884*cos(a*3.),-.196)
		var r:=3.951+1.403*absf(dir.x)+.93*sin(7.*a)
		var y:=8.783+.638*sin(3.*a+.5)+1.23*absf(dir.x)
		var bout:=dir*(.643*r)+Vector3(.468,y-2.14,-.134)
		var racine:=Vector3(.219,1.544+.469*sin(a*7.),.016)
		var axe:=racine.lerp(noeud,.51)+Vector3(.123,.226,-.093)-dir*.31
		var coude:=axe.lerp(noeud,.51)+cote*.213*sin(3.*a)
		var pointe:=noeud.lerp(bout,.309)
		_fibre(outil,[racine,axe,coude,noeud,pointe],[.167,.176,.163,.149,.112],10)
		var vrille:=coude+dir*.214+cote*.181+Vector3.UP*.481
		var fin:=vrille+cote*.492+dir*.081+Vector3.UP*.721
		_fibre(outil,[coude,vrille,fin],[.067,.046,.006],8)
		_bourgeons(outil,fin,(fin-vrille).normalized(),i+118)
	_monter(support,monde,peau,pied,13.599,outil)

static func _monter(support:Node3D,monde:Node3D,peau:ShaderMaterial,pied:Vector2,h:float,outil:SurfaceTool) -> void:
	outil.index()
	outil.generate_normals()
	var lot:=MultiMesh.new()
	lot.transform_format=MultiMesh.TRANSFORM_3D
	lot.use_custom_data=true
	lot.mesh=outil.commit()
	lot.instance_count=1
	var position:=Vector3(pied.x,0.,pied.y)
	position.y=monde.altitude(position)
	lot.set_instance_transform(0,Transform3D(Basis.IDENTITY,position))
	lot.set_instance_custom_data(0,Color(1.,1.,1.,h))
	var groupe:=MultiMeshInstance3D.new()
	groupe.multimesh=lot
	groupe.material_override=peau
	groupe.extra_cull_margin=.66
	groupe.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
	support.add_child(groupe)
