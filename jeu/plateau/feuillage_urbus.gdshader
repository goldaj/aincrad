shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float soir=0.;
uniform float vent=1.;
varying vec3 monde;
varying vec3 pousse;
varying flat float couche;
varying flat float semence;

void vertex() {
	// Le pied d'une touffe reste solidaire de sa propre parcelle.
	semence=fract(sin(dot(MODEL_MATRIX[3].xz,vec2(16.432,39.184)))*486.17);
	// La souche et la cime partagent cette déformation aux deux distances.
	// L'inclinaison commence au-dessus des contacts du joueur.
	float hauteur=smoothstep(1.95,6.6,VERTEX.y);
	float pente=semence-.5;
	VERTEX.xz*=vec2(1.+.32*pente*hauteur,1.-.21*pente*hauteur);
	VERTEX.xz+=hauteur*vec2(pente,.437*sin(semence*38.71));
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	pousse=monde-MODEL_MATRIX[3].xyz;
	couche=round(UV2.x);
	if(couche>=46.) {
		float vague=TIME*1.561+monde.x*.314+monde.z*.412;
		float brise=sin(vague)+.33*sin(2.49*vague+semence*4.29);
		float pointe=min(abs(VERTEX.y)*.129,.085);
		VERTEX.xz+=vec2(brise,.35*cos(vague))*(pointe*vent);
	}
}

void fragment() {
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	vec3 base=COLOR.rgb;
	float d=length(VERTEX);
	float proche=1.-smoothstep(8.,53.,d);
	float marbre=texture(bruit,monde.xz*.281+monde.y*.152).r;
	float grain=texture(bruit,monde.xz*1.651+vec2(.566,.97)*monde.y).r;
	float cavite=1.;
	float brillant=.194;
	if(couche==5.) {
		Surface peau=scan(1.,UV,dFdx(UV),dFdy(UV));
		float mousse=1.-smoothstep(.2,1.97+marbre*.631,pousse.y);
		float lichen=smoothstep(.552,.84,.56*marbre+.62*grain)*mousse;
		base=mix(base,vec3(.132,.162,.047),lichen*.81);
		base*=.517+3.362*dot(peau.albedo,vec3(.28,.564,.156));
		// Écorce qui se creuse le long du fil et noircit au collet.
		vec2 ruban=vec2(dot(monde.xz,vec2(.79,.62))*3.6,monde.y*.31);
		float liege=texture(bruit,ruban+.064*grain).r;
		float fente=1.-smoothstep(.187,.421,.78*liege+.22*marbre);
		float collet=1.-smoothstep(.034,.65+.21*marbre,pousse.y);
		base*=1.+proche*(.234*(liege-.44)-.49*fente)-.348*collet;
		cavite=(.31+.69*peau.cavite)*(1.-.51*collet-.25*fente);
		vec3 u=cross(n,vec3(.0,1.,.0));
		if(length(u)>.01) {
			u=normalize(u);
			n=normalize(n+proche*.417*(u*peau.pente.x+cross(n,u)*peau.pente.y));
		}
	} else if(couche>=46.) {
		// Atténuer les facettes dans l'épaisseur des couronnes. Les deux faces
		// des pétales reçoivent le contre-jour et chaque arbre garde son ton.
		bool fleur=couche==47.;
		vec3 axe=normalize(vec3(pousse.x,1.34+.222*abs(pousse.y),pousse.z));
		vec3 feuille=normalize(n+vec3(.0,.47,.0));
		n=normalize(mix(axe,feuille,.336+.166*proche));
		vec3 ton=mix(vec3(.82,.942,1.043),vec3(1.121,1.075,.747),semence);
		base*=fleur?vec3(1.105,1.036,1.023):ton;
		float cime=smoothstep(1.7,3.54,pousse.y);
		float trouee=smoothstep(.372,.79,.53*marbre+.36*grain+.23*semence);
		vec3 bord=mix(vec3(.701,.823,.968),vec3(1.178,1.137,.798),trouee);
		float ombre=1.-smoothstep(.08,.51,pousse.y);
		base*=mix(vec3(1.-ombre*.4),bord,cime);
		base*=.634+.454*marbre+.163*grain+.174*max(.0,n.y);
		float nervure=smoothstep(.33,.712,.64*grain+.482*marbre);
		base*=1.+proche*(nervure-.4)*.343;
		BACKLIGHT=base*(fleur?.471:.354);
		EMISSION=base*(fleur?.164:.053);
	} else {
		base*=.839+.353*marbre;
	}
	NORMAL=normalize(mat3(VIEW_MATRIX)*n);
	ALBEDO=base*mix(vec3(1.),vec3(1.145,.948,.805),soir);
	ROUGHNESS=.813;
	SPECULAR=brillant;
	AO=cavite;
}
