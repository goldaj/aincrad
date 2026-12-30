shader_type spatial;
// Touffes de luzerne et hautes graminées. Déplacement nul à la racine.
render_mode unshaded, cull_disabled, fog_disabled, skip_vertex_transform;
#include "res://rendu/air.gdshaderinc"
#include "res://rendu/vent.gdshaderinc"
#include "res://plateau/epis.gdshaderinc"
uniform float vent=1.;
uniform float portee=43.;
uniform vec3 pied=vec3(.0);
varying vec3 couleur;
varying vec3 nature;

void vertex() {
	vec3 base=MODEL_MATRIX[3].xyz;
	float d=distance(base,MAIN_CAM_INV_VIEW_MATRIX[3].xyz);
	float h=clamp(UV.y,.0,1.);
	float fauche=1.-smoothstep(.76*portee,portee,d);
	float energie=INSTANCE_CUSTOM.x;
	float bord=INSTANCE_CUSTOM.y;
	float saison=INSTANCE_CUSTOM.z==1. ? 1. : 0.;
	bool foret=INSTANCE_CUSTOM.z>1.5;
	float graine=INSTANCE_CUSTOM.w;
	vec3 herbe=VERTEX;
	// Les sept lames basculent à des vitesses différentes. Donner aux
	// grandes une nervure qui se courbe et retombe vers la pointe.
	float souple=saison*(.397+.617*graine);
	herbe.xz*=1.+souple*(.68+h*.711);
	herbe.y*=1.-souple*.216*smoothstep(.71,.99,h);
	herbe.y*=fauche;
	if(INSTANCE_CUSTOM.z>2.5) {
		// Gazon court du bassin, y compris au pied de la haie de briques.
		herbe.y*=.713+.203*graine;
	}
	vec3 p=(MODEL_MATRIX*vec4(herbe,1.)).xyz;
	float onde=sin(TIME*1.7+base.x*1.176+base.z*.733+sin(base.z*2.7+.51*base.x)+.33*graine);
	vec2 biais=oscillation(base,.121,vent,TIME);
	biais+=vec2(.024,.012)*vent*onde;
	float pas=1.-smoothstep(.053,.624,distance(base,pied));
	biais+=pas*.46*(base-pied).xz;
	float avance=h*h*fauche*mix(.329,.971,saison);
	p.xz+=avance*biais;
	p.y-=avance*min(.24,dot(biais,biais)*2.1);
	VERTEX=(VIEW_MATRIX*vec4(p,1.)).xyz;
	nature=p;
	float touffe=energie*.61+graine*.39;
	float vert=clamp(.171*touffe+.799*h+.079*onde,.0,1.);
	vec3 feuille=mix(vec3(.026,.159,.012),vec3(.389,.861,.056),vert);
	feuille=mix(feuille,vec3(.493,.919,.084),(.52+.166*vert)*(1.-bord));
	feuille*=.378+.853*touffe;
	vec3 sec=mix(vec3(.121,.073,.017),vec3(.823,.713,.172),vert);
	sec*=.563+.744*touffe;
	vec3 soir_or=mix(vec3(.058,.024,.016),vec3(1.,.693,.233),vert*vert);
	soir_or*=.557+.726*touffe;
	if (saison>.5 && soir>.001) {
		vec2 s=sillon_du_pre(base.xz);
		float vague=vague_du_pre(s,TIME);
		float lumiere=graine-.48+.719*(energie-.431)+.078*onde;
		soir_or=or_du_pre(s,vague,h,lumiere);
	}
	couleur=mix(mix(feuille,sec,saison),soir_or,soir);
	if (INSTANCE_CUSTOM.z>2.5) {
		vec2 lieu=base.xz-vec2(3038.,-3291.);
		float arbre=length(lieu+vec2(11.62,1.66));
		float tache=.47+.164*sin(lieu.x*3.1+lieu.y*2.7)+.18*sin(lieu.x*2.3-lieu.y*1.41)+.081*onde;
		float ajour=smoothstep(.35,.839,tache);
		float rayon=length(lieu-vec2(-.71,9.3));
		float jour=smoothstep(4.5,8.52,arbre+tache+.136*onde)*.93+.07;
		float abri=smoothstep(3.76,5.115,length(lieu))*(.217+.783*jour);
		float l=clamp(vert*.733+.059*onde+.211*touffe,.0,1.);
		couleur=mix(vec3(.087,.243,.023),vec3(.581,.886,.127),l);
		couleur*=vec3(.726,1.083,.839)*(.558+.475*touffe+.15*ajour)*abri;
		couleur+=vec3(.069,.17,.041)*ajour*(1.-jour);
		couleur+=vec3(.024,.043,.039)*(1.-abri);
		vec3 nuit=mix(vec3(.083,.097,.012),vec3(.363,.534,.134),l*l);
		nuit*=.734+.236*smoothstep(-.4,.51,touffe);
		nuit*=.123+.472*(1.-smoothstep(1.58,7.429,rayon));
		// La lisière reçoit la lumière rasante du porche. Les pieds des
		// trois groupes se lisent encore quand on s'approche à contre-jour.
		float haie=min(length(lieu-vec2(1.61,9.801))-.493,
			min(length(lieu-vec2(.098,9.848))-.302,length(lieu-vec2(-.679,9.62))-.169));
		nuit*=.489+.511*smoothstep(-.037,.237,haie);
		nuit*=1.+3.233*smoothstep(13.919,15.177,lieu.y);
		nuit*=.546+.763*tache+.222*h;
		nuit+=vec3(.043,.071,.016)*(.237+.522*h+.468*tache)*jour;
		couleur=mix(couleur,nuit,soir);
	} else if (foret) {
		float eclaircie=.57+.227*sin(base.x*1.773-base.z*.831)+.216*cos(base.z*2.997+.58*base.x);
		float t=vert*vert*eclaircie;
		couleur=mix(vec3(.021,.071,.037),vec3(.547,.851,.092),t)*(.492+.786*touffe);
		couleur*=mix(vec3(1.),vec3(1.07,.561,.351),soir);
	}
}

void fragment() {
	// Un triangle plus fin qu'un échantillon MSAA peut extrapoler les
	// attributs en dehors des deux lèvres. Borner la nervure à la feuille.
	float rainure=1.-abs(clamp(UV.x,.0,1.)*2.-1.);
	vec3 c=clamp(couleur,vec3(.023,.011,.009),vec3(1.37,1.12,.593))*(.828+.171*rainure);
	vec4 fond=air_du_plateau(nature,CAMERA_POSITION_WORLD);
	ALBEDO=mix(c,fond.rgb,clamp(fond.w,.0,1.));
}
