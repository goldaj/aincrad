extends RefCounted
## Le décor et les obstacles du village suivent deux rayons différents.
## La vue libre peut quitter les maisons sans emporter le sol du marcheur.

enum {ABSENT, TERRAIN, MAISONS, PIECES, COMPLET}
enum {VIDE, APPUI, OBSTACLES, SOLIDE}
# Le tapis s’arrête à 335 m. La plus longue reprise d’herbe atteint 42 m.
# L’anticipation prépare les instances avant l’entrée dans le champ même
# en vol accéléré. La sortie plus lointaine évite les cycles à la lisière.
const VUE := 400.
const APPROCHE := 840.
const SORTIE := 940.
const CROISEMENT := 365.
const ENTREE_SOL := 425.
const SORTIE_SOL := 510.

var monde: Node3D
var options := {}
var etape := COMPLET
var physique := SOLIDE
var entrees := 0
var sorties := 0
var entrees_sol := 0
var sorties_sol := 0
var cout_us := 0
var pic_us := 0
var pic_force_us := 0
var distance_precedente := .0

func jardins_actifs() -> bool:
	return etape==COMPLET

func suivre(oeil: Vector3, pied: Vector3, force := false) -> void:
	cout_us=0
	if options.is_empty(): return
	var ancre:=Vector2(pied.x,pied.z).length()
	var vue:=minf(ancre,Vector2(oeil.x,oeil.z).length())-float(options.horizon)
	var avance:=distance_precedente-vue
	distance_precedente=vue
	var charger:=etape<COMPLET and vue<=APPROCHE
	var sortir:=etape>ABSENT and vue>SORTIE and not force
	var entrer_sol:=physique<SOLIDE and ancre<=ENTREE_SOL
	var quitter_sol:=physique>VIDE and ancre>SORTIE_SOL and not force
	if not (charger or sortir or entrer_sol or quitter_sol): return
	var t:=Time.get_ticks_usec()
	# Une destination du plan ou une pose G doit déjà trouver ses obstacles
	# au premier test de capsule. Une pose refusée garde le point de départ.
	var immediat:=force or (charger and vue<=VUE) or (entrer_sol and ancre<=CROISEMENT)
	var fin:=0 if immediat else t+int(monde.couvert.budget_us)
	# Comme pour le couvert, augmenter le budget si le vol approche
	# rapidement de la zone. La marche ordinaire garde son budget.
	if fin and avance>4.: fin+=mini(1200,roundi(avance*89.))
	if entrer_sol: _appuis(fin)
	if quitter_sol: _liberer_appuis(fin)
	if not fin or Time.get_ticks_usec()<fin:
		if charger: _restaurer(fin)
		if sortir: _retirer(fin)
	cout_us=Time.get_ticks_usec()-t
	if immediat: pic_force_us=maxi(pic_force_us,cout_us)
	else: pic_us=maxi(pic_us,cout_us)

func _appuis(fin: int) -> void:
	if physique==VIDE:
		monde._appui_local()
		physique=APPUI
		if fin and Time.get_ticks_usec()>=fin: return
	if physique==APPUI:
		monde._collisions()
		physique=OBSTACLES
		if fin and Time.get_ticks_usec()>=fin: return
	if monde.couvert.installer_solides(fin):
		physique=SOLIDE
		entrees_sol+=1

func _liberer_appuis(fin: int) -> void:
	if physique>=OBSTACLES:
		physique=OBSTACLES
		if not monde.couvert.retirer_solides(fin): return
		monde.get_node("Bati").free()
		monde.get_node("Perrons").free()
	monde.get_node("Marche").free()
	physique=VIDE
	sorties_sol+=1

func _restaurer(fin: int) -> void:
	while etape<COMPLET:
		match etape:
			ABSENT: monde._relief_local()
			TERRAIN:
				monde._charger_village()
				if monde.get_viewport().use_occlusion_culling: monde._masquer()
				monde._portee_des_modeles(monde.Portees.detail(options))
				monde.foyer.regler(options)
			MAISONS:
				if not monde.atelier.restaurer(monde.modeles,options,fin): return
			PIECES:
				monde.frondaison.planter_place(monde.atelier.place)
				monde.prairie.regler(options)
				monde.ambiance.restaurer_village(monde._json("lanternes"),options)
				entrees+=1
		etape+=1
		if fin and Time.get_ticks_usec()>=fin: return

func _retirer(fin: int) -> void:
	if etape==COMPLET:
		monde.prairie.retirer()
		monde.frondaison.retirer_place()
		monde.ambiance.retirer_village()
		etape=PIECES
		if fin and Time.get_ticks_usec()>=fin: return
	if etape>=MAISONS:
		etape=MAISONS
		if not monde.atelier.retirer(fin): return
		monde.objets_limites.clear()
		monde.foyer=null
		monde.get_node("Village").free()
		etape=TERRAIN
		if fin and Time.get_ticks_usec()>=fin: return
	monde.terroir.patchs.clear()
	monde.relief.clear()
	monde.get_node("Terroir").free()
	etape=ABSENT
	sorties+=1

func bilan() -> Dictionary:
	return {"visuel":etape==COMPLET,"physique":physique==SOLIDE,
		"carreaux":monde.relief.size(),"pieces":monde.atelier.groupes.size(),
		"cylindres":monde.couvert.cylindres,"entrees":entrees,"sorties":sorties,
		"entrees_sol":entrees_sol,"sorties_sol":sorties_sol,
		"cout_us":cout_us,"pic_us":pic_us,"pic_force_us":pic_force_us}
