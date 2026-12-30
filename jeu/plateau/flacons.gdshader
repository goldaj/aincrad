shader_type spatial;
render_mode cull_disabled, unshaded;
#include "res://rendu/air.gdshaderinc"
#include "res://plateau/brumes_rovia.gdshaderinc"
// Verre soufflé et vitraux dans un lot distinct des montures opaques.
// La lumière rasante se calcule dans le repère de l'œil, sans dupliquer
// le rendu de la place pour chaque fiole ni décaler les rayons en stéréo.
varying vec3 monde;
void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
}
void fragment() {
	float vue=clamp(abs(dot(NORMAL,VIEW)),.0,1.);
	float bord=(1.-vue)*(1.-vue);
	vec3 r=normalize(mat3(INV_VIEW_MATRIX)*reflect(-VIEW,NORMAL));
	float brille=clamp(dot(r,normalize(soleil)),.0,1.);
	float pres=1.-smoothstep(2.4,11.86,length(VERTEX));
	float eclat=pres*(pow(brille,57.)*.39+pow(brille,217.)*.754);
	vec3 ciel=mix(vec3(.172,.227,.189),vec3(.454,.765,.871),smoothstep(-.05,.43,r.y));
	ciel=mix(ciel,ciel*vec3(1.,.559,.306),soir);
	vec3 couche=COLOR.rgb;
	float fil=smoothstep(.924,.994,sin(monde.y*77.+sin(monde.x*39.+monde.z*32.)*.864));
	float ligne=pow(clamp(1.-abs(r.y-.67),0.,1.),17.);
	float levre=pow(clamp(1.-abs(vue-.552),0.,1.),7.);
	float clarte=.056+.571*bord;
	vec3 eclairage=(ciel*(clarte+ligne*.363)+vec3(1.,.923,.792)*eclat)*(.77-soir*.29);
	ALBEDO=clamp(couche*(.77+.216*fil+.571*levre-.292*soir)+eclairage,vec3(.01),vec3(1.71));
	ALPHA=clamp(.399+bord*.429+ligne*.213+fil*.061+eclat*.563,.33,.932);
	// Le verre plan des ailes laisse passer le paysage du même œil.
	// L'angle rasant accroît le reflet sans décaler le dessin du rivage.
	if (abs(UV2.x-6.)<.1) {
		ALBEDO=mix(couche,ciel,.671)+eclairage*.378;
		ALPHA=.043+.367*bord+.065*ligne+.047*eclat;
	}
	FOG=banc_du_lac(monde,CAMERA_POSITION_WORLD,TIME,soir,soleil,air_du_plateau(monde,CAMERA_POSITION_WORLD));
}
