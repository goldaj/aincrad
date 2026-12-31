extends RefCounted
## Prototype CPU only: replay native metric operations, not a byte/vertex cache.
## Whitelist of 5 primitive calls, shared triangulation templates; no code loading.
## Input must come from an author-approved static recipe. Does not route game E.

const MAX_RECIPE := 64_000_000
const MAX_COMMANDS := 30_000
const MAT_TILE := {1:Vector2(2.9,2.45),2:Vector2(2.8,1.35),3:Vector2(4.1,4.1),4:Vector2(3.4,2.05),5:Vector2(2.9,4.5),8:Vector2(2.9,2.45),20:Vector2(2.7,2.7),21:Vector2(1.3,1.3),22:Vector2(1.87,.62)}
const DECAL_MATS := [2,3,5,20,22]
const SMOOTH_FUT := [9,20,23,24,25,7]
const SMOOTH_SPHERE := [10,42,9,25,23,24,20,7]
var vertices := PackedVector3Array()
var normals := PackedVector3Array()
var uv := PackedVector2Array()
var uv2 := PackedVector2Array()
var colors := PackedColorArray()
var indices := PackedInt32Array()
var patterns:Array
var pattern_ids:Array
var face_index := 0
var decal := Vector2.ZERO
var coord_base:Variant = null
var invalid := false
var vitrine := 3
var code := ""

static func load_recipe(path:String) -> Dictionary:
 var bytes:=FileAccess.get_file_as_bytes(path)
 if path.ends_with('.gz'):
  bytes=bytes.decompress_dynamic(MAX_RECIPE,FileAccess.COMPRESSION_GZIP)
 if bytes.is_empty() or bytes.size()>MAX_RECIPE:return {}
 var p:Variant=JSON.parse_string(bytes.get_string_from_utf8())
 if not p is Dictionary or p.get('format','')!='aincrad.recette-compacte/1':return {}
 if not p.has('shape') or not p.has('plan_fields') or p.shape.size()>512:return {}
 return p

func v(a:Variant)->Vector3:
 if a is Vector3:return a
 if not a is Array or a.size()!=3:invalid=true;return Vector3.ZERO
 return Vector3(float(a[0]),float(a[1]),float(a[2]))

func c(a:Variant)->Color:
 if a is Color:return a
 if not a is Array or a.size()!=3:invalid=true;return Color(1,0,1)
 return Color(float(a[0]),float(a[1]),float(a[2]),1.)

func pigment(t:Color,k:float)->Color:
 return Color(minf(1.,t.r*k),minf(1.,t.g*k),minf(1.,t.b*k),1.)

func orient(p:Vector3)->Vector3:
 if coord_base==null:return p
 var a:float=coord_base[0];var b:float=coord_base[1]
 return Vector3(a*p.x-b*p.z,p.y,b*p.x+a*p.z)

func fibre(p:Vector3):
 var a:=sin(17.314*p.x+11.517*p.y+7.113*p.z)
 var b:=cos(9.312*p.x-21.731*p.y+27.473*p.z)
 decal=Vector2(fposmod(.127*p.x+.536*p.z+.76*a,1.),fposmod(.254*p.y+.217*p.z+.578*b,1.))

