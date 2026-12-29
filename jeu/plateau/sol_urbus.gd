extends RefCounted
## Chaque cellule contient les triangles complets dont le coin minimal
## tombe dans ses 32 m. La lecture prend en compte le débord de ces faces.
# Les rares triangles dépassant la marge constituent un lot permanent.
const FIXE=Vector2i(0x7fffffff,0x7fffffff)
const RAYON=64.
const RETRAIT=116.
const MARGE=8.
var fichiers:Array[FileAccess]=[]
var pas:=0
var debord:=0
var index:Dictionary[Vector2i,Vector4i]={}
var actifs:Dictionary[Vector2i,StaticBody3D]={}
var corps:Dictionary[RID,bool]={}
var salle:Node3D
var couche:=0
var vue:=Vector2.INF
var pied:=Vector2.INF
var lointain:=false
var nombre:=0
var triangles:=0
var lus:=0
var duree_us:=0
var pic_us:=0

func ouvrir(noeud:Node3D,masque:int) -> bool:
	var fichier:=FileAccess.open("res://monde/sol_urbus.bin",FileAccess.READ)
	if not fichier or fichier.get_buffer(4).get_string_from_ascii()!="SU05": return false
	fichiers.append(fichier)
	pas=fichier.get_32()
	debord=fichier.get_32()
	var n:=fichier.get_32()
	if pas<1 or debord<1 or n<=0 or 16+20*n>fichier.get_length(): return false
	var donnees:=fichier.get_buffer(20*n)
	var debut:=16+20*n
	var base:=0
	for i in n:
		var j:=i*20
		var cle:=Vector2i(donnees.decode_s32(j),donnees.decode_s32(j+4))
		var lot:=Vector3i(donnees.decode_u32(j+8),donnees.decode_u32(j+12),donnees.decode_u32(j+16))
		if index.has(cle) or lot.x!=debut or lot.y<=0 or lot.z<=0 or lot.z%36!=0: return false
		# Chaque partie s’arrête à la fin d’un secteur compressé.
		if debut-base==fichier.get_length():
			base=debut
			fichier=FileAccess.open("res://monde/sol_urbus_%02d.bin"%fichiers.size(),FileAccess.READ)
			if not fichier: return false
			fichiers.append(fichier)
		if debut-base+lot.y>fichier.get_length(): return false
		index[cle]=Vector4i(lot.x-base,lot.y,lot.z,fichiers.size()-1)
		debut+=lot.y
		nombre+=lot.z/36
	if debut-base!=fichier.get_length(): return false
	salle=noeud
	couche=masque
	if index.has(FIXE): _charger(FIXE)
	return true

# Sur une installation privée de son index, les GLB gardent leurs coques
# propres. Les troncs de série ont deux patrons joints au plan de vallée.
static func troncs_de_secours(parent:Node3D,masque:int,plan:Dictionary) -> void:
	if not plan.has("futs"): return
	var faces:=PackedVector3Array()
	for nom:String in plan.motifs:
		if not nom.begins_with("Bosquet"): continue
		for pose:Array in plan.motifs[nom]:
			if pose.size()!=8: continue
			var n:=int(pose[7])
			var centre:=Vector3(pose[0],pose[1],pose[2])
			var e:=float(pose[4])
			var h:=float(pose[5]) if n==6 else 1.
			for v:Array in plan.futs[str(n)]:
				faces.append(centre+Vector3(v[0]*e,v[1]*h if v[1]>0. else v[1],v[2]*e))
			if faces.size()>=90000:
				_corps(parent,masque,faces)
				faces.clear()
	if not faces.is_empty(): _corps(parent,masque,faces)

func _charger(cle:Vector2i) -> void:
	var t:=Time.get_ticks_usec()
	var lot:=index[cle]
	var fichier:=fichiers[lot.w]
	fichier.seek(lot.x)
	var donnees:=fichier.get_buffer(lot.y).decompress(lot.z,FileAccess.COMPRESSION_DEFLATE)
	var corps_sol:=_corps(salle,couche,donnees.to_vector3_array())
	actifs[cle]=corps_sol
	corps[corps_sol.get_rid()]=true
	triangles+=lot.z/36
	lus+=1
	var dt:=Time.get_ticks_usec()-t
	duree_us+=dt
	pic_us=maxi(pic_us,dt)

static func _corps(parent:Node3D,masque:int,faces:PackedVector3Array) -> StaticBody3D:
	var forme:=ConcavePolygonShape3D.new()
	forme.backface_collision=true
	forme.set_faces(faces)
	var support:=CollisionShape3D.new()
	support.shape=forme
	var solide:=StaticBody3D.new()
	solide.collision_layer=masque
	solide.collision_mask=0
	solide.add_child(support)
	parent.add_child(solide)
	return solide

func _autour(a:Vector2,b:Vector2,r:float) -> void:
	var debut:=Vector2i(((a.min(b)-Vector2.ONE*(debord+r))/pas).floor())
	var fin:=Vector2i(((a.max(b)+Vector2.ONE*r)/pas).floor())
	for z in range(debut.y,fin.y+1):
		for x in range(debut.x,fin.x+1):
			var cle:=Vector2i(x,z)
			if not actifs.has(cle) and index.has(cle): _charger(cle)

func _proche(q:Vector2,centre:Vector2) -> bool:
	return absf(q.x-centre.x)<RAYON-MARGE and absf(q.y-centre.y)<RAYON-MARGE

func sonder(a:Vector3,b:Vector3) -> void:
	var q:=Vector2(a.x,a.z)
	var fin:=Vector2(b.x,b.z)
	if (_proche(q,vue) and _proche(fin,vue)) or (_proche(q,pied) and _proche(fin,pied)): return
	if q.distance_squared_to(fin)>4096.:
		var n:=ceili(q.distance_to(fin)/64.)
		for i in n: _autour(q.lerp(fin,float(i)/n),q.lerp(fin,float(i+1)/n),1.)
	else:
		_autour(q,fin,1.)
	lointain=true

func suivre(oeil:Vector3,appui:Vector3) -> void:
	var a:=Vector2(oeil.x,oeil.z)
	var b:=Vector2(appui.x,appui.z)
	if not lointain and a.distance_squared_to(vue)<MARGE*MARGE and b.distance_squared_to(pied)<MARGE*MARGE: return
	vue=a
	pied=b
	lointain=false
	_autour(a,a,RAYON)
	if a!=b: _autour(b,b,RAYON)
	for cle:Vector2i in actifs.keys():
		if cle==FIXE: continue
		var bas:=Vector2(cle)*pas
		var haut:=bas+Vector2.ONE*(pas+debord)
		if a.distance_squared_to(a.clamp(bas,haut))<RETRAIT*RETRAIT or b.distance_squared_to(b.clamp(bas,haut))<RETRAIT*RETRAIT: continue
		var n:=actifs[cle]
		triangles-=index[cle].z/36
		corps.erase(n.get_rid())
		actifs.erase(cle)
		salle.remove_child(n)
		n.queue_free()

func bilan() -> Dictionary:
	return {"secteurs":actifs.size(),"disponibles":index.size(),"triangles":triangles,"total":nombre,
		"lus":lus,"cumul_ms":duree_us*.001,"pic_ms":pic_us*.001}
