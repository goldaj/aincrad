shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;

// Coordonnées locales conservées dans le GLB. Les fils s'accordent sur
// les joints du disque même à 3 500 m de l'origine du plateau.
varying vec3 pierre;
varying vec3 axe;
const float salle=76.44;

void vertex() {
	pierre=VERTEX;
	axe=NORMAL;
}

float rainure(float d,float largeur) {
	float e=max(fwidth(d)*.619,.001);
	return 1.0-smoothstep(largeur-e,largeur+e,abs(d));
}

float trait(float x,float pas) {
	return (fract(x/pas+.5)-.5)*pas;
}

float granit(vec2 p) {
	vec3 u=fract(vec3(p.x,p.y,p.x)*vec3(.1031,.1029,.0973));
	u+=dot(u,u.yzx+33.33);
	return fract((u.x+u.y)*u.z);
}

float nuage(vec2 p) {
	vec2 u=fract(p);
	u=u*u*(3.0-2.0*u);
	vec2 i=floor(p);
	return mix(mix(granit(i),granit(i+vec2(1.,0.)),u.x),
			mix(granit(i+vec2(0.,1.)),granit(i+vec2(1.)),u.x),u.y);
}

// Projection de la couronne de pierre sur ses deux faces polies. La
// direction vient de l'œil courant, sans échantillonnage de l'écran.
vec3 eclat(vec3 p,vec3 r) {
	float b=dot(p.xz,r.xz);
	float a=max(.0001,dot(r.xz,r.xz));
	float t=(-b+sqrt(max(.0,b*b+a*(225.-dot(p.xz,p.xz)))))/a;
	vec3 q=p+t*r;
	float u=atan(q.z,q.x)*7.639437268;
	float h=q.y-salle;
	float j=trait(u+.5,1.0);
	float filet=exp(-19.*abs(j));
	float accroche=exp(-22.*abs(h-4.77))+exp(-21.*abs(h-11.62));
	float champ=smoothstep(-.21,.04,h)*(1.-smoothstep(14.86,15.2,h));
	vec3 couleur=mix(vec3(.12,.48,.84),vec3(.9,.15,.44),1.-smoothstep(.0,.68,abs(trait(u+.5,6.))));
	return champ*couleur*(.023+.216*filet+.11*accroche+.44*filet*exp(-abs(h-6.78)*1.61));
}

void fragment() {
	vec3 p=pierre;
	float rayon=length(p.xz);
	float azimut=atan(p.z,p.x+.00001);
	float h=p.y-salle;
	vec3 n=normalize(axe);
	bool sol=abs(n.y)>.75;
	vec2 uv=sol?p.xz:vec2(azimut*14.92,h);
	float v=nuage(uv*1.07);
	float j=nuage(uv*7.47);
	float fil=abs(sin(dot(uv,vec2(2.1,1.59))+v*6.86+j*.481));
	float veine=(1.0-smoothstep(.0,.059+fwidth(fil)*.41,fil))*(.19+.57*v);
	float pore=(nuage(uv*52.)-.5)*(1.0-smoothstep(.002,.024,length(fwidth(uv))));
	vec3 fond=mix(vec3(.011,.016,.041),vec3(.052,.073,.118),v*.64+j*.36);
	fond+=vec3(.095,.12,.143)*(veine*.51+pore*.29);
	vec3 feu=vec3(0.);
	vec3 glace=vec3(.13,.693,.94);
	float relief=0.;
	if (h>-.09 && sol) {
		float faisceau=trait(azimut*7.639437268,1.)*rayon*.130899694;
		float rouleau=trait(azimut*3.819718634,1.)*rayon*.261799388;
		float entrelacs=trait(rayon+.343*abs(rouleau),1.732);
		float lignes=rainure(rouleau,.017)*smoothstep(1.1,4.,rayon);
		lignes=max(lignes,rainure(entrelacs,.013)*.523);
		float steles=rainure(faisceau,.026)*smoothstep(9.68,10.,rayon);
		float bord=max(rainure(rayon-9.948,.046),rainure(rayon-10.426,.023));
		bord=max(bord,rainure(rayon-13.84,.041));
		bord=max(bord,rainure(rayon-3.98,.034));
		float points=rainure(length(vec2(rouleau,rayon-10.19))-.129,.032);
		float etoile=rainure(rayon-6.32-.843*cos(azimut*8.),.016);
		float bloc=max(rainure(trait(rayon,1.74),.017),rainure(faisceau,.014));
		float onde=.5+.5*cos(rayon*1.27-TIME*.85-h*.02);
		relief=max(max(bord,points),max(steles,etoile));
		feu=glace*((.24*lignes+.32*etoile)*(.36+.84*onde)+.71*relief);
		feu+=vec3(.26,.346,.442)*(bord+points);
		feu+=vec3(.3,.034,.186)*steles*onde;
		fond*=1.0-.65*bloc;
		vec3 vue=normalize((INV_VIEW_MATRIX*vec4(-VIEW,0.)).xyz);
		feu+=eclat(p,reflect(vue,n))*(.44+pow(max(.0,1.-abs(vue.y)),3.49));
	} else if (h>-.09) {
		float u=azimut*7.639437268;
		float filon=rainure(trait(u+.5,1.)*1.949,.024);
		float clou=rainure(trait(h,2.5),.016);
		feu=glace*(.671*filon+.061*clou);
		fond*=1.-.49*clou;
	} else {
		float couture=rainure(trait(uv.y,1.371),.014);
		fond*=1.-.669*couture;
		feu=glace*vec3(.16,.29,.43)*veine*.066;
	}
	ALBEDO=fond;
	METALLIC=.492;
	ROUGHNESS=.144+.117*v+.037*j+.262*relief;
	SPECULAR=.882;
	EMISSION=feu+fond*.168;
}