func face(raw:Array,t:Color,mat:int,manual:Variant=null,vent:Variant=0.,tones:Variant=null,custom:Variant=null):
 if raw.size()<3 or raw.size()>512 or face_index>=pattern_ids.size():invalid=true;return
 var pts:Array[Vector3]=[]
 for q in raw:
  var p:=orient(v(q))
  if coord_base!=null:p+=v(coord_base[2])
  if not p.is_finite():invalid=true;return
  pts.append(p)
 var u:Vector3=(pts[1]-pts[0]).normalized()
 var n:Vector3=u.cross(pts[-1]-pts[0]).normalized()
 var j:Vector3=n.cross(u)
 if n.is_zero_approx():invalid=true;return
 # Blender normals are polygon area-weighted (non-planar quads occur in cloth).
 var render_normal:=Vector3.ZERO
 for q in range(pts.size()):render_normal+=(pts[q]-pts[0]).cross(pts[(q+1)%pts.size()]-pts[0])
 render_normal=render_normal.normalized()
 var dims:Vector2=MAT_TILE.get(mat,Vector2.ONE)
 # Native glass encodes pane-local UV and panorama sector in UV2.y.
 if mat==6:
  var horizontal:=Vector3.UP.cross(n).normalized();var xx:Array[float]=[];var yy:Array[float]=[]
  for pt in pts:xx.append(pt.dot(horizontal));yy.append(pt.y)
  var mi_x:float=xx.min();var ma_x:float=xx.max();var mi_y:float=yy.min();var ma_y:float=yy.max()
  var ww:=ma_x-mi_x;var hh:=ma_y-mi_y;vent=5.
  if ww>.547 and hh>.61:
   if manual==null:
    manual=[]
    for k in range(pts.size()):manual.append([(xx[k]-mi_x)/ww,(ma_y-yy[k])/hh])
   var mean_x:=0.;var mean_y:=0.
   for k in range(pts.size()):mean_x+=xx[k];mean_y+=yy[k]
   var lieu:float=(mean_x/pts.size())*.777+mean_y/pts.size()
   vent=float(vitrine if mi_y<3.01 else 3)+posmod(int(floor(lieu*7.)),8)*.0625
  if float(vent)<4.:
   var mean:=Vector3.ZERO
   for pt in pts:mean+=pt
   mean/=float(pts.size());var usage:=7 if mean.y>3.64 else int({"Armes":8,"Boutique":9,"Occasion":10,"Auberge":11,"Ferme":12,"Grange":12,"Ecurie":12,"Remise":12,"Remise1":12,"Cabane":12}.get(code,6))
   vent=float(usage)+posmod(int(round(17*mean.x+23*mean.z+11*mean.y)),16)/32.
 var start:=vertices.size()
 for i in range(pts.size()):
  var pt:Vector3=pts[i];vertices.append(pt)
  var supplied:=orient(v(custom[i])).normalized() if custom!=null else render_normal
  normals.append(render_normal if supplied.is_zero_approx() else supplied)
  var tex:Vector2
  if manual!=null:tex=Vector2(float(manual[i][0]),float(manual[i][1]))
  else:tex=Vector2((pt-pts[0]).dot(u)/dims.x,-(pt-pts[0]).dot(j)/dims.y)
  if mat in DECAL_MATS:tex+=decal
  uv.append(tex)
  # Blender UV V inversion is reversed by glTF exporter: original vent is UV2.y.
  uv2.append(Vector2(float(mat),float(vent[i] if vent is Array else vent)))
  var col:=c(tones[i]) if tones!=null else t
  # Native GLB packs COLOR_0 as normalized uint16 before Godot's RGBA8.
  colors.append(Color(roundf(col.r*65535.)/65535.,roundf(col.g*65535.)/65535.,roundf(col.b*65535.)/65535.,1.))
 var pattern_id:int=pattern_ids[face_index];if pattern_id<0 or pattern_id>=patterns.size():invalid=true;return
 var pat:Array=patterns[pattern_id]
 for tri in pat:
  if tri.size()!=3 or mini(int(tri[0]),mini(int(tri[1]),int(tri[2])))<0 or int(tri[0])>=pts.size() or int(tri[1])>=pts.size() or int(tri[2])>=pts.size():invalid=true;return
  # Godot front faces are clockwise; native Blender/glTF triangles are CCW.
  indices.append(start+int(tri[0]));indices.append(start+int(tri[2]));indices.append(start+int(tri[1]))
 face_index+=1

func bloc(p:Vector3,size:Array,t:Color,mat:int,axes:Array,underside:bool,swaps:Array=[]):
 fibre(p)
 var lo:float=minf(float(size[0]),minf(float(size[1]),float(size[2])))
 var hi:float=maxf(float(size[0]),maxf(float(size[1]),float(size[2])))
 if mat in [2,22] and lo>=.108 and hi>.492:
  var k:=0
  for i in range(1,3):
   if float(size[i])>float(size[k]):k=i
  taille_douce(p,size,t,mat,axes,k,minf(.024,lo*.127));return
 var a:=v(axes[0])*float(size[0])*.5;var b:=v(axes[1])*float(size[1])*.5;var cc:=v(axes[2])*float(size[2])*.5
 var basis_faces:Array=[[a,b,cc],[cc,b,-a],[cc,a,b]]
 for face_no in range(3):
  var arr:Array=basis_faces[face_no];var u:Vector3=arr[0];var vv:Vector3=arr[1];var n:Vector3=arr[2]
  if mat in [2,5] and (bool(swaps[face_no]) if swaps.size()==3 else ((u.length()<vv.length())==(mat==2))):
   var old:=u;u=vv;vv=-old
  for s in [-1,1]:
   if not underside and (s*n).normalized().y<-.99:continue
   var q:Vector3=p+float(s)*n;var x:Vector3=u*float(s)
   face([q-x-vv,q+x-vv,q+x+vv,q-x+vv],t,mat)

