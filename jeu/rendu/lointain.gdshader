shader_type spatial;
render_mode cull_disabled, specular_disabled;
#include "res://rendu/air.gdshaderinc"
#include "res://rendu/matiere.gdshaderinc"

uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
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
	float distance_oeil=distance(monde,CAMERA_POSITION_WORLD);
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
			detail=mix(detail,mousse*vec3(.946,1.441,.753),vert);
			ton=mix(ton,detail,.806*(1.-smoothstep(172.,577.,distance_oeil)));
		}
	} else if (touche==29.) {
		ton*=mix(vec3(.111,.293,.177),vec3(.497,.741,.628),smoothstep(.256,.595,grain*.813+bord*.33));
		if (distance_oeil<617.) {
			vec3 gazon=texture(pigments,vec3(monde.xz*.278,12.)).rgb;
			ton*=mix(vec3(1.),.331+gazon*vec3(3.21,3.21,3.04),1.-smoothstep(167.,603.,distance_oeil));
		}
	} else if (touche==4. || touche==20.) {
		ton*=.74+.541*grain;
		if (distance_oeil<476.) {
			ton*=mix(vec3(1.),.357+coupe(monde*vec3(.173,.238,.173),n,3.)*2.841,1.-smoothstep(212.,457.,distance_oeil));
		}
	} else if (touche==8.) {
		ton*=.56+.716*grain;
	} else if (touche==9.) {
		ton+=vec3(.216,.135,.041)*pow(max(.0,dot(n,normalize(soleil+normalize(CAMERA_POSITION_WORLD-monde)))),24.);
	}
	NORMAL=normalize(mat3(VIEW_MATRIX)*n);
	ALBEDO=ton;
	FOG=aerien(distance_oeil,monde-CAMERA_POSITION_WORLD);
	ROUGHNESS=.9;
}
