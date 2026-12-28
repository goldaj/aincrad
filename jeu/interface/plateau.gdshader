shader_type canvas_item;
render_mode unshaded;
#include "res://plateau/parvis.gdshaderinc"
uniform sampler2D regions : repeat_disable, filter_linear_mipmap;
uniform sampler2D altitudes : repeat_disable, filter_linear;
uniform vec2 cadre;
uniform vec2 centre;
uniform float pas;
float h(vec2 uv) { return texture(altitudes,uv).r; }

void fragment() {
	vec2 xz=centre+(UV-.5)*cadre*pas;
	vec2 p=xz-vec2(2834.,-218.);
	vec2 uv=(xz+vec2(2240.,5280.))/10240.;
	vec4 plan=texture(regions,uv);
	float d=length(p);
	// Agréger les pentes au niveau du zoom. Le microrelief de la prairie
	// ne doit pas masquer routes et reliefs de l’atlas à l’échelle de la Cité.
	vec2 dx=vec2(min(.0051,.00052+pas*.000331),0.);
	vec2 dy=dx.yx;
	vec2 puv=uv*(4096./4097.)+.5/4097.;
	float cote=h(puv);
	float e=(h(puv+dx)-h(puv-dx));
	float s=(h(puv+dy)-h(puv-dy));
	float diagonale=h(puv+dx+dy)-h(puv-dx-dy);
	float pente=length(vec2(e,s))/(dx.x*20480.);
	float ombre=clamp((.55*(e+s)+.45*diagonale)/(dx.x*4870.),-.49,.46);
	float n=sin(p.x*.0046+sin(p.y*.018))*sin(p.y*.009+sin(p.x*.012));
	float grain=fract(52.982*fract(dot(FRAGCOORD.xy,vec2(.06711056,.00583715))))-.5;
	float equidistance=abs(fract(cote*.125+.5)-.5);
	float trait=(1.-smoothstep(.0,.053,equidistance))*smoothstep(.012,.065,pente);
	vec3 champ=mix(vec3(.678,.774,.484),vec3(.864,.789,.545),smoothstep(3.,25.,cote+n));
	vec3 feuillage=mix(vec3(.205,.467,.356),vec3(.092,.293,.277),plan.b);
	vec3 couleur=mix(champ,feuillage,smoothstep(.021,.696,plan.b));
	couleur=mix(couleur,vec3(.665,.559,.434),smoothstep(.064,.387,pente));
	couleur=mix(couleur,vec3(.895,.853,.67),smoothstep(25.,41.,cote));
	// Lire la même enceinte et les parcs que dans l'implantation V2.
	float ville=max(length(p-vec2(0.,4200.))-2852.05096,d-5000.);
	float quartier=1.-smoothstep(0.,max(2.,pas),ville);
	vec3 terre_cuite=mix(vec3(.806,.561,.359),vec3(.797,.652,.48),plan.g);
	couleur=mix(couleur,terre_cuite,quartier*(1.-smoothstep(.16,.59,plan.b))*.87);
	couleur*=1.+ombre*.615-trait*.184+.008*n;
	couleur=mix(couleur,vec3(.985,.896,.705),clamp(max(plan.r,plan.g)*1.25,0.,1.));
	float empreinte=texture(parvis,adresse_parvis(xz)).r;
	float parcelle=1.-smoothstep(8.,22.,pas);
	couleur=mix(couleur,vec3(.92,.805,.616),smoothstep(.16,.42,empreinte)*parcelle);
	couleur=mix(couleur,vec3(.594,.292,.195),smoothstep(.53,.87,empreinte)*parcelle);
	couleur=mix(couleur,vec3(.498,.315,.211),1.-smoothstep(.0,pas*1.35,abs(ville)));
	vec3 eau=mix(vec3(.376,.778,.729),vec3(.114,.529,.589),smoothstep(.5,.996,plan.a));
	couleur=mix(couleur,eau,smoothstep(.36,.63,plan.a));
	vec3 fond=vec3(.045,.157,.181)+vec3(.028,.074,.073)*(1.-smoothstep(5000.,9031.,d));
	vec2 ligne=abs(fract(p/1000.+.5)-.5)*1000.;
	fond+=.038*(1.-smoothstep(0.,.9*pas,min(ligne.x,ligne.y)));
	float disque=1.-smoothstep(4999.,5000.+pas,d);
	couleur=mix(fond,couleur,disque);
	couleur+=grain*mix(.019,.047,disque);
	couleur*=1.-.196*pow(length(UV-.5),2.);
	COLOR=vec4(couleur,1.);
}