func taille_douce(p:Vector3,size:Array,t:Color,mat:int,axes:Array,k:int,coupe:float):
 fibre(p)
 var ai:=(k+1)%3;var bi:=(k+2)%3
 var u:=v(axes[ai]);var vv:=v(axes[bi]);var along:=v(axes[k])
 var g:float=float(size[ai])*.5;var h:float=float(size[bi])*.5;var r:float=float(size[k])*.5
 var d:=minf(coupe,minf(g*.69,h*.69))
 var ring:Array[Vector3]=[]
 for q in [[g-d,h],[-g+d,h],[-g,h-d],[-g,-h+d],[-g+d,-h],[g-d,-h],[g,-h+d],[g,h-d]]:
  ring.append(p+float(q[0])*u+float(q[1])*vv)
 var low:Array[Vector3]=[];var high:Array[Vector3]=[]
 for q in ring:low.append(q-along*r);high.append(q+along*r)
 for i in range(8):
  var j:=(i+1)%8;face([high[i],low[i],low[j],high[j]],pigment(t,1.115) if i%2 else t,mat)
 face(high,t,mat);low.reverse();face(low,t,mat)

func axial(axis:Vector3)->Array[Vector3]:
 var i:=axis.normalized();var j:=Vector3(0,0,1) if absf(i.y)>.91 else Vector3.UP;var k:=i.cross(j).normalized()
 return [i,k.cross(i),k]

func fut(a:Vector3,b:Vector3,r0:float,r1:float,t:Color,mat:int,n:int,cap:bool,nuance:float,angle:float):
 if n<3 or n>256:invalid=true;return
 var d:=b-a;var axes:=axial(d);var j:Vector3=axes[1];var k:Vector3=axes[2]
 var low:Array[Vector3]=[];var high:Array[Vector3]=[];var norma:Array[Vector3]=[]
 var smooth:=n>=8 and mat in SMOOTH_FUT
 for i in range(n):
  var u:=j*cos(TAU*i/n+angle)+k*sin(TAU*i/n+angle)
  low.append(a+r0*u);high.append(b+r1*u)
  if smooth:norma.append((u+d*((r0-r1)/maxf(d.length_squared(),.000001))).normalized())
 var dims:Vector2=MAT_TILE.get(mat,Vector2.ONE);var pas:float=(r0+r1)*PI/n/dims.x;var hy:=d.length()/dims.y
 for i in range(n):
  var u:=(i+1)%n;var tex:Array=[[i*pas,hy],[(i+1)*pas,hy],[(i+1)*pas,0.],[i*pas,0.]]
  if mat==2:
   for m in range(4):tex[m]=[tex[m][1],tex[m][0]]
  var col:=pigment(t,1.+nuance*cos(i*83)) if nuance!=0. else t
  if r1<=.00001:face([low[i],low[u],high[u]],col,mat,tex.slice(0,3))
  else:face([low[i],low[u],high[u],high[i]],col,mat,tex,0.,null,[norma[i],norma[u],norma[u],norma[i]] if smooth else null)
 if cap:
  low.reverse();face(low,t,mat)
  if r1>.00001:face(high,t,mat)

func sphere_face(points:Array,t:Color,mat:int,p:Vector3,r:Vector3):
 var ns:Variant=null
 if mat in SMOOTH_SPHERE and minf(r.x,minf(r.y,r.z))>0.:
  ns=[]
  for pt in points:
   var q:Vector3=pt-p;ns.append(Vector3(q.x/(r.x*r.x),q.y/(r.y*r.y),q.z/(r.z*r.z)).normalized())
 face(points,t,mat,null,0.,null,ns)

