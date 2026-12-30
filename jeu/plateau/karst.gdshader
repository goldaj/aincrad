shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
#include "res://plateau/brumes_rovia.gdshaderinc"
#include "res://rendu/air.gdshaderinc"
uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
varying vec3 monde;
varying float etage;
varying vec3 initial;
void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	etage=VERTEX.y;
	initial=MODEL_MATRIX[3].xyz;
}

Surface parement(vec2 p,float matiere) {
	return scan(matiere,p,dFdx(p),dFdy(p));
}

void fragment() {
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	vec3 masque=pow(abs(n),vec3(3.));
	masque/=max(.01,dot(masque,vec3(1.)));
	vec2 u=monde.zy;
	vec2 v=monde.xy;
	vec2 t=monde.xz;
	vec2 q=t+vec2(.511,-.43)*monde.y;
	float nuage=texture(bruit,q*.041).r;
	float rouille=texture(bruit,q*.239).r;
	float silex=texture(bruit,q*.633).r;
	float herbe=texture(bruit,q*.082).r;
	float trait=texture(bruit,vec2((t.x+t.y)*.129,monde.y*.022)).r;
	float mouille=1.-smoothstep(.931,2.13,monde.y+.476*silex-.31);
	float cote=1.-smoothstep(.0,.11,etage);
	float creux=.64+.36*smoothstep(-.01,.51,etage);
	vec3 mat=COLOR.rgb;
	float basaltique=1.-smoothstep(.146,.41,mat.r);
	mat=mix(mat,vec3(.197,.217,.254),.29*basaltique);
	Surface sx=parement(u*.242,7.);
	Surface sy=parement(t*.241,7.);
	Surface sz=parement(v*.235,7.);
	vec3 roche=masque.x*sx.albedo+masque.y*sy.albedo+masque.z*sz.albedo;
	vec3 relief=vec3(.0,sx.pente.y,sx.pente.x)*masque.x+
		vec3(sy.pente.x,.0,sy.pente.y)*masque.y+vec3(sz.pente.x,sz.pente.y,.0)*masque.z;
	float f=clamp(.721*rouille+.41*trait+.57*nuage-.37,.0,1.);
	vec3 ton=mat*(.253+1.896*roche)*mix(vec3(.559,.717,.88),vec3(1.168,1.08,.917),f);
	float strie=texture(bruit,vec2(monde.y*1.418+.137*nuage,(t.x-t.y)*.052)).r;
	float depot=smoothstep(.372,.75,trait*.65+herbe*.44+.21*rouille);
	vec3 cendre=mix(vec3(.572,.599,.64),vec3(.82,.763,.712),strie);
	ton*=mix(vec3(.607,.764,.839),vec3(1.17,1.076,.956),depot);
	ton=mix(ton,cendre,smoothstep(.691,.838,strie)*.146*(1.-basaltique));
	// Dépôts propres aux vasques, continus entre deux blocs voisins.
	float roux=1.-smoothstep(171.,768.,length(t-vec2(-3046.,-1611.)));
	float craie=1.-smoothstep(194.,658.,length(t-vec2(-2277.,-2404.)));
	float ombre=1.-smoothstep(231.,681.,length(t-vec2(-614.,-903.)));
	float bleu=1.-smoothstep(171.,323.,length(t-vec2(.0,-170.)));
	float bande=sin(monde.y*2.174+.687*rouille+1.316*nuage);
	float trait_noir=smoothstep(.563,.891,bande)*(1.-smoothstep(143.,538.,length(VERTEX)));
	ton*=mix(vec3(1.),vec3(1.371,.829,.612),roux*(.58+.411*depot));
	ton*=mix(vec3(1.),vec3(1.341,1.283,1.243),craie);
	ton*=mix(vec3(1.),vec3(.461,.548,.693),ombre);
	ton*=mix(vec3(1.),vec3(.63,.863,1.127),bleu);
	ton*=1.-.271*trait_noir*max(basaltique,roux);
	ton*=.742+.49*silex;
	float seuil=.54-.34*max(.0,n.y)-.206*smoothstep(.91,1.,etage);
	float tapis=smoothstep(seuil,seuil+.27,.37*nuage+.35*rouille+.23*trait+.087*silex);
	Surface mousse=parement(q*.578,8.);
	vec3 lichen=mousse.albedo*vec3(1.04,1.69,1.21)*mix(.636,1.379,herbe);
	ton=mix(ton,lichen,tapis*(1.-basaltique*.69)*.92);
	ton*=mix(vec3(1.),vec3(.514,.676,.718),mouille);
	ton*=creux;
	ALBEDO=ton;
	NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*relief*.79);
	ROUGHNESS=mix(.923,.293,max(mouille,.47*depot));
	AO=.586+.382*(masque.x*sx.cavite+masque.y*sy.cavite+masque.z*sz.cavite);
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	FOG=banc_du_lac(monde,CAMERA_POSITION_WORLD,TIME,soir,soleil,FOG);
}
