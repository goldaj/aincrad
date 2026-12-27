shader_type spatial;
render_mode cull_disabled, unshaded, blend_mix, depth_draw_never;

uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform vec3 soleil=vec3(-.72,.62,.32);
uniform int qualite=2;
uniform float soir=0.;
uniform bool chute=false;
varying vec3 p;
varying vec3 axe;
varying float devers;
varying float impact;

vec2 germe(vec2 v) {
	vec3 z=fract(v.xyx*vec3(.1031,.103,.0973));
	z+=dot(z,z.yzx+33.33);
	return fract((z.xx+z.yz)*z.zy);
}

float caustiques(vec2 pos,float t) {
	vec2 debut=floor(pos);
	vec2 ici=fract(pos);
	float d=2., e=2.;
	for(int i=-1;i<=1;i++) {
		for(int j=-1;j<=1;j++) {
			vec2 indice=vec2(float(i),float(j));
			vec2 phase=germe(indice+debut);
			vec2 v=indice+.5+.424*sin(t+6.283*phase)-ici;
			float a=dot(v,v);
			e=min(max(d,a),e);
			d=min(d,a);
		}
	}
	float fil=1.-smoothstep(.0,.105+fwidth(e),e-d);
	return fil*fil;
}

vec3 reflet(vec3 direction) {
	float h=clamp(direction.y,0.,1.);
	float c=texture(bruit,direction.xz*.475+.23).r;
	vec3 ciel=mix(vec3(.498,.836,.933),vec3(.079,.419,.889),smoothstep(.0,.814,h));
	ciel=mix(ciel,vec3(1.,.992,.951),smoothstep(.52,.632,c)*.75);
	vec3 sommet=mix(vec3(.067,.162,.126),vec3(.439,.165,.072),smoothstep(.41,.713,sin(direction.x*48.)*.14+c));
	vec3 ton=mix(sommet,ciel,smoothstep(.22,.31,h-.111*c));
	float spec=max(0.,dot(direction,soleil));
	return ton+vec3(1.,.887,.653)*(.319*pow(spec,14.)+2.931*pow(spec,161.));
}

void vertex(){
	p=VERTEX;
	axe=NORMAL;
	float a=atan(p.z,p.x+.00001);
	float q=round(a*4./PI)*PI*.25;
	vec2 origine=vec2(cos(q),sin(q))*1.673;
	impact=length(p.xz-origine);
	devers=UV.y;
	if(chute) {
		float courant=UV.y*29.-TIME*14.19+a*5.2;
		float facteur=.00165+.0048*UV.y;
		VERTEX+=NORMAL*facteur*(sin(courant)+.61*sin(1.448*courant-2.8));
		VERTEX.xz+=UV.y*UV.y*.011*vec2(sin(courant*.61),cos(courant*.941));
	} else {
		float pli=sin(impact*43.-TIME*5.32);
		VERTEX.y+=.003*sin(4.5*p.x+TIME*2.7)+.003*cos(8.7*p.z-TIME*3.1)
			+.013*pli*(1.-smoothstep(.047,.734,impact));
	}
}

void fragment() {
	vec3 vers=mat3(INV_VIEW_MATRIX)*VIEW;
	vec3 teinte;
	float couverture;
	if(chute) {
		float vitesse=TIME*.721;
		vec2 motif=vec2(UV.x*1.72,UV.y*.937-vitesse);
		float fil=texture(bruit,motif).r;
		float mousse=texture(bruit,motif*1.83+vec2(.31,vitesse*.578)).r;
		vec3 n=normalize(axe+vec3(fil-.5,mousse-.5,fil*mousse-.25)*.37);
		float bord=pow(1.-clamp(abs(dot(n,vers)),.0,1.),2.06);
		float eclat=pow(smoothstep(.56,.802,fil+.187*(mousse-.5)),2.);
		float bulles=smoothstep(.636,.84,mousse)*smoothstep(.19,.875,devers);
		float givre=smoothstep(.817,.966,UV.y)*smoothstep(.376,.643,mousse+fil*.254);
		teinte=mix(vec3(.046,.386,.522),vec3(.356,.79,.875),mousse+.163);
		teinte=mix(teinte,reflet(reflect(-vers,n)),.265+.56*bord);
		teinte+=vec3(.617,.779,.871)*(.314*fil+.757*eclat+.481*bulles+.556*givre);
		couverture=clamp(.19+.293*fil+.411*bord+.428*eclat+.275*givre,.09,.94);
	} else {
		float rayon=length(p.xz);
		float a=atan(p.z,p.x+.00001);
		float q=round(a*4./PI)*PI*.25;
		vec2 radial=p.xz-vec2(cos(q),sin(q))*1.673;
		float r=length(radial);
		vec2 uv=p.xz*.52;
		float f=texture(bruit,uv+TIME*vec2(-.063,.043)).r;
		float g=texture(bruit,uv.yx*1.378+TIME*vec2(.07,-.04)).r;
		float force=1.-smoothstep(.021,.719,r);
		float front=sin(r*42.-TIME*5.31+f*2.1);
		vec2 pente=(vec2(f,g)-.5)*.417+normalize(radial+.0001)*front*force*.231;
		vec3 n=normalize(vec3(pente.x,1.,pente.y));
		vec3 reflet_ciel=reflet(reflect(-vers,n));
		float incidence=clamp(abs(dot(n,vers)),0.,1.);
		float bord=pow(1.-incidence,2.88);
		float d=p.y>1.5?.999:2.471;
		float rive=smoothstep(d-.232,d-.021,rayon+.09*g);
		float eau_noire=smoothstep(.355,1.083,rayon);
		vec3 clair=mix(vec3(.023,.362,.377),vec3(.082,.674,.588),smoothstep(.388,.962,f+.447*g));
		teinte=clair*(.623+.417*eau_noire)*(.981-.236*rive);
		float caustique=qualite>=2 ? caustiques(p.xz*4.723+pente*.493,TIME*.821) : smoothstep(.616,.692,f)*.524;
		float ombre=clamp(.43-.16*cos(a*8.)+.16*sin(a*21.+rayon*2.)+.15*rive,.0,1.);
		teinte+=vec3(.451,.735,.601)*caustique*(1.-ombre)*incidence;
		teinte=mix(teinte,reflet_ciel,clamp(.031+bord*.836+.208*rive,.0,.921));
		float onde=smoothstep(.743,.979,front)*force*mix(.233,.851,f);
		float ecume=max(1.-smoothstep(.047,.209,r+.083*f-.046*g),.627*rive*smoothstep(.621,.742,f));
		float poudre=smoothstep(.673,.753,f+.217*(g-.41))*smoothstep(.19,.73,incidence);
		teinte=mix(teinte,vec3(.861,1.132,1.174),clamp(ecume+onde,.0,.963));
		teinte+=poudre*vec3(.33,.378,.251);
		couverture=clamp(.569+.251*bord+.171*rive+.34*ecume+.629*onde,.0,.981);
	}
	ALBEDO=teinte*mix(vec3(1.),vec3(.858,.606,.641),soir);
	ALPHA=couverture;
}
