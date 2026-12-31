extends RefCounted
## Prototype local opt-in seulement: manifeste connu, packs strictement locaux.
## Aucun téléchargement, aucune suppression, aucun remplacement des ressources.
const FORMAT:="aincrad.paquets_interieurs/1"
const DOSSIER:="res://art/interieurs_001/"
const Adresses:=preload("res://plateau/adresses_interieurs_001.gd")
var actif:=false
var repertoire:=""
var entrees:Dictionary={}
var montes:Dictionary={}
var erreur:=""

func configurer(chemin:String,lieux:Dictionary) -> bool:
	actif=not chemin.is_empty()
	entrees.clear()
	montes.clear()
	erreur=""
	if not actif: return true
	if not chemin.is_absolute_path() or not FileAccess.file_exists(chemin): return refuser("manifeste de paquets absent")
	var objet:Variant=JSON.parse_string(FileAccess.get_file_as_string(chemin))
	if not objet is Dictionary or objet.get("format")!=FORMAT: return refuser("format de manifeste incompatible")
	if objet.get("moteur_hash")!=Engine.get_version_info().hash: return refuser("version du moteur incompatible")
	if not objet.get("lieux") is Dictionary: return refuser("catalogue de paquets invalide")
	var ids:Dictionary={}
	var sha:=RegEx.new()
	sha.compile("^[0-9a-f]{64}$")
	for cle:String in objet.lieux:
		var d:Variant=objet.lieux[cle]
		if not d is Dictionary or not lieux.has(cle): return refuser("clef de paquet inconnue: "+cle)
		var id:=Adresses.identifiant(cle)
		if id<100001 or d.get("id",-1)!=id or int(lieux[cle].id)!=id or ids.has(id): return refuser("conflit d'identifiant: "+cle)
		if d.get("fichier")!=cle+".pck" or not d.get("sha256") is String or sha.search(d.sha256)==null: return refuser("fichier ou empreinte invalide: "+cle)
		var taille:Variant=d.get("octets",0)
		if not taille is float and not taille is int: return refuser("taille invalide: "+cle)
		if taille<=0 or taille!=int(taille): return refuser("taille invalide: "+cle)
		if not d.get("plan_sha256") is String or sha.search(d.plan_sha256)==null: return refuser("empreinte plan invalide: "+cle)
		ids[id]=cle
	entrees=objet.lieux
	repertoire=chemin.get_base_dir()
	return true

func refuser(msg:String) -> bool:
	erreur=msg
	return false

func banques(cle:String,plan:Dictionary) -> Array[String]:
	var noms:Array[String]=[DOSSIER+cle+".glb"]
	if plan.has("mobilier"): noms.append(DOSSIER+cle+"_series.glb")
	return noms

