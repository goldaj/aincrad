extends Node3D
const Atlas=preload("res://plateau/atlas.gd")
## Boucles indépendantes et pas à la distance parcourue.

var vent := AudioStreamPlayer.new()
var fontaine := AudioStreamPlayer3D.new()
var rives := AudioStreamPlayer3D.new()
var feuilles := AudioStreamPlayer.new()
var chutes: Array[AudioStreamPlayer3D] = []
var jardins: Array[AudioStreamPlayer3D] = []
var place:Array[AudioStreamPlayer3D]=[]
var meules:Array[AudioStreamPlayer3D]=[]
var cloche:=AudioStreamPlayer3D.new()
var ecoute_terrasse:=.0
var seconde_locale:=-1
var energie:=.0
var dans_la_vallee:=false
var plateau: Node3D
var couvert := 0.
var echantillon := Vector3.INF
var prochaine := .0
var cible := Vector3.INF
var semelles: Array[AudioStreamPlayer3D] = []
var galerie:=""
var sources: Array[Vector3]=[]
var reverberation:=AudioEffectReverb.new()
const BUS_GALERIE:="Pas dans les galeries"
var pas := {}
var dernier := {}
var numero := 0
var alea := RandomNumberGenerator.new()
var volume := .56
var actif := true
var attentes := 0
var attente_us := 0
var pic_us := 0
var image_pic := 0
var plus_1ms := 0
var plus_16ms := 0
var plus_60ms := 0

func _fin_mixage() -> void:
	# Godot 4.8 retire les anciens réglages 3D à l'image suivante.
	# Laisser le pilote terminer une copie déjà en cours avant ce retrait.
	# Ne garder le verrou sur aucune autre opération, même en mode test.
	var debut:=Time.get_ticks_usec()
	AudioServer.lock()
	AudioServer.unlock()
	var duree:=Time.get_ticks_usec()-debut
	attentes+=1
	attente_us+=duree
	if duree>pic_us:
		pic_us=duree
		image_pic=attentes
	if duree>1000: plus_1ms+=1
	if duree>16000: plus_16ms+=1
	if duree>60000: plus_60ms+=1

func _process(_dt: float) -> void:
	_fin_mixage()

func _exit_tree() -> void:
	_fin_mixage()
	var bus:=AudioServer.get_bus_index(BUS_GALERIE)
	if bus>0: AudioServer.remove_bus(bus)

func bilan() -> Dictionary:
	return {"images":attentes,"moyenne_us":float(attente_us)/maxi(1,attentes),"pic_us":pic_us,
		"image_pic":image_pic,"plus_1ms":plus_1ms,"plus_16ms":plus_16ms,"plus_60ms":plus_60ms}

func _boucle(son: AudioStreamWAV) -> AudioStreamWAV:
	son.loop_mode = AudioStreamWAV.LOOP_FORWARD
	son.loop_begin = 0
	son.loop_end = roundi(son.get_length()*son.mix_rate)
	return son

