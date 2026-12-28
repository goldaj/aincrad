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
		vec2 joint=rue/(centre?vec2(1.48):vec2(.81,.543));
		joint.x+=floor(joint.y)*.5;
		vec2 b=.5-abs(fract(joint)-.5);
		float l=min(b.x,b.y);
		float marge=max(fwidth(l),.001);
		float filet=smoothstep(.011-marge,.025+marge,l);
		teinte=mix(vec3(.71,.456,.258),vec3(.864,.757,.53),.36*ep+.39*float(centre));
		teinte*=.35+2.36*dot(m.albedo,vec3(.24,.56,.2));
		teinte*=mix(.67,1.,filet);
		// Usure du grès sous les pieds et caniveaux qui suivent les axes.
		float route=min(abs(rue.x),abs(rue.y));
		float caniveau=abs(route-3.74);
		float bordure=1.-smoothstep(.082,.156+fwidth(route),caniveau);
		float scorie=smoothstep(.57,.848,ep*.66+grain*.51)*smoothstep(4.,8.,route);
		float dehors=smoothstep(29.,34.,rayon);
		teinte*=1.-dehors*(.326*bordure+.318*scorie);
		teinte=mix(teinte,vec3(.341,.196,.081),.153*dehors*ep);
		if(centre) {
			float s=abs(rayon-8.);
			float angle=atan(rue.y,rue.x);
			float frise=abs(rayon-12.-.56*cos(angle*12.));
			float bande=smoothstep(.019,.076,min(s,frise));
			teinte=mix(vec3(.142,.286,.237),teinte,bande);
		} else {
			float herbe=smoothstep(.613,.81,.39*ep+.38*lande+.33*grain)*smoothstep(4.,9.,min(abs(rue.x),abs(rue.y)));
			teinte=mix(teinte,vec3(.201,.285,.081),herbe*.76);
		}
	} else {
		Surface gazon=scan(12.,xz*.264,pente*.264,pente_y*.264);
		Surface terre=scan(11.,xz*.298,pente*.298,pente_y*.298);
		float piste=abs(UV.x)+.651*(ep-.5)+.252*(grain-.5);
		float chemin=(1.-smoothstep(1.86,2.9,piste))*(1.-smoothstep(5.,9.,UV.y));
		chemin=max(chemin,1.-smoothstep(3.,5.,length((rue-vec2(917.,-375.))*vec2(1.,.34))));
		m=transition(gazon,terre,chemin);
		vec3 prairie=mix(vec3(.109,.225,.043),vec3(.407,.557,.124),smoothstep(.122,.843,.48*lande+.34*ep+.18*grain));
		prairie*=clamp(.24+3.16*dot(gazon.albedo,vec3(.25,.5,.25)),.3,1.53);
		vec3 poudre=vec3(.642,.435,.229)*(.31+2.21*dot(terre.albedo,vec3(.25,.5,.25)));
		poudre*=.84+.19*smoothstep(.08,.38,abs(piste-1.11))+.086*grain;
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