func boule(p:Vector3,r:Vector3,t:Color,mat:int,n:int,levels:int,nuance:float):
 if n<3 or n>256 or levels<2 or levels>128:invalid=true;return
 var north:=p+Vector3.UP*r.y;var south:=p-Vector3.UP*r.y
 var previous:Array[Vector3]=[]
 for j in range(1,levels):
  var h:=PI*j/levels;var a:=sin(h);var ring:Array[Vector3]=[]
  for i in range(n):ring.append(p+Vector3(r.x*a*cos(TAU*i/n),r.y*cos(h),r.z*a*sin(TAU*i/n)))
  for i in range(n):
   var u:=(i+1)%n;var col:=pigment(t,1.+nuance*sin(i*701+j*49)+.21*cos(h))
   if j==1:sphere_face([north,ring[u],ring[i]],col,mat,p,r)
   else:sphere_face([previous[i],previous[u],ring[u],ring[i]],col,mat,p,r)
   if j==levels-1:sphere_face([ring[i],ring[u],south],pigment(col,.91),mat,p,r)
  previous=ring

# Native curtain profile (charpente_logis.retombe), all pleats and hems retained.
func pli(p:Dictionary,i:float,t:float)->Array:
 var w:float=p.w;var f:=.332+.668*minf(1.,absf(t-.388)*2.381);var largeur:=w*f;var u:=i-.5
 var a:=TAU*(u*4.223+.124*t+.027*sin(t*8.15))
 return [float(p.x)+float(p.s)*((w-largeur)*.283+w*.119*sin(PI*t)+u*largeur),float(p.y)+t*float(p.h)-.021*cos(5.3*i)-.108*(1.-t)*(.5+u*.44),.052*sin(a)*f+.011*sin(2*a)+.121*pow(t-.46,2)+float(p.passe)]

func retombe(p:Dictionary):
 var vs:Array=[0.,.017,.024,.044,.057,.137,.261,.364,.417,.542,.72,.84,.964,.977,1.]
 var ax:Array=[Vector3.RIGHT,Vector3.UP,Vector3(0,0,1)];var t:=c(p.ton);var gold:=c(p.or);var bronze:=c(p.bronze);var s:float=p.s;var passe:float=p.passe
 for j in range(24):
  var u:=j/24.;var vv:=(j+1)/24.
  for k in range(vs.size()-1):
   var b:float=vs[k];var cc:float=vs[k+1];var soie:=gold if k in [1,3,7,12] or j in [1,22] else t
   face([pli(p,u,b),pli(p,vv,b),pli(p,vv,cc),pli(p,u,cc)],pigment(soie,.889+.116*sin(u*TAU*4.2)),21)
 for i in range(5):
  var q:Array=pli(p,i*.205+.09,1.)
  bloc(Vector3(q[0],float(q[1])+.031,q[2]),[.047,.149,.05],t,21,ax,true)
 var q:Array=pli(p,.5,.364);var u:float=q[0];var vv:float=q[1]
 for off in [0.,.019]:
  fut(Vector3(u,vv+.061,passe+.083+off),Vector3(u-s*.077,vv-.327,passe+.121+off),.012,.012,gold,21,6,false,0.,0.)
 boule(Vector3(u-s*.077,vv-.325,passe+.13),Vector3(.044,.045,.045),bronze,9,7,4,.08)
 fut(Vector3(u-s*.071,vv-.349,passe+.126),Vector3(u-s*.078,vv-.462,passe+.139),.027,.049,c(p.gland),21,8,true,0.,0.)

# Tile repetition with native sampled palette indices/scalars; no stored coords.
func pavage(p:Dictionary):
 var x:float=p.x;var z:float=p.z;var l:float=p.l;var d:float=p.d;var y:float=p.y;var w:float=p.module[0];var h:float=p.module[1];var joint:float=p.joint;var mat:int=p.mat;var ax:Array=[Vector3.RIGHT,Vector3.UP,Vector3(0,0,1)]
 bloc(Vector3(x,y-.08,z),[l,.15,d],c(p.base_tone),0,ax,true)
 var z0:=z-d/2.;var i:=0;var cursor:=0
 while z0<z+d/2.-.0001:
  var z1:=minf(z0+h,z+d/2.);var x0:=x-l/2.;var u:=w*.5 if bool(p.quinconce) and i%2 else w
  while x0<x+l/2.-.0001:
   var x1:=minf(x0+u,x+l/2.)
   if minf(z1-z0,x1-x0)>joint and minf(z1-z0,x1-x0)-joint>.00001:
    if cursor>=p.seq.size():invalid=true;return
    var e:Array=p.seq[cursor];var col:=pigment(c(p.palette[int(e[0])]),float(e[1]));var mask:int=e[2];var bits:Array=[]
    if mask>=0:
     for j in range(3):bits.append(bool(mask&(1<<j)))
    bloc(Vector3((x0+x1)/2.,y-.027,(z0+z1)/2.),[x1-x0-joint,.054,z1-z0-joint],col,mat,ax,true,bits);cursor+=1
   x0=x1;u=w
  z0=z1;i+=1
 if cursor!=p.seq.size():invalid=true