func installer(profil: Dictionary, sol_plateau: Node3D) -> void:
	plateau = sol_plateau
	# Seuls les bruits de pas empruntent cette voie, jamais la sortie du système.
	var bus:=AudioServer.bus_count
	AudioServer.add_bus()
	AudioServer.set_bus_name(bus,BUS_GALERIE)
	reverberation.damping=.613
	reverberation.wet=.27
	AudioServer.add_bus_effect(bus,reverberation)
	alea.seed = 190154
	for sol in ["terre","pierre","herbe","bois"]:
		pas[sol] = []
		dernier[sol] = -1
		for i in 3:
			pas[sol].append(load("res://audio/%s%d.wav"%[sol,i]))
	vent.stream = _boucle(preload("res://audio/souffle.wav"))
	vent.volume_db = -6.8
	add_child(vent)
	fontaine.position = Vector3(profil.eau[0],profil.sol+1.16,profil.eau[1])
	fontaine.stream = _boucle(preload("res://audio/bassin.wav"))
	fontaine.max_distance = 36.0
	fontaine.unit_size = 3.96
	fontaine.max_db = -1.
	fontaine.volume_db = -2.6
	fontaine.panning_strength = .82
	add_child(fontaine)
	for i in 4:
		var s := AudioStreamPlayer3D.new()
		s.volume_db = -6.5
		s.unit_size = 1.94
		s.max_distance = 9.
		s.max_db = -3.
		s.panning_strength = .51
		semelles.append(s)
		add_child(s)
	vent.play()
	fontaine.play()
	feuilles.stream=_boucle(preload("res://audio/feuilles.wav"))
	feuilles.volume_db=-80.
	add_child(feuilles)
	feuilles.play()
	rives.stream=_boucle(preload("res://audio/clapot.wav"))
	rives.max_distance=23.
	rives.unit_size=8.5
	rives.max_db=-5.
	rives.volume_db=-7.2
	rives.panning_strength=.72
	rives.position=Vector3.DOWN*300.
	add_child(rives)
	rives.play()
	for d:Dictionary in plateau.parcs.vasques:
		var s:=AudioStreamPlayer3D.new()
		s.stream=fontaine.stream
		s.position=d.position+Vector3.UP*1.14
		s.max_distance=d.bassin+35.
		s.unit_size=d.bassin*.98
		s.max_db=-3.3
		s.volume_db=-3.8
		s.pitch_scale=.953+.025*d.variante
		s.panning_strength=.72
		add_child(s)
		s.play()
		jardins.append(s)
	for id in plateau.tables.cours:
		var d:Dictionary=plateau.tables.cours[id]
		var s:=AudioStreamPlayer3D.new()
		s.stream=_boucle(preload("res://audio/cascade.wav"))
		s.position=Vector3(d.contact[0],d.bas+1.15,d.contact[1])
		s.max_distance=127. if id=="Sources" else 96.
		s.unit_size=32. if id=="Sources" else 24.
		s.max_db=-2.2
		s.volume_db=-3.6
		s.pitch_scale=.92 if id=="Lac" else (1.11 if id=="Ravin" else 1.)
		s.panning_strength=.73
		add_child(s)
		s.play()
		chutes.append(s)
	_terrasse()

func _terrasse() -> void:
	var local:Dictionary=plateau.bati.catalogue.tolbana
	for q:Array in local.fontaines:
		var s:=AudioStreamPlayer3D.new()
		s.stream=fontaine.stream
		s.position=Vector3(q[0],q[1],q[2])
		s.panning_strength=.82
		s.unit_size=5.1*q[3]
		s.volume_db=-3.4
		s.max_distance=38.*q[3]
		s.max_db=-1.9
		s.pitch_scale=.963 if place.is_empty() else 1.084
		add_child(s)
		place.append(s)
	for q:Array in local.moulins:
		var s:=AudioStreamPlayer3D.new()
		s.stream=_boucle(preload("res://audio/meule.wav"))
		s.position=Vector3(q[0],q[1],q[2])
		s.panning_strength=.76
		s.unit_size=17.
		s.max_distance=64.
		s.max_db=-5.
		s.volume_db=-80.
		add_child(s)
		meules.append(s)
	var b:Array=local.cloche
	cloche.position=Vector3(b[0],b[1],b[2])
	cloche.stream=preload("res://audio/cloche.wav")
	cloche.max_distance=244.
	cloche.unit_size=47.
	cloche.max_db=-3.6
	cloche.volume_db=-3.6
	cloche.panning_strength=.68
	add_child(cloche)

# Le mouvement de l'arbre de transmission et celui des ailes ont le même
# tour. Les trois jeux d'engrenages sont calés à un quart de tour près.
func _attaque_meule(s:AudioStreamPlayer3D, i:int) -> float:
	var bati:Node3D=plateau.bati
	var depart:float=bati.phase+bati.dephasage(s.position.x)+i*PI*.5
	return fposmod(depart,TAU)/bati.VITESSE_AILES

