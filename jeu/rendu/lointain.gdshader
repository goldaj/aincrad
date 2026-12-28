shader_type spatial;
render_mode cull_disabled, specular_disabled;
#include "res://rendu/air.gdshaderinc"
#include "res://rendu/matiere.gdshaderinc"
#include "res://plateau/hauts_sol.gdshaderinc"

uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float plein_detail = 0.;
varying vec3 monde;
varying vec3 direction;
varying flat float touche;

void vertex() {
	monde = (MODEL_MATRIX * vec4(VERTEX, 1.)).xyz;
	direction=normalize(MODEL_NORMAL_MATRIX*NORMAL);
	touche=round(UV2.x);
}

vec3 coupe(vec3 p, vec3 n, float id) {
	// Les flancs et le dessous sont observables en vol. Le même grain franchit les arêtes.
	vec3 axe=n*n;
	axe*=axe;
	axe/=max(.001,axe.x+axe.y+axe.z);
	return texture(pigments,vec3(p.yz,id)).rgb*axe.x+
		texture(pigments,vec3(p.zx,id)).rgb*axe.y+texture(pigments,vec3(p.xy,id)).rgb*axe.z;
}

void fragment() {
	vec3 n=normalize(direction);
	float distance_reelle=distance(monde,CAMERA_POSITION_WORLD);
	float distance_oeil=max(.0,distance_reelle-plein_detail);
	vec3 ton=COLOR.rgb;
	vec2 p=(monde.xz+monde.y*vec2(.5,.91));
	float grain=texture(bruit,p*.014).r;
	float tache=texture(bruit,p*.073).r;
	float bord=clamp(.321*grain+.421*tache,.0,1.);
	if (touche==28.) {
		float serie=sin(.783*monde.y+grain*6.6+tache*1.6);
		ton*=vec3(.863,.898,1.)*(.559+.831*bord+.092*serie);
		float vert=smoothstep(.517,.842,n.y*.49+bord);
		ton=mix(ton,vec3(.189,.293,.051)*(.72+grain),vert);
		if (distance_oeil<594.) {
			vec3 pierre=coupe(monde*.138,n,7.);
			vec3 mousse=coupe(monde*.253,n,8.);
			vec3 detail=pierre*(.966+1.79*tache)+vec3(.073,.086,.102);
			float strate=sin(monde.y*1.323+tache*3.442+grain*5.47);
			float oxide=smoothstep(.096,.637,bord*grain+.207*strate)*smoothstep(.21,.89,grain);
			vec3 rouille=monde.x<0.?vec3(1.119,.913,.808):vec3(1.411,.87,.631);
			detail*=mix(vec3(.729,.814,.92),rouille,.966*oxide);
			detail*=.922+.128*serie+.091*strate;
			float pan=smoothstep(49.,63.,monde.y)*smoothstep(.269,.765,n.y*.479+bord+.39*tache);
			detail=mix(detail,mousse*vec3(.946,1.441,.753),max(vert,.92*pan));
			ton=mix(ton,detail,.806*(1.-smoothstep(172.,577.,distance_oeil)));
		}
	} else if (touche==29.) {
		ton*=mix(vec3(.111,.293,.177),vec3(.497,.741,.628),smoothstep(.256,.595,grain*.813+bord*.33));
		if (distance_oeil<617.) {
			vec2 uv=monde.xz;
			vec4 q=jardin_haut(uv);
			vec3 gazon=texture(pigments,vec3(uv*.278,12.)).rgb;
			vec3 fourre=texture(pigments,vec3(uv*.426,13.)).rgb;
			vec3 sentier=texture(pigments,vec3(uv*.341,11.)).rgb;
			vec3 parvis=texture(pigments,vec3(uv*.478,9.)).rgb;
			float grain_fin=texture(bruit,uv*.45).r-.5;
			float pied=smoothstep(.031,.892,q.b+grain_fin*.438);
			float trace=smoothstep(.211,.577,q.a+grain_fin*.143);
			// Ombre des racines, sentier d'herbe rase puis petit seuil en pavés.
			vec3 manteau=ton*(.331+gazon*vec3(3.21,3.21,3.04));
			manteau*=mix(vec3(.71,.836,.971),vec3(1.121,1.076,.759),smoothstep(.188,.789,tache+.59*grain_fin));
			manteau=mix(manteau,fourre*vec3(1.24,1.376,.857),pied*.893);
			manteau=mix(manteau,sentier*vec3(1.476,1.391,.893),trace*.716);
			manteau=mix(manteau,parvis*vec3(1.126,1.042,.857),smoothstep(.634,.886,q.a));
			ton=mix(ton,manteau,1.-smoothstep(167.,603.,distance_oeil));
		}
	} else if (touche==4. || touche==20.) {
		ton*=.74+.541*grain;
		if (distance_oeil<476.) {
			ton*=mix(vec3(1.),.357+coupe(monde*vec3(.173,.238,.173),n,3.)*2.841,1.-smoothstep(212.,457.,distance_oeil));
		}
	} else if (touche==8.) {
		// Conserver la gamme des ardoises depuis Horunka et distinguer
		// la flèche aux tons chauds des trois voisines, même à contre-jour.
		vec3 patine=monde.x<0. ? (monde.z<0.?vec3(.838,.836,1.122):vec3(.719,1.,1.)) :
			(monde.z<0.?vec3(.839,1.124,.633):vec3(3.43,.746,.411));
		ton*=patine*(.66+.734*grain);
		if (distance_oeil<313.) {
			vec3 ecailles=texture(pigments,vec3(UV*vec2(1.517,.721),5.)).rgb;
			ton*=mix(vec3(1.),.527+ecailles*4.429,1.-smoothstep(122.,311.,distance_oeil));
		}
	} else if (touche==9.) {
		ton+=vec3(.216,.135,.041)*pow(max(.0,dot(n,normalize(soleil+normalize(CAMERA_POSITION_WORLD-monde)))),24.);
	}
	NORMAL=normalize(mat3(VIEW_MATRIX)*n);
	ALBEDO=ton;
	FOG=aerien(distance_reelle,monde-CAMERA_POSITION_WORLD);
	ROUGHNESS=.9;
}
