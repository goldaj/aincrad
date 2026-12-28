extends "res://plateau/sites.gd"
## Les trois tables planes et les quatre balcons irréguliers partagent
## les tapis de brins du sol. Le cap, la hauteur et le semis restent locaux.
const FAMILLES:=[0,1,3]

func _herbes(brins:Dictionary, configurer:Callable) -> void:
	var flore:Node3D=monde.plateau.flore
	for bande:int in [flore.HERBE,flore.PRES]:
		for famille in FAMILLES:
			var id:int=bande+10*famille
			if not brins.has(id):
				var m:=ShaderMaterial.new()
				m.shader=preload("res://plateau/hauts_brins.gdshader")
				m.set_shader_parameter("famille",famille)
				configurer.call(m)
				brins[id]=m
			for param in ["relais","herbes","plein_detail","vent","soleil","soir","limite"]:
				brins[id].set_shader_parameter(param,flore.matieres[id].get_shader_parameter(param))

func _retirer_tapis(groupe:Array[Dictionary]) -> void:
	for d in groupe:
		if objets.has(d.id):
			for lot:Node3D in d.touffes.values(): lot.queue_free()
		d.touffes.clear()

func _gazon(d:Dictionary,vue:Vector3,brins:Dictionary) -> void:
	var flore:Node3D=monde.plateau.flore
	var rubrique:Dictionary=d.touffes
	var gardes:Dictionary={}
	for bande:int in [flore.HERBE,flore.PRES]:
		var relais:Vector2=flore.niveaux[bande]
		if relais.x>=relais.y: continue
		var fin:=relais.y+4.
		var rayon:float=d.rayon
		if vue.y<.3-fin or vue.y>fin+11. or vue.length_squared()>pow(rayon+fin+13.,2.): continue
		var cote:int=flore.mailles[bande]
		var debut_x:=floori(maxf(-rayon,vue.x-fin)/cote)
		var debut_z:=floori(maxf(-rayon,vue.z-fin)/cote)
		var fin_x:=floori(minf(rayon,vue.x+fin)/cote)
		var fin_z:=floori(minf(rayon,vue.z+fin)/cote)
		var marge:=.708*cote+6.
		for x in range(debut_x,fin_x+1):
			for z in range(debut_z,fin_z+1):
				var milieu:=Vector3((x+.5)*cote,5.,(z+.5)*cote)
				if milieu.length_squared()>pow(rayon+marge,2.): continue
				var distance:=milieu.distance_to(vue)
				if distance>fin+marge or distance<relais.x-marge-4.: continue
				var cle:=Vector3i(x,bande,z)
				gardes[cle]=true
				if rubrique.has(cle): continue
				var lot:=Node3D.new()
				lot.position=Vector3(x*cote,0.,z*cote)
				for famille in FAMILLES:
					var id:int=bande+10*famille
					var tapis:=MultiMeshInstance3D.new()
					tapis.multimesh=flore.gabarits[id]
					tapis.material_override=brins[id]
					tapis.cast_shadow=flore._ombre(bande)
					tapis.gi_mode=GeometryInstance3D.GI_MODE_DISABLED
					tapis.custom_aabb=AABB(Vector3(-.91,-2.,-.91),Vector3(cote+1.82,15.,cote+1.82))
					lot.add_child(tapis)
				rubrique[cle]=lot
				objets[d.id].add_child(lot)
	for cle in rubrique.keys():
		if gardes.has(cle): continue
		rubrique[cle].queue_free()
		rubrique.erase(cle)
