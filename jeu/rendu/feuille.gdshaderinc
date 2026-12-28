#include "res://rendu/vent.gdshaderinc"
#include "res://rendu/air.gdshaderinc"
uniform float vent=1.;
uniform vec3 rayons=vec3(10.7,18.3398,48.);
uniform float plein_detail=0.;
#ifdef CIME
const bool couronne=true;
const bool pleine_terre=false;
#else
const bool couronne=false;
uniform bool pleine_terre=false;
#endif
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float joint=0.;
uniform bool grimpante=false;
varying flat float surface;
varying float altitude;
varying vec3 monde;
varying vec3 teinte;
varying vec3 haut;

void vertex(){
	surface=round(UV2.x);
	vec3 pied=MODEL_MATRIX[3].xyz;
	vec3 axe=mat3(MODEL_MATRIX)*VERTEX;
	if (pleine_terre) {
		float part=relais_sol(length(CAMERA_POSITION_WORLD-pied),joint);
		VERTEX*=part;
		axe*=part;
	}
	float longueur=length(MODEL_MATRIX[1].xyz);
	float h=length(axe);
	float f=clamp(h/max(.06,longueur),0.,1.24);
	float prise=min(.136,h*.119)*(.16+.84*f);
	altitude=clamp(VERTEX.y,.0,1.3);
	if(couronne){
		// Réduire les repousses derrière la silhouette lointaine sans aucune transparence.
		float portee=pied.y>rayons.z ? rayons.y : rayons.x;
		float r=1.-smoothstep(portee*.842,portee+1.24,max(.0,length(pied-CAMERA_POSITION_WORLD)-plein_detail));
		VERTEX*=r;
		axe*=r;
	}
	vec3 ton=COLOR.rgb;
	monde=pied+axe;
	if(couronne){
		altitude=INSTANCE_CUSTOM.x;
		prise=min(.142,h*.073)*(.316+.684*f);
		ton*=mix(vec3(.64,.753,.814),vec3(1.26,1.06,.827),INSTANCE_CUSTOM.y);
		ton*=.622+.55*altitude;
	} else if (pleine_terre) {
		prise*=.71;
		float modulation=fract(sin(dot(pied.xz,vec2(13.45,8.13)))*631.17);
		if (surface>46.5){
			ton*=modulation<.31?vec3(1.,.112,.054):
				modulation<.534?vec3(.195,.372,1.):vec3(1.,.976,.751);
		}
		ton*=mix(vec3(.762,.923,.81),vec3(1.182,1.012,.695),modulation);
	} else {
		prise*=grimpante?.414:.831;
		if(surface>46.5) ton*=INSTANCE_CUSTOM.rgb;
		ton*=.927+.216*INSTANCE_CUSTOM.w;
	}
	// Le pied est immobile. Convertir le déplacement mondial dans la base de ce rameau.
	#ifdef FIN
	vec2 rafale=oscillation(monde,prise,vent,TIME);
	rafale+=vec2(.17,.61)*sin(TIME*3.082+dot(monde,vec3(2.83,.41,1.159)))*prise*.18*vent;
	#else
	vec2 rafale=vec2(1.,.352)*prise*vent*(.19+.343*sin(TIME*1.72+monde.x*.51+monde.z*.38));
	#endif
	vec3 mouvement=vec3(rafale.x,-.136*abs(rafale.x),rafale.y);
	monde+=mouvement;
	// Pour nos bases orthogonales à échelle non uniforme. Les pousses aux
	// axes obliques conservent le calcul exact en haute définition.
	#ifdef FIN
	VERTEX+=inverse(mat3(MODEL_MATRIX))*mouvement;
	#else
	mat3 repere=mat3(MODEL_MATRIX);
	vec3 carre=vec3(dot(repere[0],repere[0]),dot(repere[1],repere[1]),dot(repere[2],repere[2]));
	VERTEX+=(transpose(repere)*mouvement)/max(carre,vec3(.000001));
	#endif
	teinte=ton;
	haut=normalize(axe+vec3(.0,h*.591+.064,.0));
}

