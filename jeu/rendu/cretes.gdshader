shader_type spatial;
render_mode unshaded,cull_disabled,fog_disabled;
#include "res://rendu/air.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
varying vec3 p;
varying vec3 direction;

void vertex() {
	p=VERTEX;
	direction=NORMAL;
}

void fragment() {
	vec3 n=normalize(direction);
	float d=length(CAMERA_POSITION_WORLD-p);
	float maille=texture(bruit,p.xz*.000657).r;
	float nuage=texture(bruit,p.xz*.00137).r;
	float foret=texture(bruit,p.xz*.01368).r;
	float rocher=smoothstep(.168,.55,1.-n.y+maille*.349);
	float versant=smoothstep(.043,.643,dot(n,soleil)+.13*foret);
	float haut=smoothstep(276.,453.,p.y+nuage*84.);
	vec3 col=mix(vec3(.061,.192,.117),vec3(.318,.467,.117),maille+.23*foret);
	col=mix(col,vec3(.359,.337,.259)*(.639+.611*nuage),rocher);
	col=mix(col,vec3(.896,.926,.893),haut*max(.0,n.y));
	col*=mix(vec3(.269,.558,.832),vec3(.989,.937,.743),versant);
	vec3 brume=mix(vec3(.601,.829,.923),vec3(.994,.531,.269),soir);
	vec3 soleil_chaud=vec3(.971,.534,.369);
	col=mix(col,col*soleil_chaud+.057,soir);
	vec4 air=air_au_sol(p-CAMERA_POSITION_WORLD);
	float vapeur=1.-exp(-.000269*d);
	vec3 pale=mix(vec3(.403,.689,.805),vec3(.895,.496,.251),soir);
	col=mix(col,pale,vapeur);
	col=mix(col,brume,.636*smoothstep(.647,.993,UV.x));
	float joint=1.-smoothstep(.0,.26,UV.x);

	vec3 ici=vec3(.125,.247,.067)*(.581+foret)*(.596+.612*versant);
	ALBEDO=mix(col,mix(ici,air.rgb,air.a),joint);
}