# Native profils.tour(): turned wood/metal profile with crease-aware normals.
func profile_normal(plis:Array[Vector2],i:int,j:int,doux:float)->Vector2:
 var a:Vector2=plis[i];var b:Vector2=plis[j];return (a+b).normalized() if a.dot(b)>doux else a

func profile_ring(centre:Vector3,axis:Vector3,cercles:Array[Vector3],point:Array)->Array[Vector3]:
 var ring:Array[Vector3]=[]
 for u in cercles:ring.append(centre+axis*float(point[0])+u*float(point[1]))
 return ring

func tour(p:Dictionary):
 var n:int=p.n;var profile:Array=p.profil;var center:=v(p.centre);var mat:int=p.mat;var tone:=c(p.ton);var axis:=Vector3(0,0,1) if p.frontal else Vector3.UP
 if n<3 or n>256 or profile.size()<2 or profile.size()>256:invalid=true;return
 var dirs:Array[Vector3]=[]
 for i in range(n):
  var a:=i*TAU/n;dirs.append(Vector3(-sin(a),cos(a),0) if p.frontal else Vector3(sin(a),0,cos(a)))
 var dims:Vector2=MAT_TILE.get(mat,Vector2(2.7,2.7));var plis:Array[Vector2]=[]
 for k in range(profile.size()-1):
  var a:Array=profile[k];var b:Array=profile[k+1];var dy:=float(b[0])-float(a[0]);var dr:=float(a[1])-float(b[1]);var mag:=sqrt(dy*dy+dr*dr)
  if mag<.000001:invalid=true;return
  plis.append(Vector2(dy/mag,dr/mag))
 var debut:=profile_ring(center,axis,dirs,profile[0]);if p.boucher:
  var cap:=debut.duplicate();cap.reverse();face(cap,tone,mat)
 var vv:=0.
 for k in range(profile.size()-1):
  var a:Array=profile[k];var b:Array=profile[k+1];var fin:=profile_ring(center,axis,dirs,b)
  var p0:=profile_normal(plis,k,maxi(k-1,0),float(p.doux));var p1:=profile_normal(plis,k,mini(k+1,plis.size()-1),float(p.doux));var n0:Array[Vector3]=[];var n1:Array[Vector3]=[]
  for u in dirs:n0.append(p0.x*u+p0.y*axis);n1.append(p1.x*u+p1.y*axis)
  var pas:=PI*(float(a[1])+float(b[1]))/(n*dims.x);var dy:=float(b[0])-float(a[0]);var dr:=float(b[1])-float(a[1]);var t:=vv-sqrt(dy*dy+dr*dr)/dims.y
  for i in range(n):
   var j:=(i+1)%n;var col:=pigment(tone,1.+float(p.nuance)*cos(71*i)) if float(p.nuance)!=0. else tone
   face([debut[i],debut[j],fin[j],fin[i]],col,mat,[[i*pas,vv],[(i+1)*pas,vv],[(i+1)*pas,t],[i*pas,t]],0.,null,[n0[i],n0[j],n1[j],n1[i]])
  debut=fin;vv=t
 if p.boucher:face(debut,tone,mat)