void fragment() {
	vec3 base=teinte;
	if (surface>45.5) {
		float x=abs(2.*UV.x-1.);
		float y=UV.y;
		#ifdef FIN
		float p=y*8.46-x*(.828+.431*y)+.193*x*x;

		float grain=.072*sin(143.*p+17.*sin(y*42.+8.*x))*sin(137.*y-39.*x);
		vec2 motif=vec2(UV.x*.123,y*.227)+vec2(.317,.286*teinte.r);
		vec2 matiere=vec2(texture(bruit,motif).r,texture(bruit,motif*5.564).r);
		p+=.121*(matiere.x-.5)+.095*cos(14.32*y)*x;
		float branche=abs(fract(p)-.5);
		float vergetures=abs(fract(4.5*x+.316*sin(7.*p)+12.*y+matiere.y)-.5);
		float facteur=1.-smoothstep(.071,.737,fwidth(p));
		float veine=(1.-smoothstep(.005,.087,branche))*(1.-x*.637);
		float axe=1.-smoothstep(.008,.065-y*.038,x);
		float tons=.794+.197*y+.124*x;
		tons*=.518+.517*matiere.x+.426*matiere.y;
		if (surface<46.5){
			float secondaire=1.-smoothstep(.016,.099,vergetures);
			float tache=smoothstep(.561,.792,matiere.x+matiere.y*.261);
			vec3 pigment=mix(vec3(.538,.794,.827),vec3(1.122,1.05,.768),tache);
			base*=pigment;
			tons+=facteur*(grain+.337*veine+.524*axe+.106*secondaire);
			float morsure=smoothstep(.786,.899,matiere.y+.143*x);
			base*=mix(vec3(1.),vec3(.931,.582,.531),morsure);
			// Le relief du limbe suit les grandes nervures et les petites poches.
			vec3 relief=normalize(NORMAL + (vec3(.26*veine,.374*axe,.237*matiere.y)-.046)*facteur);
			NORMAL=mix(NORMAL,relief,.558);
			base*=mix(vec3(.918,.973,.876),vec3(1.155,1.,.568),smoothstep(.61,.96,y));
		} else {
			float plis=.073*sin(x*22.+y*.76);
			tons+=.041+facteur*(plis+.17*axe);
			if (grimpante) {
				// Le fond clair et le petit guide jaune sont au creux du pétale.
				float gorge=length(vec2(x*.85,(y-.393)*1.75));
				float aureole=(1.-smoothstep(.246,.552,gorge))*smoothstep(.23,.72,teinte.b);
				float coeur=(1.-smoothstep(.053,.184,gorge))*aureole;
				base*=mix(vec3(.33,.31,.752),vec3(.732,.714,1.083),smoothstep(.033,.836,y));
				base=mix(base,vec3(.98,.791,.99),aureole*.856);
				base=mix(base,vec3(.999,.624,.131),coeur);
				tons*=.806+.375*smoothstep(.03,.862,y)+facteur*.076*sin(x*22.87+y*5.79);
			} else {
				base=mix(base,vec3(1.,.63,.143)*.96,(1.-smoothstep(.076,.384,y))*.872);
			}
		}
		base*=tons;
		#else
		base*=.773+.22*y+.144*x;
		if(surface>46.5){
			if (grimpante) base*=vec3(.681,.627,1.112);
			else base=mix(base,vec3(.984,.621,.177),.726*(1.-smoothstep(.096,.371,y)));
		} else {
			base*=vec3(.936,1.,.746);
		}
		#endif
		// Une normale de volume et une normale de peau, la tranche garde sa courbure.
		vec3 a=mat3(VIEW_MATRIX)*normalize(haut+vec3(.0,.76,.0));
		NORMAL=normalize(NORMAL*.798+a*(surface>46.5?.312:.689));
	}
	#ifdef FIN
	if (couronne && surface<.5) {
		// Stries longitudinales des brindilles et renflements de l'écorce.
		vec2 stries=vec2(UV.x*.210,UV.y*.572)+teinte.rg;
		float matiere=texture(bruit,stries).r;
		float tache=texture(bruit,stries*vec2(2.28,5.97)).r;
		float grain=sin((UV.x+.113*matiere)*50.26548);
		base*=.49+.468*matiere+.461*tache+.097*grain;
		base=mix(base,vec3(.311,.273,.127),smoothstep(.688,.793,tache)*.473);
	}
	#endif
	float ombre=couronne?mix(.687,1.034,clamp(altitude,0.,1.)):mix(.574,1.086,smoothstep(.011,.83,altitude));
	base*=ombre*mix(vec3(1.),vec3(1.12,.983,.91),soir);
	ALBEDO=base;
	EMISSION=base*(surface>46.5?.163:.037)*(1.-.56*soir);
	FOG=air_au_sol(monde-CAMERA_POSITION_WORLD);
	ROUGHNESS=.843;
}

void light() {
	float angle=dot(NORMAL,LIGHT);
	float translucide=max(0.,dot(-LIGHT,VIEW));
	translucide*=translucide;
	translucide*=translucide;
	float diffus=.236+.786*max(.0,angle);
	if(surface>45.5) diffus+=.469*max(.0,-angle)+.544*translucide;
	DIFFUSE_LIGHT+=ATTENUATION*LIGHT_COLOR*(diffus/PI);
}
