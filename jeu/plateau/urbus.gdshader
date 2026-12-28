shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
varying vec3 monde;

void vertex() {
	monde = (MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}

void fragment() {
	vec2 xz=monde.xz;
	vec2 rue=xz+vec2(1000.,3950.);
	float rayon=length(rue);
	vec2 pente=dFdx(xz);
	vec2 pente_y=dFdy(xz);
	float ep=texture(bruit,xz*.066).r;
	float grain=texture(bruit,xz*.833).r;
	float lande=texture(bruit,xz*.011).r;
	Surface m;
	vec3 teinte;
	if (rayon<148.3) {
		bool centre=rayon<26.;
		vec2 uv=xz*.237;
		m=scan(9.,uv,pente*.237,pente_y*.237);
		// Joints en assises concentriques à l'aplomb des sept passerelles.
		// Compenser l'étirement tangentiel pour une largeur de joint constante.
		float angle=atan(rue.y,rue.x+.00001);
		float rang=floor(rayon/.784);
		float compte=max(7.,7.*floor(.69+rang*.69));
		vec2 taille=centre?vec2(6.283185*(rang+.5)*.784/compte,.784):vec2(.81,.543);
		vec2 joint=centre?vec2(angle*compte/6.283185+.5*mod(rang,2.),rayon/.784):rue/taille;
		if(!centre) joint.x+=floor(joint.y)*.5;
		vec2 b=(.5-abs(fract(joint)-.5))*taille;
		float l=min(b.x,b.y);
		float largeur=max(length(pente),length(pente_y));
		float marge=min(.078,largeur*.644);
		float filet=smoothstep(.005-marge,.019+marge,l);
		float net=1.-smoothstep(.05,.242,largeur);
		vec2 cle=floor(joint);
		float bloc=fract(sin(dot(cle,vec2(19.126,6.803)))*261.791);
		teinte=mix(vec3(.563,.361,.196),vec3(.864,.757,.53),.53*ep+.38*float(centre));
		teinte*=.35+2.36*dot(m.albedo,vec3(.24,.56,.2));
		teinte*=mix(.96,(.84+.241*bloc)*mix(.426,1.,filet),net);
		vec2 sens=b.x<b.y?vec2(1.,0.):vec2(0.,1.);
		sens*=sign(fract(joint)-.5);
		if(centre) sens=mat2(vec2(-sin(angle),cos(angle)),vec2(cos(angle),sin(angle)))*sens;
		m.pente+=sens*(1.-smoothstep(.006,.034,l))*.47*net;
		// Usure du grès sous les pieds et caniveaux qui suivent les axes.
		float route=min(abs(rue.x),abs(rue.y));
		float caniveau=abs(route-3.74);
		float bordure=1.-smoothstep(.082,.156+fwidth(route),caniveau);
		float scorie=smoothstep(.57,.848,ep*.66+grain*.51)*smoothstep(4.,8.,route);
		float dehors=smoothstep(29.,34.,rayon);
		teinte*=1.-dehors*(.326*bordure+.318*scorie);
		teinte=mix(teinte,vec3(.341,.196,.081),.153*dehors*ep);
		if(centre) {
			// Pétales en pierre verte, âme en terre cuite et deux fils de cuivre.
			float az=cos(7.*angle+1.570796);
			float ruban=abs(rayon-12.-1.24*az);
			float croix=abs(rayon-12.+1.24*az);
			float trait=min(min(ruban,croix),min(abs(rayon-9.83),abs(rayon-14.17)));
			float cuivre=1.-smoothstep(.022-marge,.047+marge,abs(trait-.173));
			float vert=1.-smoothstep(.064-marge,.114+marge,trait);
			float fuseau=1.-smoothstep(.86-marge,1.+marge,abs(rayon-12.)+1.02*(1.-abs(az)));
			float disque=1.-smoothstep(.094-marge,.184+marge,min(abs(rayon-5.64),abs(rayon-7.45)));
			vec3 pierre=teinte*vec3(.315,.693,.833);
			teinte=mix(teinte,teinte*vec3(.872,.396,.251),fuseau*.957);
			teinte=mix(teinte,pierre,max(vert,disque));
			teinte=mix(teinte,vec3(.672,.326,.079)*(.514+.636*grain),cuivre*.904*net);
		} else {
			float herbe=smoothstep(.613,.81,.39*ep+.38*lande+.33*grain)*smoothstep(4.,9.,min(abs(rue.x),abs(rue.y)));
			teinte=mix(teinte,vec3(.201,.285,.081),herbe*.76);
		}
	} else {
		Surface gazon=scan(12.,xz*.264,pente*.264,pente_y*.264);
		Surface terre=scan(11.,xz*.298,pente*.298,pente_y*.298);
		float piste=abs(UV.x)+.791*(ep-.5)+.452*(grain-.5);
		float trace=abs(abs(UV.x)-.983+.239*(ep-.5));
		float chemin=(1.-smoothstep(1.86,2.9,piste))*(1.-smoothstep(5.,9.,UV.y));
		chemin=max(chemin,1.-smoothstep(3.,5.,length((rue-vec2(917.,-375.))*vec2(1.,.34))));
		m=transition(gazon,terre,chemin);
		vec3 prairie=mix(vec3(.109,.225,.043),vec3(.407,.557,.124),smoothstep(.122,.843,.48*lande+.34*ep+.18*grain));
		prairie*=clamp(.24+3.16*dot(gazon.albedo,vec3(.25,.5,.25)),.3,1.53);
		vec3 poudre=vec3(.642,.435,.229)*(.31+2.21*dot(terre.albedo,vec3(.25,.5,.25)));
		float sillon=(1.-smoothstep(.061,.218,trace))*(.44+.56*ep);
		poudre*=.918+.164*grain-.244*sillon;
		poudre=mix(poudre,prairie,.324*smoothstep(.52,.795,grain)*smoothstep(1.48,2.52,piste));
		float motte=(1.-smoothstep(.09,.684,abs(UV.x)))*smoothstep(.44,.8,.44*lande+.644*ep);
		poudre=mix(poudre,prairie,motte*.531);
		float prairie_humide=smoothstep(.4,.8,texture(bruit,xz*.034).r);
		prairie=mix(prairie,prairie*vec3(.68,.91,1.21),prairie_humide*.95);
		float roche=smoothstep(.596,.74,grain*.727+.338*ep);
		poudre*=.813+.19*roche+.214*lande;
		teinte=mix(prairie,poudre,chemin);
		vec3 n=mat3(INV_VIEW_MATRIX)*NORMAL;
		if(abs(n.y)<.8){
			float k=smoothstep(.34,.81,abs(n.y));
			teinte=mix(vec3(.372,.193,.085)*(.44+.79*ep+.26*grain),teinte,k);
		}
	}
	ALBEDO=teinte;
	ROUGHNESS=.57+.35*m.rugosite;
	AO=.42+.58*m.cavite;
	NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*vec3(m.pente.x,0.,m.pente.y)*.55);
}
