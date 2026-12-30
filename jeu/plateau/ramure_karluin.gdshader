shader_type spatial;
render_mode cull_disabled, specular_disabled;
#include "res://rendu/air.gdshaderinc"

// Quatre quartiers de feuillage, deux de ramures. Le bord d'attache est
// au pied des pousses. Les houppiers élancés réagissent plus que les herbes.
uniform sampler2D feuillage : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform sampler2D ramures : source_color, filter_linear_mipmap_anisotropic, repeat_disable;
uniform float vent = 1.;
varying flat float espece;
varying vec3 monde;
varying vec3 bouquet;
varying vec3 ton;
varying float lumiere;

void vertex() {
	espece=round(UV2.y);
	vec3 lieu=MODEL_MATRIX[3].xyz;
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	bouquet=normalize(MODEL_NORMAL_MATRIX*NORMAL);
	ton=COLOR.rgb;
	float t=TIME;
	float ombre=sin(dot(monde.xz,vec2(.55,.41))+.63*sin(monde.y*1.04));
	lumiere=clamp(.374+.313*bouquet.y+ombre*.147+.16*dot(bouquet,soleil),.12,.97);
	float onde=sin(monde.x*.59-monde.z*.772+t*1.47);
	float pointe=pow(1.-clamp(UV.y,0.,1.),1.79);
	float souffle=cos(.344*monde.x+.653*monde.z-1.752*t);
	float tronc=espece<4. ? smoothstep(.5,8.,monde.y-lieu.y) : .0;
	float ramure=sin(lieu.x*.214+lieu.z*.291+t*.993);
	vec3 pli=vec3(onde,.176*souffle,.638*souffle)*pointe*(espece>=4.?.023:.072);
	pli+=vec3(.033,.003,-.048)*tronc*ramure;
	monde+=pli*vent;
	VERTEX+=transpose(mat3(MODEL_MATRIX))*pli*vent/max(.042,dot(MODEL_MATRIX[0].xyz,MODEL_MATRIX[0].xyz));
}

void fragment() {
	vec2 st=.004+.492*UV;
	vec4 feuille;
	if (espece==2. || espece==3.) {
		feuille=texture(ramures,st+vec2(espece==3.?.5:.0,.0));
	} else {
		feuille=texture(feuillage,st+vec2(espece==1. || espece==5.?.5:.0,espece>=4.?.5:.0));
	}
	float pres=1.-smoothstep(8.,85.,length(VERTEX));
	vec3 plan=cross(dFdx(VERTEX),dFdy(VERTEX));
	float face=abs(dot(plan,VIEW))*inversesqrt(max(dot(plan,plan),1.e-17));
	float seuil=.231+.121*pres+.626*pres*(1.-smoothstep(.064,.269,face));
	if (feuille.a<seuil) discard;
	vec3 n=normalize(bouquet);
	float contre=pow(max(.0,dot(normalize(monde-CAMERA_POSITION_WORLD),soleil)),3.3);
	float grain=dot(feuille.rgb,vec3(.253,.664,.083));
	vec3 feuilles=(feuille.rgb*.309+ton*(.285+1.814*grain));
	feuilles*=mix(vec3(.481,.716,.873),vec3(1.382,1.31,1.087),lumiere);
	if (espece>=4.) feuilles=mix(feuille.rgb*vec3(.976,1.114,1.136),ton*grain*2.073,espece==5.?.119:.552);
	feuilles*=mix(vec3(1.),vec3(1.218,.931,.819),soir);
	NORMAL=normalize(mat3(VIEW_MATRIX)*n+.224*NORMAL*(FRONT_FACING?1.:-1.));
	ALBEDO=feuilles;
	ALPHA=feuille.a;
	ALPHA_SCISSOR_THRESHOLD=seuil;
	BACKLIGHT=feuilles*.243;
	EMISSION=feuilles*((.118-.071*soir)+contre*.116*lumiere*vec3(1.117,.931,.533));
	ROUGHNESS=.951;
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
}
