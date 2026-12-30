shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
// Le ton bleuté et les cicatrices d'appareil se perdent dans la poussière
// de la cuvette. L'enclave du nord a sa propre lisière dans le second masque.
#include "res://rendu/matiere.gdshaderinc"
#include "res://rendu/air.gdshaderinc"
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
varying vec3 monde;
varying vec3 normale;

void vertex() {
	monde=VERTEX;
	normale=NORMAL;
}

vec3 appareil(vec2 p,float flou) {
	vec2 st=mat2(vec2(.976,-.218),vec2(.218,.976))*p*vec2(.812,1.202);
	st.x+=floor(st.y)*.5;
	vec2 d=fract(st);
	vec2 bord=min(d,vec2(1.)-d);
	float distance=min(bord.x,bord.y*.693);
	float fissure=1.-smoothstep(.004,.016+flou,distance);
	float biseau=1.-smoothstep(.014,.046+flou,distance);
	float variation=fract(52.982*fract(dot(floor(st),vec2(.06711056,.00583715))));
	return vec3(variation,fissure,biseau);
}

void fragment() {
	vec2 p=monde.xz;
	if (dot(p,p)>4840.*4840.) discard;
	float rayon=length(p);
	vec3 face=normalize(normale);
	vec2 pente=p+monde.y*vec2(.365,.271);
	float distance_oeil=length(monde-CAMERA_POSITION_WORLD);
	float terrain=texture(bruit,pente*.0076).r;
	float tache=texture(bruit,pente*.0524).r;
	float poudre=texture(bruit,pente*.236).r;
	float gravier=texture(bruit,pente*.821).r;
	float fissure=texture(bruit,pente*1.713).r;
	float bruit_voie=.29*poudre+.21*gravier+.156*tache-.331;
	float bord=UV.x+bruit_voie;
	float chemin=1.-smoothstep(-.38,.29,bord);
	float bas_cote=1.-smoothstep(-.31,1.79,bord);
	float val=1.-smoothstep(269.,462.,length(p)+57.*(terrain-.5));
	float ville=1.-smoothstep(363.,438.,max(abs(p.x-640.),abs(p.y-3730.)));
	float pres=smoothstep(.02,.88,UV.y+.45*(terrain-.55)+.24*(tache-.471));
	float bois=1.-smoothstep(331.,793.,length((p-vec2(1960.,-1630.))*vec2(.788,1.1)));
	float roche=smoothstep(.052,.274,1.-face.y+.063*(tache-.482));
	float flou=min(.49,max(fwidth(p.x),fwidth(p.y)));
	vec2 fond=pente*vec2(.247,.265);
	vec2 route=mat2(vec2(.991,.133),vec2(-.133,.991))*p*.286;
	vec2 dfx=dFdx(fond);
	vec2 dfy=dFdy(fond);
	vec2 rx=dFdx(route);
	vec2 ry=dFdy(route);
	if (distance_oeil<16. && qualite>=2) {
		vec3 oeil=normalize(CAMERA_POSITION_WORLD-monde);
		vec2 vers=oeil.xz/max(.38,oeil.y);
		fond=creuser(10.,fond,dfx,dfy,vers,.014);
		route=creuser(9.,route,rx,ry,vers,.012);
	}
	Surface base=scan(10.,fond,dfx,dfy);
	Surface banc=scan(7.,pente*.174,dfx*.68,dfy*.68);
	Surface pave=scan(9.,route,rx,ry);
	float affleure=smoothstep(.435,.792,.51*tache+.27*poudre+.38*terrain);
	float tuf=max(roche,affleure*(1.-ville*.86));
	Surface sol=transition(base,banc,tuf);
	vec3 suie=vec3(.084,.092,.127);
	vec3 ocre=vec3(.455,.332,.253);
	vec3 craie=vec3(.306,.304,.339);
	vec3 terre=mix(suie,craie,terrain*.78+.12*tache);
	terre=mix(terre,ocre,val*.71);
	terre=mix(terre,vec3(.2,.206,.229),bois*.718);
	terre*=.371+sol.albedo*2.17;
	terre*=.813+.217*gravier+.19*poudre;
	// À découvert les anciennes fondations ne suivent plus la voie actuelle.
	vec3 rang=appareil(p+vec2(.028,-.021)*(gravier-.52),flou*.39);
	float ruine=smoothstep(.43,.64,.19*poudre+.441*tache+.444*terrain+.34*ville);
	ruine*=1.-smoothstep(.044,.377,flou);
	ruine*=1.-.91*roche;
	terre=mix(terre,terre*vec3(.91,.957,1.047)*(.83+.29*rang.x)*
			(1.-.518*rang.y-.105*rang.z),ruine);
	// Aux pieds des façades, le pavement ancien affleure sous des plaques
	// d'argile, de mousse et de gravillon. La grande rue les interrompt.
	float calade=smoothstep(.04,.77,ville+.13*tache-.08);
	float drain=smoothstep(.42,.64,.31*terrain+.44*tache+.27*poudre+.21*fissure-.085);
	float humus=smoothstep(.37,.84,.42*terrain+.31*gravier+.38*poudre+.224*rang.y);
	humus*=smoothstep(-.7,1.6,bord)*drain;
	float ombre=clamp(1.-.223*rang.y*ruine-.14*humus,.44,1.);
	vec3 patine=vec3(.339,.394,.154)*(.19+.58*gravier+.478*tache);
	terre*=mix(vec3(.793,.787,.798),vec3(.512,.596,.732),calade);
	terre=mix(terre,terre*patine*1.713,humus*(.706+.214*ville));
	terre*=ombre;
	if (pres>.001) {
		Surface herbe=scan(12.,pente*.301,dfx*1.17,dfy*1.17);
		float vert=smoothstep(.13,.74,pres+.39*(tache-.5)+.28*(gravier-.45));
		vec3 pelouse=mix(vec3(.066,.152,.04),vec3(.394,.441,.122),.46*terrain+.51*poudre);
		terre=mix(terre,pelouse*(.41+herbe.albedo*2.18),vert);
		sol=transition(sol,herbe,vert);
	}
	vec3 voie=(.055+pave.albedo*.621)*mix(vec3(.84,.898,1.047),vec3(1.11,.871,.68),val);
	voie*=mix(vec3(1.),vec3(.562,.672,.912),bois*.739);
	voie*=.744+.392*poudre+.369*(tache-.5);
	// Deux cours de pierre soulignent les caniveaux encore en état.
	// Une empreinte large s'efface d'elle-même dans les vues lointaines.
	float proche=1.-smoothstep(.049,.389,flou);
	float rive=abs(UV.x+.259+bruit_voie*.172);
	float dalle=(1.-smoothstep(.099,.144+flou,rive))*proche;
	float filet=(1.-smoothstep(.016,.043+flou,abs(rive-.178)))*proche;
	float usure=smoothstep(.258,.59,.731*terrain+.21*poudre+.199*gravier);
	vec3 joint=mix(vec3(.715,.528,.393),vec3(.633,.676,.721),ville);
	voie=mix(voie,voie*joint*(1.834-.383*rang.y),dalle*usure);
	voie*=1.-.576*filet*usure;
	voie*=1.-.281*smoothstep(-1.5,-.05,bord);
	terre=mix(terre,terre*(.64+.196*gravier),bas_cote*(1.-chemin));
	terre=mix(terre,voie,chemin*.978);
	sol=transition(sol,pave,chemin);
	// Aux cinq ruptures de pente, l'argile rouge couvre les pierres froides.
	// Dans les dépressions les éclats de schiste et les herbes croisent le
	// bord des pavés. Les deux bandes usées suivent les rues en couronne.
	if (val>.0) {
		float anneau=abs(mod(rayon-23.5,45.)-22.5);
		float pente_couronne=val*smoothstep(12.3,19.1,anneau);
		float hors=val*smoothstep(.71,2.4,bord+gravier-.5);
		float accumulation=.57*tache+.27*poudre+.28*terrain+.153*fissure;
		float gratter=smoothstep(.467,.776,accumulation);
		float mine=val*(.19+.45*gratter+.296*pente_couronne);
		float mineraux=smoothstep(.53,.73,.583*gravier+.43*poudre+.286*tache-.044);
		float sombre=smoothstep(.417,.744,.612*terrain+.413*tache+.24*gravier-.09);
		float traverse=val*(1.-smoothstep(269.,309.,rayon))*smoothstep(27.,39.,rayon);
		float roue=abs(anneau-.819);
		float orniere=(1.-smoothstep(.012,.154+flou,roue+.072*(tache-.59)))*traverse*proche;
		vec3 scories=mix(vec3(.132,.088,.071),vec3(.439,.247,.144),.623*terrain+.372*poudre);
		scories*=.429+base.albedo*2.174;
		scories=mix(scories,vec3(.054,.051,.056)+banc.albedo*.233,mineraux*(.368+.532*sombre));
		float piquant=hors*smoothstep(.5,.762,accumulation-.117*gravier);
		vec3 herbes=mix(vec3(.05,.086,.036),vec3(.286,.304,.062),tache*.79+poudre*.23);
		scories=mix(scories,herbes*(.17+base.albedo*2.671),piquant);
		float boue=clamp(hors*(.47+.462*gratter)+pente_couronne*.291+
			(.116+.232*sombre)*mine,.0,.972);
		terre=mix(terre,scories,boue);
		terre*=1.-.221*val-.177*sombre*val-.293*orniere;
		sol=transition(sol,base,boue);
	}
	terre*=.96+.091*fissure;
	vec3 relief=vec3(sol.pente.x,0.,sol.pente.y)*.724;
	ALBEDO=terre;
	NORMAL=normalize(mat3(VIEW_MATRIX)*(face+relief-face*dot(face,relief)));
	ROUGHNESS=clamp(sol.rugosite+.061-.14*chemin-.155*drain*ville,.312,.958);
	AO=clamp(.21+.79*sol.cavite-.334*rang.y*ruine-.13*filet*chemin,.18,1.);
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
}
