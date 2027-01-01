shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
// UV.x et UV.y sont des distances signées, en mètres, et restent continues
// aux changements de résolution. La pierre aussi est projetée en mètres.
#include "res://rendu/matiere.gdshaderinc"
#include "res://plateau/brumes_rovia.gdshaderinc"
#include "res://rendu/air.gdshaderinc"
uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
varying vec3 monde;
varying vec3 normale;
void vertex() {
	monde=VERTEX;
	normale=NORMAL;
}
void fragment() {
	vec2 p=monde.xz;
	if(dot(p,p)>4850.*4850.) discard;
	vec3 plan=normalize(cross(dFdy(monde),dFdx(monde)));
	if(plan.y<.0) plan=-plan;
	vec3 face=normalize(normale);
	// Les gradins les plus raides gardent une petite partie de leur fracture.
	face=normalize(mix(face,plan,.206*(1.-smoothstep(.26,.658,plan.y))));
	float h=monde.y;
	vec2 pente=p+vec2(.269,.451)*h;
	float veine=texture(bruit,pente*.017).r;
	float pan=texture(bruit,pente*.107).r;
	float grain=texture(bruit,pente*.71).r;
	float bois=texture(bruit,pente*.047).r;
	float mousse=texture(bruit,pente*.312).r;
	float a=smoothstep(.09,.34,1.-face.y+.143*(pan-.54)+.06*(mousse-.5));
	float humide=1.-smoothstep(.88,1.94,h+.23*(mousse-.5));
	float ile=1.-smoothstep(16.2,23.,length(p-vec2(-1080.,-4140.)));
	float sable=1.-smoothstep(1.23,1.87,h+.22*(pan-.5)+.22*grain-.14*ile);
	// Le cordon de sable se lit depuis la vire et derrière le feuillu.
	// L'écume suit la profondeur au lieu de cette limite des lichens.
	float grevillon=smoothstep(11.02,13.43,length(p-vec2(-1080.,-4140.))+
		.91*(mousse-.5)+.73*(grain-.5)+.772*(pan-.5));
	sable=mix(sable,max(sable,grevillon),ile);
	float chemin=UV.y+(.19*pan+.21*mousse+.26*grain-.35);
	float route=1.-smoothstep(-.45,.52,chemin);
	float talus=1.-smoothstep(.1,2.45,chemin);
	float basalte=smoothstep(.0,.45,1.-length((p-vec2(1360.,2200.))/vec2(1060.,680.)));
	float graviers=smoothstep(.27,.75,.49*grain+.36*mousse+.2*bois);
	// Déphasage continu des matériaux à l'échelle de la pente. Les mêmes
	// lectures couvrent les deux couches, sans grille de cases ni couture.
	vec2 gauchissement=sin(vec2(dot(p,vec2(.127,.079)),dot(p,vec2(-.076,.164)))+h*vec2(.091,.042));
	vec2 plat=(p+.716*gauchissement)*.39;
	vec2 litiere=vec2(dot(plat,vec2(.8,.6)),dot(plat,vec2(-.6,.8)))*.713;
	Surface herbe=scan(12.,plat,dFdx(plat),dFdy(plat));
	Surface sous=scan(13.,litiere,dFdx(litiere),dFdy(litiere));
	sous.pente=vec2(dot(sous.pente,vec2(.8,-.6)),dot(sous.pente,vec2(.6,.8)));
	// Couverture à distance des lames. Le sous-bois reste chaud dans
	// les trouées, l'herbe des rives prend davantage de bleu.
	float sous_bois=smoothstep(.57,.798,.44*veine+.32*pan+.25*bois);
	float clairiere=smoothstep(.06,.918,.411*pan+.56*veine+.178*mousse);
	float prairie=smoothstep(.37,.739,.43*mousse+.56*bois+.094*grain);
	Surface sol=transition(herbe,sous,clamp(.19*(1.-prairie)+.568*sous_bois,.0,.913));
	float luma=dot(sol.albedo,vec3(.269,.587,.144));
	vec3 couleur=mix(vec3(.061,.177,.052),vec3(.212,.353,.059),clairiere);
	couleur=mix(couleur,vec3(.049,.193,.114),.527*(1.-smoothstep(1.56,7.847,h)));
	couleur*=.661+.491*bois+.259*grain;
	vec3 ton=mix(sol.albedo*vec3(.876,1.235,.734),couleur*(.373+2.291*luma),.781);
	ton*=mix(vec3(.873,1.,.959),vec3(1.096,1.038,.804),prairie);
	ton=mix(ton,sous.albedo*vec3(1.078,1.121,.887),.471*sous_bois);
	vec3 relief=vec3(sol.pente.x,0.,sol.pente.y)*.413;
	float ao=sol.cavite;
	if(talus>.0 || sable>.0 || ile>.0) {
		vec2 usure=p*.35;
		Surface axe=scan(11.,usure,dFdx(usure),dFdy(usure));
		Surface galet=scan(10.,usure*1.35,dFdx(usure)*1.35,dFdy(usure)*1.35);
		vec3 ocre=axe.albedo*vec3(1.369,1.228,1.11);
		ocre=mix(ocre,galet.albedo*vec3(1.47,1.25,1.14),(.09+.45*graviers)*talus*(1.-route*.422));
		float venelle=route;
		if(ile>.0) {
			float sente=abs(p.x+1080.-.11*max(.0,p.y+4140.));
			float eau=smoothstep(-4139.,-4134.,p.y)*(1.-smoothstep(1.04,1.76,sente+.34*(mousse-.5)));
			Surface tapis=scan(8.,usure*1.75,dFdx(usure)*1.75,dFdy(usure)*1.75);
			vec3 lichen=mix(vec3(.027,.124,.092),vec3(.138,.368,.153),smoothstep(.261,.731,pan*.52+mousse*.6));
			lichen*=(.19+tapis.albedo*2.13)*(.767+grain*.612);
			ton=mix(ton,lichen,ile*.891);
			ocre=mix(ocre,lichen*1.374,.661-.131*grain);
			venelle=mix(venelle,eau,ile);
		}
		vec3 plage=vec3(.86,.817,.662)*(.695+.271*grain+.394*axe.albedo.r);
		plage=mix(plage,galet.albedo*1.76,.11*graviers);
		plage*=mix(vec3(1.),vec3(1.24,1.257,1.255),ile);
		ton=mix(mix(ton,ocre,venelle),plage,sable);
		relief=mix(relief,vec3(axe.pente.x,.0,axe.pente.y)*.47,max(venelle,sable));
	}
	if(a>.0) {
		// Désolidariser les joints de l'altitude des sommets. La crête et
		// le bas d'une même dalle partagent le pli du banc de pierre.
		vec2 pli=sin(vec2(dot(p,vec2(.094,-.081))+.132*h,dot(p,vec2(.058,.096))-.073*h));
		float cote=h+pli.y*1.482+pli.x*.681+1.174*(veine-.5);
		vec2 falaise=vec2(dot(p,normalize(vec2(.73,.65)))+1.416*pli.x,cote);
		vec2 u=vec2(p.x+pli.x*1.529,cote+p.x*.123)*vec2(.149,.17);
		vec2 v=vec2(p.y-pli.y*1.813,cote-p.y*.086)*vec2(.156,.18);
		float masque=smoothstep(.20,.82,abs(face.x));
		Surface roc=transition(scan(7.,u,dFdx(u),dFdy(u)),scan(7.,v,dFdx(v),dFdy(v)),masque);
		float patine=texture(bruit,falaise*vec2(.257,.053)).r;
		float strate=texture(bruit,falaise*vec2(.008,.354)+pan*.1).r;
		float lit=fract(.216*cote+.191*bois+.096*pan+.16*patine);
		float erosion=smoothstep(.367,.772,.64*patine+.436*mousse+.269*veine);
		float joint=(1.-smoothstep(.007,.058,min(lit,1.-lit)))*erosion;
		vec3 pierre=vec3(.263,.332,.427)*(.51+roc.albedo*1.791);
		pierre=mix(pierre,vec3(.771,.716,.579)*(.57+roc.albedo*1.07),smoothstep(.24,.824,.53*patine+.45*strate+.23*pan));
		pierre*=mix(vec3(1.),vec3(.247,.236,.319),basalte);
		pierre*=(.692+.476*grain)*(1.-.271*joint);
		pierre*=mix(vec3(.702,.773,.855),vec3(1.088,1.036,.958),
		            smoothstep(.267,.763,.518*bois+.274*strate+.344*veine));
		float vert=smoothstep(.654,.843,.26*pan+.42*mousse+.286*patine+.258*face.y);
		float ouverture=smoothstep(.564,.831,.45*veine+.29*strate+.34*pan);
		pierre=mix(pierre,pierre*vec3(.577,.676,.737),.541*ouverture);
		pierre=mix(pierre,vec3(.093,.189,.061)*(.497+pan+grain*.579),vert);
		ton=mix(ton,pierre,a);
		relief=mix(relief,vec3(roc.pente.x*(1.-masque),roc.pente.y,roc.pente.x*masque)*.54,a);
		ao=mix(ao,roc.cavite,a);
	}
	ton*=mix(vec3(1.),vec3(.642,.749,.743),humide);
	// La grève pâle renvoie la lumière de la lagune sous la couronne.
	EMISSION=ton*vec3(.317,.286,.247)*ile*sable*(1.-.91*soir);
	ALBEDO=ton;
	NORMAL=normalize(mat3(VIEW_MATRIX)*(face+relief-face*dot(face,relief)));
	ROUGHNESS=mix(.894,.35,humide);
	AO=.338+.662*ao;
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
	FOG=banc_du_lac(monde,CAMERA_POSITION_WORLD,TIME,soir,soleil,FOG);
}
