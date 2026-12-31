extends RefCounted
const Recette=preload("res://plateau/recette_compacte_001.gd")
var actif=false
var erreur=""
var erreur_config=""
var entries:Dictionary={}
var base=""
var cache_cle=""
var cache_sha=""
var cache_plan_sha=""
var cache_plan:Dictionary={}
var cache_bank:Dictionary={}
var metrics:Dictionary={}
var constructions:int=0
var reutilisations:int=0
var evictions:int=0
func vider_cache()->void:
 if not cache_bank.is_empty():evictions+=1
 cache_cle="";cache_sha="";cache_plan_sha="";cache_bank.clear();cache_plan.clear()
func refuser_cle(cle:String,raison:String)->bool:
 if cache_cle==cle:vider_cache()
 metrics={"refus":raison,"cle":cle}
 return refuser(raison)
func refuser(s:String)->bool:
 erreur=s
 return false
func digest(s:Variant)->bool:
 return s is String and s.length()==64 and s.is_valid_hex_number(false)
func configurer(path:String,lieux:Dictionary)->void:
 actif=true
 vider_cache();entries={};metrics={};erreur=""
 base=path.get_base_dir()
 erreur_config="Manifeste AIR1 invalide"
 var a:Variant=JSON.parse_string(FileAccess.get_file_as_string(path))
 if not a is Dictionary or a.get("format")!="aincrad.air1_interieurs/1" or a.get("engine_contract")!="aincrad.interieur/1" or not a.get("entries") is Dictionary:return
 var tmp:Dictionary={}
 var fichiers:Dictionary={}
 for cle in a.entries:
  var e:Variant=a.entries[cle]
  if not lieux.has(cle) or not e is Dictionary or e.get("id")!=lieux[cle].id or not e.get("file") is String:return
  var nom:String=e.file
  if nom.get_file()!=nom or nom.contains("..") or nom.contains(":") or not nom.ends_with(".air"):return
  if not digest(e.get("sha256")) or not digest(e.get("plan_sha256")) or not digest(e.get("glb_sha256")):return
  if fichiers.has(nom):return
  for champ in ["lots","unique"]:
   if e.has(champ) and (typeof(e[champ]) not in [TYPE_INT,TYPE_FLOAT] or e[champ]!=int(e[champ]) or e[champ]<1):return
  if e.has("unique") and e.has("lots") and e.unique>e.lots:return
  fichiers[nom]=true
  tmp[cle]=e
 entries=tmp
 erreur_config=""
func selectionne(cle:String)->bool:
 return actif and entries.has(cle)
func valide(cle:String)->bool:
 return selectionne(cle) and cache_cle==cle and not cache_bank.is_empty()
func preparer(cle:String,plan:Dictionary)->bool:
 erreur=""
 if erreur_config!="":return refuser_cle(cle,erreur_config)
 if not selectionne(cle):return refuser_cle(cle,"Recette AIR1 non déclarée")
 var e:Dictionary=entries[cle]
 var p:=base.path_join(String(e.file))
 var f:="res://monde/interieurs_001_additions/"+cle+".json"
 if not FileAccess.file_exists(f) or FileAccess.get_sha256(f)!=e.plan_sha256:return refuser_cle(cle,"Plan AIR1 différent")
 if not FileAccess.file_exists(p) or FileAccess.get_sha256(p)!=e.sha256:return refuser_cle(cle,"Empreinte AIR1 différente")
 if plan.is_empty() or plan.get("id")!=e.id or plan.has("mobilier"):return refuser_cle(cle,"Plan AIR1 non pris en charge")
 if valide(cle) and cache_sha==e.sha256 and cache_plan_sha==e.plan_sha256 and cache_plan==plan:
  reutilisations+=1
  metrics={"warm":true,"lots":cache_bank.size(),"unique":int(e.get("unique",-1)),"constructions":constructions,"reutilisations":reutilisations,"evictions":evictions};return true
 var t:=Time.get_ticks_usec()
 vider_cache()
 var d:=Recette.load_stream(p)
 if FileAccess.get_sha256(p)!=e.sha256 or FileAccess.get_sha256(f)!=e.plan_sha256:return refuser_cle(cle,"Source AIR1 modifiee pendant decodage")
 if d.is_empty() or d.plan_fields!=plan:return refuser_cle(cle,"Décodage AIR1 ou plan incohérent")
 var bank:Dictionary=d.bank
 if not bank.keys().any(func(n):return String(n).begins_with("Appuis")):return refuser_cle(cle,"Appuis AIR1 manquants")
 if not bank.has_all(plan.get("series",{}).keys()):return refuser_cle(cle,"Séries AIR1 manquantes")
 if e.has("lots") and bank.size()!=int(e.lots):return refuser_cle(cle,"Nombre de lots AIR1 différent")
 if e.has("unique") and int(d.unique)!=int(e.unique):return refuser_cle(cle,"Nombre de lots uniques AIR1 différent")
 for n in bank:
  if not bank[n] is Mesh:return refuser_cle(cle,"Lot AIR1 invalide")
 cache_cle=cle;cache_sha=e.sha256;cache_plan_sha=e.plan_sha256;cache_plan=plan.duplicate(true);cache_bank=bank
 constructions+=1
 metrics={"warm":false,"ms":float(Time.get_ticks_usec()-t)/1000.,"lots":d.lots,"unique":d.unique,"constructions":constructions,"reutilisations":reutilisations,"evictions":evictions}
 return true
func banque(cle:String,plan:Dictionary)->Dictionary:
 if not valide(cle) or plan!=cache_plan:return {}
 return cache_bank.duplicate()
