extends "res://rendu/visite_plateaux.gd"

const FB=preload("res://plateau/friben.gd")

func verifier(c:Node) -> void:
	await _banc(c,8,"Friben","paysage",FB,"008.friben")

func _repere_initial(nom:String) -> int:
	return FB.SEUIL if nom in ["0","9"] else -1

func _terminus(nom:String) -> int:
	return FB.PARVIS if nom=="3" else -1

func _liaison() -> void:
	await _franchir(FB,passages.PORTE_LAC,7,20,"aiguilles20")