func _a_heure(avant:int, apres:int, vitesse:float) -> bool:
	return avant>=3597 and avant<=3599 and apres>=0 and apres<=2 and vitesse>.0 and actif and volume>.001

func _moulin(p:Vector3, dt:float) -> void:
	var au_pied:=p.distance_squared_to(cloche.position)<=cloche.max_distance*cloche.max_distance
	if not au_pied:
		if dans_la_vallee:
			for file in [meules,place]:
				for s:AudioStreamPlayer3D in file: s.stop()
			cloche.stop()
			dans_la_vallee=false
			seconde_locale=-1
			ecoute_terrasse=.0
		return
	dans_la_vallee=true
	var vitesse:=float(plateau.bati.options.vent)
	var cible_bois:=smoothstep(.0,.48,vitesse)
	var avant:=energie
	energie=lerpf(energie,cible_bois,1.-exp(-dt*5.2))
	if absf(energie-cible_bois)<.001: energie=cible_bois
	if avant!=energie:
		for s in meules: s.volume_linear=maxf(.0001,.719*energie)
	ecoute_terrasse-=dt
	if ecoute_terrasse>.0: return
	ecoute_terrasse=.177
	for s in place:
		if p.distance_to(s.position)<s.max_distance+2.:
			if not s.playing: s.play()
		elif s.playing: s.stop()
	for i in meules.size():
		var s:=meules[i]
		if p.distance_to(s.position)<s.max_distance+2. and energie>.0:
			if vitesse>.0:
				if not is_equal_approx(s.pitch_scale,vitesse): s.pitch_scale=vitesse
				if not s.playing: s.play(_attaque_meule(s,i))
		elif s.playing: s.stop()
	# Un coup quand l'heure locale change. Ni rattrapage à l'arrivée, ni
	# décompte depuis le lancement. L'horloge ne règle jamais l'animation.
	var heure:=Time.get_time_dict_from_system()
	var seconde:=int(heure.minute)*60+int(heure.second)
	if _a_heure(seconde_locale,seconde,vitesse): cloche.play()
	seconde_locale=seconde

func _ecouter(p: Vector3) -> void:
	var sol:=Vector2(p.x,p.z)
	cible=Vector3.INF
	couvert=0.
	if plateau.distance_bord(p)<-22.: return
	var hauteur:float=p.y-plateau.altitude(p,true)
	if hauteur>31. or hauteur< -4.: return
	if p.y>=49. and plateau.hauts.present(p):
		couvert=.65*(1.-smoothstep(6.,23.,hauteur))
		return
	var local:=plateau.tables.terrasse(p) as Dictionary
	if not local.is_empty():
		couvert=.32
		if local.id=="Sources":
			cible=local.position+Vector3(0.,.29,clampf(p.z-local.position.z,19.1,local.d))
		return
	if sol.length()>185.:
		var rayon:=Vector3(6.,0.,0.)
		var t:float=plateau.surface(p).b*2.
		for i in 4:
			t+=plateau.surface(p+rayon).b
			rayon=Vector3(-rayon.z,0.,rayon.x)
		couvert=smoothstep(.08,.51,t/6.)*(1.-smoothstep(8.,27.,hauteur))*smoothstep(185.,265.,sol.length())
	# Chercher l'eau réellement découverte sous un disque de 23 m. La moyenne
	# pondérée suit la rive en douceur, y compris au niveau d'un ponton.
	var cle:=Vector2i(((sol-plateau.ORIGINE)/plateau.METRES).floor())
	if not plateau.nappes.has(cle):
		var bord:Vector2=(sol-plateau.ORIGINE).posmod(plateau.METRES)
		bord=Vector2.ONE*80.-(bord-Vector2.ONE*80.).abs()
		if minf(bord.x,bord.y)>23.: return
	var centre:=Vector2i(((sol-plateau.ORIGINE)/plateau.PAS).round())
	var cote:int=plateau.COTE
	var eau:PackedFloat32Array=plateau.eaux
	var terrain:PackedFloat32Array=plateau.niveaux
	var poids:=0.
	var zone:=Vector3.ZERO
	for j in range(maxi(0,centre.y-10),mini(centre.y+11,cote+1)):
		var rang:=j*(cote+1)
		for i in range(maxi(0,centre.x-10),mini(centre.x+11,cote+1)):
			var h:=eau[rang+i]
			if h<=terrain[rang+i]+.016: continue
			var ici:Vector2=plateau.ORIGINE+Vector2(i,j)*plateau.PAS
			var q:=Vector3(ici.x,h+.22,ici.y)
			var r:=q.distance_squared_to(p)
			if r>=529.: continue
			var influence:=(1.-r/529.)/(6.+r)
			poids+=influence*influence
			zone+=q*influence*influence
	if poids>0.: cible=zone/poids