func generate(shape:Dictionary)->ArrayMesh:
 vertices.clear();normals.clear();uv.clear();uv2.clear();colors.clear();indices.clear();face_index=0;invalid=false
 if not shape.has_all(['commands','patterns','pattern_ids','faces','triangles']):return null
 patterns=shape['patterns'];pattern_ids=shape['pattern_ids']
 if pattern_ids.size()!=int(shape['faces']):return null
 if shape['commands'].size()>MAX_COMMANDS or pattern_ids.size()>MAX_COMMANDS*256:return null
 for cmd in shape['commands']:
  var p:Dictionary=cmd['p'];decal=Vector2(float(cmd['decal'][0]),float(cmd['decal'][1]));coord_base=cmd['base'];vitrine=int(cmd.get('vitrine',3));code=str(cmd.get('code',''));var before:=face_index
  match cmd['op']:
   'bloc':bloc(v(p.p),p.taille,c(p.ton),int(p.mat),p.axes,bool(p.dessous),p.get('grain_swaps',[]))
   'taille_douce':taille_douce(v(p.p),p.taille,c(p.ton),int(p.mat),p.axes,int(p.k),float(p.coupe))
   'fut':fut(v(p.a),v(p.b),float(p.r0),float(p.r1),c(p.ton),int(p.mat),int(p.n),bool(p.cap),float(p.nuance),float(p.angle))
   'boule':boule(v(p.p),v(p.taille),c(p.ton),int(p.mat),int(p.n),int(p.etages),float(p.nuance))
   'face':face(p.points,c(p.teinte),int(p.mat),p.uv,p.vent,p.tons,p.normales)
   'retombe':retombe(p)
   'pavage':pavage(p)
   'tour':tour(p)
   _:invalid=true
  if invalid or face_index-before!=int(cmd['face_count']):return null
 if face_index!=int(shape['faces']) or indices.size()/3!=int(shape['triangles']):return null
 var arrays:Array=[];arrays.resize(Mesh.ARRAY_MAX)
 arrays[Mesh.ARRAY_VERTEX]=vertices;arrays[Mesh.ARRAY_NORMAL]=normals;arrays[Mesh.ARRAY_TEX_UV]=uv;arrays[Mesh.ARRAY_TEX_UV2]=uv2;arrays[Mesh.ARRAY_COLOR]=colors;arrays[Mesh.ARRAY_INDEX]=indices
 # Generate the tangent basis from full-precision input arrays before ArrayMesh
 # packs normals. This matches the importer route better than decoding and
 # regenerating from an already packed ArrayMesh.
 var st:=SurfaceTool.new();st.create_from_arrays(arrays,Mesh.PRIMITIVE_TRIANGLES);st.generate_tangents()
 var final_arrays:Array=st.commit_to_arrays()
 var final_normals:PackedVector3Array=final_arrays[Mesh.ARRAY_NORMAL];var final_tangents:PackedFloat32Array=final_arrays[Mesh.ARRAY_TANGENT]
 for q in shape.get('normal_residuals',[]):
  var i:int=q[0];if i<0 or i>=final_normals.size():return null
  final_normals[i]=Vector3(q[1],q[2],q[3])
 for q in shape.get('tangent_residuals',[]):
  var i:int=q[0]*4;if i<0 or i+3>=final_tangents.size():return null
  for j in range(4):final_tangents[i+j]=q[j+1]
 final_arrays[Mesh.ARRAY_NORMAL]=final_normals;final_arrays[Mesh.ARRAY_TANGENT]=final_tangents
 var mesh:=ArrayMesh.new();mesh.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,final_arrays);return mesh

static func build_bank(recipe:Dictionary)->Dictionary:
 var bank:Dictionary={}
 if recipe.get('format','')!='aincrad.recette-compacte/1':return bank
 var total:=0
 var gen:Variant=new()
 for name in recipe.shape:
  var shape:Dictionary=recipe.shape[name];total+=int(shape['faces'])
  if total>1_000_000:return {}
  var mesh:Mesh=gen.generate(shape)
  if mesh==null:push_error('Lot refused: '+str(name));return {}
  bank[name]=mesh
 return bank


