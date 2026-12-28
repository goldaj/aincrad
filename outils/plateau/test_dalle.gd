extends SceneTree
## Sonder la voûte sur le seul noeud Dalle, sans charger les autres familles
## à portée maximale ni démarrer de rendu graphique.
const Prefs=preload("res://preferences.gd")
const Paysage=preload("res://paysage.gd")
const Dalle=preload("res://plateau/dalle.gd")
const Portees=preload("res://rendu/portees.gd")
var total:=0
var echecs:=PackedStringArray()

func _initialize() -> void:
	_run.call_deferred()

func _ok(vrai: bool, test: String) -> void:
	total+=1
	if not vrai: echecs.append(test)

func _run() -> void:
	if DisplayServer.get_name()!="headless":
		printerr("Lancer le contrôle de la voûte sans affichage.")
		quit(2)
		return
	var pref:=Prefs.new(true)
	var village:=Paysage.new()
	root.add_child(village)
	village.construire()
	village.regler(pref.donnees)
	var voute:Dalle=village.plateau.get_node("Dalle")
	_corniche(voute)
	var o:=pref.donnees.duplicate()
	for couple in [[750,0],[290,10],[290,190],[750,200],[750,400],[750,2000],[750,-1],
			[3000,500],[Portees.SANS_LIMITE,500],[Portees.SANS_LIMITE,-1],[750,0]]:
		o.horizon=couple[0]
		o.detail=couple[1]
		voute.regler(o)
		var d:=Portees.detail(o)
		var nom:=str(couple)
		_ok(voute.plafond.get_shader_parameter("limite")==o.horizon,"visibilité "+nom)
		_ok(is_equal_approx(voute.plafond.get_shader_parameter("plein_detail"),Portees.portee_shader(d)),"portée "+nom)
		_ok(voute.bandeau.get_shader_parameter("limite")==o.horizon and
			is_equal_approx(voute.bandeau.get_shader_parameter("plein_detail"),Portees.portee_shader(d)),"portée corniche "+nom)
		for p:Vector3 in [Dalle.CENTRE,Dalle.CENTRE+Vector3(575.9,82.,-565.),
				Dalle.CENTRE+Vector3(-4673.,2.,1763.),Dalle.CENTRE+Vector3(47000.,-700.,0.)]:
			# Comme le lecteur, borner uniquement le regard utilisé par l’index.
			var regard:=Portees.regard_des_secteurs(p,village.plateau.CENTRE,o.horizon)
			voute.suivre(regard,Vector3.ZERO,true)
			_sonder(voute,p,d,nom)
			await process_frame
		print("Voûte ",nom," à 47 km ",JSON.stringify(voute.bilan()))
	village.free()
	await process_frame
	print("Voûte, %d contrôles, %d échecs"%[total,echecs.size()])
	for message in echecs: printerr(message)
	quit(0 if echecs.is_empty() else 1)

func _corniche(v: Dalle) -> void:
	var maillage:=v.corniche.surface_get_arrays(0)
	var pos:PackedVector3Array=maillage[Mesh.ARRAY_VERTEX]
	var tri:PackedInt32Array=maillage[Mesh.ARRAY_INDEX]
	var joint:=0.
	var rayon:=0.
	var bas:=INF
	var passage:=0.
	for ligne in Dalle.LEVRE.size():
		var a:=ligne*(Dalle.DIVISIONS+1)
		var b:=a+Dalle.DIVISIONS
		var fin:=pos[a].rotated(Vector3.UP,-TAU/Dalle.TRONCONS)
		joint=maxf(joint,pos[b].distance_to(fin))
		for j in range(a,b+1):
			rayon=maxf(rayon,Vector2(pos[j].x,pos[j].z).length())
			bas=minf(bas,pos[j].y)
			if ligne==0: passage=maxf(passage,absf(pos[j].y-103.))
	var invalide:=0
	for k in range(0,tri.size(),3):
		var a:=pos[tri[k]]
		var b:=pos[tri[k+1]]
		var c:=pos[tri[k+2]]
		# Sens horaire dans Godot. Le dessous s'ouvre vers le bas,
		# le dernier lit vers l'extérieur dans la direction +X du pan.
		var normale:=(c-a).cross(b-a)
		if normale.length_squared()<.0001: invalide+=1
		var couche:=int(float(k)/(6*Dalle.DIVISIONS))
		if couche==5 and normale.y>=0.: invalide+=1
		if couche==11 and normale.x<=0.: invalide+=1
	_ok(joint<.002 and passage<.001,"raccord des consoles et retour à la dalle")
	_ok(bas>=90.4 and bas<94. and absf(rayon-Dalle.RAYON_VOUTE)<.001,"coupe extérieure")
	_ok(invalide==0 and tri.size()==6*Dalle.DIVISIONS*(Dalle.LEVRE.size()-1),"faces de la corniche")

func _ceinture(v: Dalle, oeil:Vector2, nom:String) -> void:
	var manques:=0
	for i in Dalle.TRONCONS:
		var azimut:=float(i)*TAU/Dalle.TRONCONS
		# Trois projections, dont les deux bords au départ des pans voisins.
		if not v.flancs.has(i):
			for decalage:float in [-.5,0.,.5]:
				var axe:=Vector2.from_angle(azimut+decalage*TAU/Dalle.TRONCONS)
				if oeil.distance_to(axe*4938.)<=v.horizon+92.: manques+=1
		else:
			var pan:MeshInstance3D=v.flancs[i].get_node_or_null("Corniche")
			if not pan or pan.mesh!=v.corniche or pan.material_override!=v.bandeau: manques+=1
	_ok(manques==0,"profil de rive "+nom)

func _sonder(v: Dalle, p: Vector3, d: float, nom: String) -> void:
	var oeil:=Vector2(p.x-Dalle.CENTRE.x,p.z-Dalle.CENTRE.z)
	nom+=str(p)
	_ceinture(v,oeil,nom)
	if d<=192.:
		_ok(v.ciel.mesh==v.voute_mobile and v.plaques.is_empty() and v.fines==0,"retour à la grille "+nom)
		return
	var manques:=0
	var fins:=0
	var voulu:=0
	for i in range(-Dalle.RANG,Dalle.RANG):
		for j in range(-Dalle.RANG,Dalle.RANG):
			var id:=Vector2i(i,j)
			var carre:=Rect2(Vector2(id)*Dalle.PLAQUE,Vector2.ONE*Dalle.PLAQUE)
			var origine:=Vector2.ZERO.clamp(carre.position,carre.end)
			if origine.length()>=Dalle.RAYON_VOUTE: continue
			var distance:=oeil.distance_to(oeil.clamp(carre.position,carre.end))
			var m:MeshInstance3D=v.plaques.get(id)
			if v.horizon==Portees.SANS_LIMITE or distance<=v.horizon+92.: voulu+=1
			if not m:
				if v.horizon==Portees.SANS_LIMITE or distance<=v.horizon+92.: manques+=1
				continue
			if m.mesh==v.voute_fine:
				fins+=1
				if m.mesh.size.x/(m.mesh.subdivide_width+1)!=3.: manques+=1
			elif distance<=d+76. or m.mesh!=v.voute_lisse: manques+=1
			if not m.visible or m.material_override!=v.plafond: manques+=1
	_ok(v.ciel.mesh==null and manques==0 and v.plaques.size()>=voulu,"couverture "+nom)
	_ok(fins==v.fines,"décompte des plaques "+nom)
	if d==Portees.SANS_LIMITE:
		_ok(fins==voulu and fins==v.plaques.size() and fins>240 and v.flancs.size()==112,"disque entier "+nom)