func passage(nom:String, plan:Dictionary={}) -> void:
	galerie=nom
	var dehors:=nom in ["","Urbus","Zumfut","Rovia","Karluin"] or Atlas.SITES.has(nom)
	sources.clear()
	echantillon=Vector3.INF
	if nom=="Grotte":
		for q:Array in plan.bassins:
			sources.append(Vector3(plan.centre[0]+q[0],q[1],plan.centre[2]+q[2]))
	if not dehors:
		reverberation.room_size=.831 if nom=="Medai" else (.713 if nom=="Grotte" else .564)
	for s in semelles:
		s.bus=&"Master" if dehors else BUS_GALERIE

var abri:=0.

func suivre(p: Vector3, dt:float, interieur:=false) -> void:
	if interieur or abri>0.:
		abri=move_toward(abri,1. if interieur else 0.,dt*1.56)
		vent.volume_db=-6.8-11.5*abri-(.0 if galerie.is_empty() else 9.38*abri)
		fontaine.volume_db=-2.6-8.*abri
	_moulin(p,dt)
	prochaine-=dt
	var distance:=p.distance_squared_to(echantillon)
	if distance>49. or (prochaine<0. and distance>.171):
		prochaine=.183
		echantillon=p
		if galerie.is_empty():
			_ecouter(p)
		else:
			cible=Vector3.INF
			couvert=clampf(.78+.18*sin(p.z*.023),.0,1.) if galerie=="Zumfut" else .0
			for source in sources:
				if source.distance_squared_to(p)<529.: cible=source
	if not cible.is_finite():
		rives.position=Vector3.DOWN*300.
	elif rives.position.distance_squared_to(cible)>484.:
		rives.position=cible
	else:
		rives.position=rives.position.lerp(cible,1.-exp(-dt*7.))
	var gain:=maxf(.0001,.548*couvert*(1.-.72*abri))
	feuilles.volume_linear=lerpf(feuilles.volume_linear,gain,1.-exp(-dt*2.7))

func regler(niveau: float, audible: bool) -> void:
	volume = niveau
	actif = audible
	AudioServer.set_bus_mute(0,not audible or niveau <= .0001)
	AudioServer.set_bus_volume_db(0,linear_to_db(maxf(.0001,niveau)))

func marcher(p: Vector3, sol: String, course: bool) -> void:
	if not actif or volume<=.001:
		return
	var i := alea.randi_range(0,2)
	if i == dernier[sol]:
		i = (i+1)%3
	dernier[sol] = i
	var s := semelles[numero]
	s.position = p+Vector3.UP*.171
	s.stream = pas[sol][i]
	s.pitch_scale = alea.randf_range(.86,1.08)*(1.08 if course else 1.0)
	s.volume_db = (-5.9 if course else -8.7)-(2.1 if sol=="herbe" else 0.)
	s.play()
	numero = (numero+1)%semelles.size()

func eteindre() -> void:
	for noeud in get_children():
		noeud.stop()
		noeud.stream = null