# Format PCK v4 no-crypto du PCKPacker exact mesuré avec Godot 4.8.
# Limiter la table du pack à la paire remap/scene des banques attendues,
# refuser toute duplication, ressource active, chevauchement ou chemin étranger.
func verifier_pck(fichier:String,attendus:Array[String]) -> bool:
	var flux:=FileAccess.open(fichier,FileAccess.READ)
	if flux==null or flux.get_length()<128: return refuser("en-tête PCK invalide")
	if flux.get_32()!=0x43504447 or flux.get_32()!=4: return refuser("format PCK non admis")
	var engine:=Engine.get_version_info()
	if flux.get_32()!=int(engine.major) or flux.get_32()!=int(engine.minor) or flux.get_32()!=int(engine.patch): return refuser("version PCK incompatible")
	if flux.get_32()!=2: return refuser("drapeaux PCK non admis")
	var base:=flux.get_64()
	var dossier:=flux.get_64()
	if base<40 or dossier<=base or dossier>flux.get_length()-4: return refuser("table PCK hors limites")
	flux.seek(dossier)
	var nombre:=flux.get_32()
	if nombre!=attendus.size()*2: return refuser("nombre d'entrées PCK non admis")
	var fichiers:Dictionary={}
	var segments:Array[Vector2i]=[]
	for i in nombre:
		if flux.get_position()+4>flux.get_length(): return refuser("table PCK tronquée")
		var n:=flux.get_32()
		if n<=0 or n>240 or flux.get_position()+n+36>flux.get_length(): return refuser("nom PCK hors limites")
		var brut:=flux.get_buffer(n)
		var nul:=brut.find(0)
		if nul>=0:
			for k in range(nul,n):
				if brut[k]!=0:return refuser("nom PCK non canonique")
			brut=brut.slice(0,nul)
		var cle:=brut.get_string_from_utf8()
		if cle.is_empty() or fichiers.has(cle): return refuser("entrée PCK dupliquée")
		var debut:=flux.get_64()+base
		var taille:=flux.get_64()
		flux.get_buffer(16) # MD5 natif; SHA-256 du paquet entier vérifié avant cette lecture.
		if flux.get_32()!=0 or debut<base or taille<=0 or taille>dossier-debut: return refuser("segment PCK hors limites")
		for seg:Vector2i in segments:
			if debut<seg.y and debut+taille>seg.x: return refuser("segments PCK chevauchants")
		if debut>2147483647 or taille>2147483647-debut: return refuser("paquet trop grand pour le prototype")
		segments.append(Vector2i(debut,debut+taille))
		fichiers[cle]=[debut,taille]
	if flux.get_position()!=flux.get_length(): return refuser("fin de table PCK inattendue")
	var autorises:Dictionary={}
	for res:String in attendus:
		var imp:=res.trim_prefix("res://")+".import"
		if not fichiers.has(imp): return refuser("remap PCK absent: "+imp)
		var segment:Array=fichiers[imp]
		if segment[1]>16384: return refuser("remap PCK trop grand")
		flux.seek(segment[0])
		var cfg:=ConfigFile.new()
		if cfg.parse(flux.get_buffer(segment[1]).get_string_from_utf8())!=OK: return refuser("remap PCK invalide")
		var scene:String=cfg.get_value("remap","path","")
		var prefixe:="res://.godot/imported/"+res.get_file()+"-"
		var regex:=RegEx.new()
		regex.compile("^[0-9a-f]{32}\\.scn$")
		if not scene.begins_with(prefixe) or regex.search(scene.trim_prefix(prefixe))==null or not fichiers.has(scene.trim_prefix("res://")): return refuser("scene PCK non prévue")
		if cfg.get_value("deps","source_file","")!=res or cfg.get_value("remap","type","")!="PackedScene": return refuser("identité de remap PCK invalide")
		autorises[imp]=true
		autorises[scene.trim_prefix("res://")]=true
		if FileAccess.file_exists("res://"+imp) or FileAccess.file_exists(scene): return refuser("conflit de chemin PCK")
	if autorises.size()!=fichiers.size(): return refuser("chemin PCK étranger")
	return true

func preparer(cle:String,plan:Dictionary) -> bool:
	if not actif: return true
	if not erreur.is_empty() and entrees.is_empty(): return false
	if plan.is_empty(): return refuser("plan absent: "+cle)
	var attendus:=banques(cle,plan)
	if not entrees.has(cle):
		# Une maison embarquée n'est pas touchée par ce prototype.
		for res:String in attendus:
			if not ResourceLoader.exists(res): return refuser("paquet local absent: "+cle)
		return true
	if montes.has(cle): return montes[cle]
	for res:String in attendus:
		if ResourceLoader.exists(res): return refuser("conflit ressource déjà présente: "+cle)
	var d:Dictionary=entrees[cle]
	var fichier:=repertoire.path_join(String(d.fichier))
	if not FileAccess.file_exists(fichier): return refuser("paquet local absent: "+cle)
	var plan_path:="res://monde/interieurs_001_additions/"+cle+".json"
	if FileAccess.get_sha256(plan_path)!=d.plan_sha256: return refuser("plan incompatible: "+cle)
	var flux:=FileAccess.open(fichier,FileAccess.READ)
	if flux==null or flux.get_length()!=int(d.octets): return refuser("taille de paquet différente: "+cle)
	flux.close()
	var debut:=Time.get_ticks_usec()
	var memoire:=OS.get_static_memory_usage()
	if FileAccess.get_sha256(fichier)!=d.sha256: return refuser("empreinte de paquet différente: "+cle)
	if not verifier_pck(fichier,attendus): return false
	if not ProjectSettings.load_resource_pack(fichier,false): return refuser("montage refusé: "+cle)
	montes[cle]=false
	for res:String in attendus:
		if not ResourceLoader.exists(res): return refuser("banque absente après montage: "+res)
	montes[cle]=true
	erreur=""
	print("PAQUET_MONTAGE ",JSON.stringify({"cle":cle,"octets":d.octets,"ms":(Time.get_ticks_usec()-debut)*.001,"memoire_avant":memoire,"memoire_apres":OS.get_static_memory_usage()}))
	return true
