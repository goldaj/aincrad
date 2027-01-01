extends RefCounted
## Un site par plateau à secteurs. Les scripts sont des classes sans banques
## de géométrie. Le plan et les maillages ne s'ouvrent qu'à la première visite.
const SITES={
	"Stachion":preload("res://plateau/stachion.gd"),
	"Lexio":preload("res://plateau/lexio.gd"),
	"Friben":preload("res://plateau/friben.gd")
}

static func destination(id:int) -> String:
	for nom:String in SITES:
		if SITES[nom].destination(id): return nom
	return ""

static func depuis_plan(plan:Dictionary) -> String:
	var format_plan:String=plan.get("format","")
	for nom:String in SITES:
		if format_plan=="aincrad."+nom.to_lower()+"/1": return nom
	return ""

static func lieu(nom:String) -> String:
	return "%03d.%s"%[SITES[nom].RANG,nom.to_lower()]

static func depuis_halte(cle:String) -> String:
	for nom:String in SITES:
		if cle==lieu(nom): return nom
	return ""

static func titres() -> Array:
	var titres_plateaux:=[]
	for nom:String in SITES:
		titres_plateaux.append("%03d   ·   %s"%[SITES[nom].RANG,nom])
	return titres_plateaux
