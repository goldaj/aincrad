shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform int lieu=0;
uniform float soir=0.;
uniform bool ouverture=false;
varying vec3 monde;
varying flat float couche;

void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	couche=round(UV2.x);
	if (couche==26.) {
		float k=sin(TIME*4.83+monde.x*3.59+monde.z*2.71);
		VERTEX.xz+=vec2(.034*k,.019*sin(TIME*7.61+monde.x))*VERTEX.y;
	}
}

// Parement des murs et joints du sol. Les assises traversent les raccords du maillage.
vec3 joints(vec2 uv, bool appareil) {
	vec2 f=uv;
	if (appareil) f.x+=floor(f.y)*.5;
	vec2 centre=floor(f);
	vec2 bord=abs(fract(f)-.5);
	float d=.5-max(bord.x,bord.y);
	float marge=max(fwidth(d),.003);
	float ame=smoothstep(.002-marge,.012+marge,d);
	float relief=smoothstep(.011-marge,.027+marge,d);
	float rang=texture(bruit,(centre+.5)*.043).r;
	return vec3((.74+.45*rang)*(.34+.68*ame+.23*ame*(1.-relief)),relief,rang);
}

void fragment() {
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	vec3 teinte=COLOR.rgb;
	vec3 emission=vec3(0.);
	float rug=.78;
	float metal=0.;
	float ao=1.;
	float brillant=.35;
	float d=length(VERTEX);
	vec3 an=abs(n);
	bool sol=an.y>max(an.x,an.z);
	vec2 pos=sol? monde.xz : (an.x>an.z?monde.zy:monde.xy);
	vec2 dx=dFdx(pos);
	vec2 dy=dFdy(pos);
	vec3 axe=sol?vec3(1.,0.,0.):(an.x>an.z?vec3(0.,0.,1.):vec3(1.,0.,0.));
	vec3 up=sol?vec3(0.,0.,1.):vec3(0.,1.,0.);
	float variation=texture(bruit,pos*.09).r;
	float marbre=texture(bruit,pos*.556).r;
	float grain=texture(bruit,pos*3.37).r;
	vec2 relief=vec2(0.);
	if (ouverture) {
		// Jour du fond. Rivages montagneux atténués par la brume de la sortie.
		float poudre=texture(bruit,vec2(UV.x*.652,UV.y*.174)).r;
		float ligne=.26+.132*sin(UV.x*6.67+.1)+.153*poudre;
		float brume=smoothstep(ligne-.03,ligne+.16,UV.y);
		vec3 ciel=mix(vec3(.114,.27,.198),vec3(.99,.901,.69),brume);
		ciel=mix(ciel,vec3(.52,.81,.97),smoothstep(.48,1.,UV.y));
		float nuages=smoothstep(.55,.78,poudre*.81+.29*marbre);
		ciel=mix(ciel,vec3(1.,.992,.921),nuages*.55);
		float lointain=smoothstep(.403,.411,UV.y+.16*sin(UV.x*4.52)+.051*poudre);
		ciel=mix(ciel*vec3(.73,.88,.79),ciel,lointain);
		emission=ciel*mix(1.34,.66,soir);
		teinte=vec3(.01);
	} else if (couche==7. || couche==26.) {
		float flamme=couche==26.? (.83+.22*sin(TIME*5.42+monde.z*7.46)+.085*grain):1.;
		emission=teinte*flamme*(couche==26.? 2.64:(lieu==0 ? .98:1.174));
		teinte*=.19;
	} else if (couche==6.) {
		float front=sin(monde.x*12.+TIME*1.3+marbre*2.75)*cos(monde.z*8.15+TIME*1.65);
		teinte*=.61+.56*variation;
		emission=vec3(.012,.068,.083)*(.71+.31*front);
		brillant=.86;
		rug=.154;
		relief=vec2(front,marbre-.5)*.24;
	} else if (couche==9. || couche==23. || couche==42. || couche==25.) {
		metal=couche==25.?.092:.313;
		rug=.26+.157*marbre;
		teinte*=.84+.32*grain;
		brillant=.76;
	} else if (couche==46. || couche==29.) {
		teinte*=.71+.29*marbre+.24*grain;
		rug=.72;
	} else {
		bool graviers=couche==24. && lieu==0;
		bool roc=couche==28. || couche==45. || graviers;
		bool appareil=couche==3.;
		bool dalle=couche==4.;
		float index=graviers ? 10. : 7.;
		float k=graviers ? .537 : (roc?.212:.124);
		Surface roche=scan(index,pos*k,dx*k,dy*k);
		float motif=dot(roche.albedo,vec3(.25,.55,.2));
		float patine=clamp(.554+motif*1.93,.493,1.52);
		teinte*=patine*(.715+.31*variation+.217*marbre+.12*grain);
		relief=roche.pente*(roc ? .73:.55);
		ao=.24+.76*roche.cavite;
		rug=.46+.37*roche.rugosite;
		if (appareil || dalle) {
			vec2 pas=appareil?vec2(1.48,.65):vec2(1.28,1.28);
			vec2 origine=pos/pas;
			if (lieu==1) origine+=.012*(marbre-.5);
			vec3 dessin=joints(origine,appareil);
			teinte*=dessin.x;
			if (lieu==2) {
				teinte*=appareil ? vec3(.794,.733,.77) : vec3(.81,.784,.733);
				if(appareil) {
					float base=1.-smoothstep(.85,1.02,monde.y+.018*marbre);
					teinte=mix(teinte,teinte*vec3(.39,.55,.69),base);
					float liseret=1.-smoothstep(.012,.034,abs(monde.y-1.024));
					teinte=mix(teinte,vec3(.564,.361,.125),liseret);
				}
			} else {
				float moisissure=smoothstep(.592,.78,.62*variation+.38*marbre+.121*grain);
				teinte*=mix(vec3(.918,.953,.884),vec3(.443,.594,.288),moisissure*.85);
			}
			ao*=.51+.49*dessin.y;
			vec2 bord=fract(origine)-.5;
			relief+=step(abs(bord.yx),abs(bord.xy))*sign(bord)*.325*(1.-dessin.y);
			if (lieu==1) {
				float lichen=smoothstep(.568,.827,.57*variation+.44*marbre+.121*grain);
				teinte=mix(teinte,vec3(.156,.237,.067),lichen*.513);
				float cassure=abs(sin(dot(pos,vec2(.813,1.683))+.822*marbre+.22*variation+.13*grain));
				teinte*=1.-.53*(1.-smoothstep(.005,.046+fwidth(cassure),cassure))*smoothstep(.51,.68,dessin.z);
			}
			rug-=.18*float(dalle);
		}
		if (roc) {
			float h=monde.y+.186*monde.x+.213*monde.z;
			float strate=sin(h*8.9+1.93*marbre+.68*grain+2.73*variation);
			float fil=smoothstep(.79,.99,strate)*smoothstep(.36,.78,variation+.23*grain);
			teinte=mix(teinte,vec3(.79,.639,.462),fil*(graviers?.091:.34));
			teinte*=mix(vec3(.74,.749,.821),vec3(1.3,1.17,1.07),marbre);
			float humide=smoothstep(.537,.777,.61*variation+.39*marbre+.117*grain);
			rug=mix(rug,.275,humide*.874+float(couche==45.)*.085);
			brillant=.306+.234*humide;
			if (graviers) {
				float terre=smoothstep(-1393.,-1363.,monde.z);
				teinte=mix(teinte,vec3(.262,.141,.064)*patine,terre*.76);
			}
		}
	}
	vec3 perturbe=axe*relief.x+up*relief.y;
	perturbe-=n*dot(n,perturbe);
	NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*perturbe*(1.-smoothstep(19.,64.,d)));
	ALBEDO=teinte;
	AO=ao;
	AO_LIGHT_AFFECT=.68;
	ROUGHNESS=rug;
	METALLIC=metal;
	SPECULAR=brillant;
	EMISSION=emission;
}
