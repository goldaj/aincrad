extends Node3D
## Boucles indépendantes et pas à la distance parcourue.

var vent := AudioStreamPlayer.new()
var fontaine := AudioStreamPlayer3D.new()
var semelles: Array[AudioStreamPlayer3D] = []
var pas := {}
var dernier := {}
var numero := 0
var alea := RandomNumberGenerator.new()
var volume := .56
var actif := true

func _boucle(son: AudioStreamWAV) -> AudioStreamWAV:
	son.loop_mode = AudioStreamWAV.LOOP_FORWARD
	son.loop_begin = 0
	son.loop_end = roundi(son.get_length()*son.mix_rate)
	return son

func installer(profil: Dictionary) -> void:
	alea.seed = 190154
	for sol in ["terre","pierre","herbe"]:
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