# Streaming container: explicit lengths, SHA-256 per compressed and raw block;
# only trusted static local resources, no URL or code execution. A successful
# cache alias is exactly identical command data, including shading corrections.
static func load_stream(path:String)->Dictionary:
 var file:=FileAccess.open(path,FileAccess.READ)
 if file==null or file.get_length()<8:return {}
 if file.get_buffer(4).get_string_from_ascii()!='AIR1':return {}
 var head_size:=file.get_32()
 if head_size<2 or head_size>1_000_000 or head_size>file.get_length()-8:return {}
 var decode_start:=Time.get_ticks_usec()
 var header:Variant=JSON.parse_string(file.get_buffer(head_size).get_string_from_utf8())
 if not header is Dictionary or header.get('format','')!='aincrad.recette-air/1':return {}
 if not header.has('entries') or not header.has('aliases') or not header.has('plan_fields') or not header.has('payload_bytes'):return {}
 if not header.entries is Dictionary or not header.aliases is Dictionary or not header.plan_fields is Dictionary:return {}
 if header.entries.is_empty() or header.aliases.is_empty() or header.entries.size()>512 or header.aliases.size()>512 or int(header.payload_bytes)!=file.get_length()-8-head_size:return {}
 var hex_pattern:=RegEx.new();hex_pattern.compile('^[0-9a-f]{64}$');var lot_pattern:=RegEx.new();lot_pattern.compile('^[A-Za-z0-9_]{1,100}$')
 for name in header.aliases:
  if not lot_pattern.search(str(name)) or not header.aliases[name] is String or not header.entries.has(header.aliases[name]):return {}
 var payload_start:=8+head_size;var ranges:Array=[]
 for key in header.entries:
  if not hex_pattern.search(str(key)) or not header.entries[key] is Dictionary:return {}
  var entry:Dictionary=header.entries[key];if not entry.has_all(['offset','bytes','raw_bytes','sha256']) or not hex_pattern.search(str(entry.sha256)):return {}
  for field in ['offset','bytes','raw_bytes']:
   if not entry[field] is float and not entry[field] is int:return {}
   var number:float=entry[field];if not is_finite(number) or number!=floor(number):return {}
  var start:int=entry.offset;var size:int=entry.bytes;var raw_size:int=entry.raw_bytes
  if start<0 or size<1 or size>16_000_000 or raw_size<1 or raw_size>16_000_000 or start+size>int(header.payload_bytes):return {}
  ranges.append([start,start+size])
 ranges.sort_custom(func(a,b):return a[0]<b[0]);var expected:=0
 for q in ranges:
  if int(q[0])!=expected:return {}
  expected=int(q[1])
 if expected!=int(header.payload_bytes):return {}
 var decoded:Dictionary={};var bank:Dictionary={};var total_faces:=0;var mesh_ms:=0.;var decode_ms:float=(Time.get_ticks_usec()-decode_start)/1000.;var gen:Variant=new()
 for name in header.aliases:
  var key:String=str(header.aliases[name]);if not header.entries.has(key):return {}
  if decoded.has(key):bank[name]=decoded[key];continue
  var begin:=Time.get_ticks_usec();var entry:Dictionary=header.entries[key];file.seek(payload_start+int(entry.offset));var packed:=file.get_buffer(int(entry.bytes))
  if packed.size()!=int(entry.bytes):return {}
  var h:=HashingContext.new();h.start(HashingContext.HASH_SHA256);h.update(packed);if h.finish().hex_encode()!=str(entry.sha256):return {}
  var raw:=packed.decompress_dynamic(int(entry.raw_bytes),FileAccess.COMPRESSION_GZIP)
  if raw.size()!=int(entry.raw_bytes):return {}
  h.start(HashingContext.HASH_SHA256);h.update(raw);if h.finish().hex_encode()!=key:return {}
  var shape:Variant=JSON.parse_string(raw.get_string_from_utf8());if not shape is Dictionary or not shape.has_all(['commands','patterns','pattern_ids','faces','triangles']):return {}
  if not shape.commands is Array or not shape.patterns is Array or not shape.pattern_ids is Array:return {}
  total_faces+=int(shape['faces']);if total_faces>1_000_000:return {}
  decode_ms+=(Time.get_ticks_usec()-begin)/1000.;begin=Time.get_ticks_usec()
  var mesh:Mesh=gen.generate(shape);if mesh==null:push_error('Lot refused: '+str(name));return {}
  mesh_ms+=(Time.get_ticks_usec()-begin)/1000.;decoded[key]=mesh;bank[name]=mesh
  shape=null;raw.clear();packed.clear()
 file.close()
 return {'plan_fields':header.plan_fields,'sample':header.sample,'bank':bank,'lots':header.aliases.size(),'unique':decoded.size(),'decode_ms':decode_ms,'mesh_ms':mesh_ms}
