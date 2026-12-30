extends RefCounted
## Relais des modèles d’Horunka sur les sols déjà triangulés des autres
## plateaux. Une graine conserve sa pose, sa couleur et ses niveaux de détail.
const Flore=preload("res://plateau/flore.gd")
const Portees=preload("res://rendu/portees.gd")
const BANDES=[Flore.ARBRE,Flore.BOIS,Flore.LOIN,Flore.SOL,Flore.TALUS,Flore.SOL+10,Flore.TALUS+10]
var origine:Node
var matieres:Dictionary={}
var noms:Array
var arbres:int
var fin_pierres:int
var ombres:=0
var portee:=0.
var detail:=0.
var limite:=0.

func charger(flore:Node,d:Dictionary) -> void:
	origine=flore
	noms=d.especes
	arbres=d.arbres
	fin_pierres=arbres+int(d.pierres)
	# Les textures et les maillages sont partagés. Chaque plateau conserve
	# ses propres distances, sa lumière et le lieu exact des racines.
	for id:int in BANDES:
		var mat:ShaderMaterial=flore.matieres[id].duplicate(false)
		mat.set_shader_parameter("suspendu",true)
		matieres[id]=mat
	for i in noms.size():
		for suffixe:String in (["Pres","Moyen","Loin"] if i<arbres else ["Pres","Moyen"]):
			if not origine.modeles.has(noms[i]+"_"+suffixe): push_error("Semis absent · "+noms[i]+"_"+suffixe)

func regler(o:Dictionary,soleil:Vector3) -> void:
	var q:=Portees.niveau(o)
	portee=o.horizon
	detail=Portees.detail(o)
	ombres=o.ombres
	var a:=minf(portee,detail+[10.,13.,17.,23.,31.][q])
	var b:=minf(portee,detail+[54.,71.,98.,149.,217.][q])
	var r:=minf(portee,detail+[9.,12.,16.,22.,32.][q])
	var s:=minf(portee,detail+[30.,42.,58.,80.,107.][q])
	limite=minf(portee,detail+[68.,87.,125.,185.,260.][q])
	var plages:=[Vector2(-1.,a),Vector2(a,b),Vector2(b,portee),Vector2(-1.,r),
			Vector2(r,s),Vector2(-1.,r),Vector2(r,limite)]
	for i in BANDES.size():
		var mat:ShaderMaterial=matieres[BANDES[i]]
		var plage:Vector2=plages[i]
		if plage.y>plage.x: plage.y=Portees.portee_shader(plage.y)
		mat.set_shader_parameter("relais",plage)
		mat.set_shader_parameter("limite",portee)
		mat.set_shader_parameter("plein_detail",Portees.portee_shader(detail))
		mat.set_shader_parameter("soleil",soleil)
		mat.set_shader_parameter("vent",o.vent)
		mat.set_shader_parameter("soir",o.soir)
		mat.set_shader_parameter("qualite",4 if detail>0. else q)

func disposer(d:Dictionary,oeil:Vector3,distance:float) -> void:
	# Les lots lointains se limitent à un groupe par essence dans chaque
	# secteur. Le tri fin du 001 s’applique seulement aux mailles approchées.
	for type:int in d.poses:
		var bandes:Array=([Flore.ARBRE,Flore.BOIS,Flore.LOIN] if type<arbres else (
			[Flore.SOL+10,Flore.TALUS+10] if type<fin_pierres else [Flore.SOL,Flore.TALUS]))
		var lignes:PackedFloat32Array=d.poses[type]
		for id:int in bandes:
			var plage:Vector2=matieres[id].get_shader_parameter("relais")
			var cle:=id*1024+type
			if plage.y<=plage.x or distance>plage.y+22. or distance+327.<plage.x:
				if d.lots.has(cle):
					d.lots[cle].sujet.queue_free()
					d.lots.erase(cle)
				continue
			if not d.lots.has(cle):
				var m:=MultiMesh.new()
				m.transform_format=MultiMesh.TRANSFORM_3D
				m.use_custom_data=true
				m.mesh=origine.modeles[noms[type]+"_"+Flore.NIVEAU[id%10]]
				m.instance_count=lignes.size()>>4
				m.buffer=lignes
				var objet:=MultiMeshInstance3D.new()
				objet.multimesh=m
				objet.material_override=matieres[id]
				objet.extra_cull_margin=2.4
				objet.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
				d.noeud.add_child(objet)
				var lot:=Flore.Relais.new()
				lot.sujet=objet
				lot.lignes=lignes
				d.lots[cle]=lot
			var lot:Flore.Relais=d.lots[cle]
			if lot.plage!=plage:
				lot.plage=plage
				lot.depart=Vector3.INF
			var ombre:bool=ombres>0 and (id!=Flore.LOIN or detail>0. or ombres==4)
			lot.sujet.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_ON if ombre else GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
			lot.trier(oeil)

func suivre(d:Dictionary,oeil:Vector3) -> void:
	for lot:Flore.Relais in d.lots.values(): lot.trier(oeil)

func obstacles(d:Dictionary,a:Vector3,b:Vector3) -> void:
	var gardes:={}
	for type:int in d.poses:
		if type>=fin_pierres: continue
		var t:PackedFloat32Array=d.poses[type]
		for k in range(0,t.size(),16):
			var q:=Vector3(t[k+3],t[k+7],t[k+11])
			var da:=Vector2(q.x-a.x,q.z-a.z)
			var db:=Vector2(q.x-b.x,q.z-b.z)
			if minf(da.length_squared(),db.length_squared())>32.*32.: continue
			var cle:=k*1024+type
			gardes[cle]=true
			if d.troncs.has(cle): continue
			var f:=CylinderShape3D.new()
			f.radius=Vector2(t[k],t[k+2]).length()*(.56 if type>=arbres else .054)
			f.height=t[k+5]*(.89 if type>=arbres else 1.81)+.3
			var obstacle:=CollisionShape3D.new()
			obstacle.shape=f
			obstacle.position=q+Vector3.UP*(f.height*.5-.3)
			d.corps.add_child(obstacle)
			d.troncs[cle]=obstacle
	for cle:int in d.troncs.keys():
		if gardes.has(cle): continue
		d.corps.remove_child(d.troncs[cle])
		d.troncs[cle].queue_free()
		d.troncs.erase(cle)
