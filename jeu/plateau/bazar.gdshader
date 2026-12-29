shader_type spatial;
// Cité du Départ, lumière diffuse et réfraction des étals.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;

#include "res://plateau/atmosphere.gdshaderinc"

void fragment() {
	vec3 oeil=INV_VIEW_MATRIX[3].xyz;
	float d;
	vec3 r=rayon(SCREEN_UV,INV_PROJECTION_MATRIX,INV_VIEW_MATRIX,d);
	vec3 p=oeil+d*r;

	vec3 local=p-vec3(2875.83,-.55,3524.);
	vec3 vue=oeil-vec3(2875.83,-.55,3524.);
	float air=(1.-smoothstep(8.,22.,abs(vue.x)))*fenetre(vue.z,-13.,20.,16.);
	air*=smoothstep(-1.,1.,vue.y)*(1.-smoothstep(10.,31.,vue.y));
	float loi=smoothstep(7.,32.,d);
	vec3 base=textureLod(scene,SCREEN_UV,0.).rgb;
	base=mix(base,textureLod(scene,SCREEN_UV,1.019).rgb,.223+.366*loi);
	base=mix(base,textureLod(scene,SCREEN_UV,2.1).rgb,.087*loi);
	vec3 ton=base;
	vec3 large=textureLod(scene,SCREEN_UV,3.319).rgb;
	vec3 halo_large=textureLod(scene,SCREEN_UV,4.611).rgb;
	ton+=vec3(.19,.178,.139)*max(vec3(.0),large-.52);
	ton+=vec3(.151,.128,.081)*max(vec3(.0),halo_large-.41);
	float bas=smoothstep(5.1,14.4,d)*(1.-smoothstep(1.46,6.784,local.y));
	float haut=smoothstep(4.,14.,local.y);
	float brume=loi*(.5+.5*haut);
	ton=mix(ton,vec3(.509,.824,.883),.109*brume);
	float nappe=grain(vec2(local.x-.312*local.z,local.y)*.0176);
	float diagonale=local.y-.616*local.x+.219*local.z;
	float avers=exp(-abs(diagonale-2.641)*1.217);
	float reflet=(1.-smoothstep(4.16,6.32,abs(local.x)))*fenetre(local.z,1.,15.62,4.59);
	float halo=smoothstep(4.7,9.,d)*reflet*smoothstep(-1.962,1.975,local.x);
	ton+=vec3(.0,.139,.241)*(.094*bas+halo*(.387+.227*nappe)*avers);
	ton+=vec3(.0,.078,.164)*halo*nappe*exp(-abs(diagonale-2.784)*.341);
	ton*=1.-.671*halo;
	ton*=1.-.493*reflet*smoothstep(3.,9.,d)*smoothstep(.93,2.611,local.x)*(1.-smoothstep(1.33,4.,local.y));
	ton*=1.-.326*loi*(1.-smoothstep(6.6,7.23,local.y));
	ton+=vec3(.028,.032,.011)*loi*exp(-abs(local.y-4.)*2.15);
	ton+=vec3(.018,.063,.071)*exp(-abs(local.y-.97)*.76)*loi;
	ton+=vec3(.029,.073,.066)*exp(-abs(diagonale-3.428)*1.3)*halo*nappe;
	float rayon_est=smoothstep(.019,.546,r.x)*smoothstep(4.,12.5,d);
	float lueur=exp(-abs(r.y-.704*r.x+.085)*14.4);
	ton+=vec3(.023,.132,.197)*rayon_est*lueur*nappe;
	float source=smoothstep(3.,11.,d)*smoothstep(.31,.52,-r.z);
	float puits=exp(-abs(r.y-.697*r.x+.221)*11.);
	ton+=vec3(.007,.112,.192)*source*puits*(.116+.98*rayon_est);
	float aube=exp(-abs(r.y-.299)*2.)*smoothstep(.079,.48,r.x);
	ton+=vec3(.022,.031,.083)*source*aube;
	ton+=vec3(.033,.073,.035)*source*smoothstep(-.31,-.148,r.x)*(1.-smoothstep(-.176,.063,r.x))*smoothstep(-.281,.127,r.y);
	ton+=vec3(.036,.073,.151)*rayon_est*(.424+.536*nappe)*smoothstep(1.34,4.695,local.y);
	ton*=1.-.434*rayon_est*(1.-smoothstep(9.136,12.396,local.z));
	float zeste=exp(-abs(local.y-.257)*.526)*smoothstep(10.,23.,d);
	ton+=zeste*vec3(.016,.046,.039);
	float auvent=fenetre(local.z,16.176,20.214,.043)*fenetre(local.x,-3.132,-1.644,.048)*fenetre(local.y,1.89,2.57,.051);
	ton+=vec3(.185,.161,.142)*auvent*nappe*(1.-smoothstep(2.167,2.411,local.y));
	float ciel=derriere(d)*smoothstep(-.046,.044,r.y);
	if (ciel>.0) {
		float nuages=moutons(oeil,r);
		float azimut=clamp(-.086-1.397*r.x+1.858*r.y,.0,1.);
		vec3 matin=mix(vec3(.632,1.214,1.092),vec3(.136,.225,.513),azimut*.71);
		matin+=vec3(.356,.347,.328)*(nuages-.472);
		ton=mix(ton,matin,ciel);
	}
	ALBEDO=ton;
	ALPHA=air*(1.-smoothstep(.16,.89,soir));
}
