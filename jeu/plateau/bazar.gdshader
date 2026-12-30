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
	ton+=vec3(.0,.092,.139)*(.094*bas+halo*(.387+.227*nappe)*avers);
	ton+=vec3(.0,.039,.103)*halo*nappe*exp(-abs(diagonale-2.784)*.341);
	ton*=1.-.526*halo;
	ton*=1.-.493*reflet*smoothstep(3.,9.,d)*smoothstep(.93,2.611,local.x)*(1.-smoothstep(1.33,4.,local.y));
	ton*=1.-.326*loi*(1.-smoothstep(6.6,7.23,local.y));
	ton+=vec3(.028,.032,.011)*loi*exp(-abs(local.y-4.)*2.15);
	ton+=vec3(.018,.063,.071)*exp(-abs(local.y-.97)*.76)*loi;
	ton+=vec3(.023,.064,.071)*exp(-abs(diagonale-3.428)*1.3)*halo*nappe;
	float rayon_est=smoothstep(.019,.546,r.x)*smoothstep(4.,12.5,d);
	float lueur=exp(-abs(r.y-.704*r.x+.085)*14.4);
	ton+=vec3(.057,.14,.192)*rayon_est*lueur*nappe;
	float source=smoothstep(3.,11.,d)*smoothstep(.31,.52,-r.z);
	float puits=exp(-abs(r.y-.697*r.x+.221)*11.);
	ton+=vec3(.009,.087,.164)*source*puits*(.116+.98*rayon_est);
	float aube=exp(-abs(r.y-.299)*2.)*smoothstep(.079,.48,r.x);
	ton+=vec3(.022,.031,.083)*source*aube;
	ton+=vec3(.033,.073,.035)*source*smoothstep(-.31,-.148,r.x)*(1.-smoothstep(-.176,.063,r.x))*smoothstep(-.281,.127,r.y);
	ton+=vec3(.026,.043,.115)*rayon_est*(.424+.536*nappe)*smoothstep(1.34,4.695,local.y);
	ton*=1.-.434*rayon_est*(1.-smoothstep(9.136,12.396,local.z));
	float zeste=exp(-abs(local.y-.257)*.526)*smoothstep(10.,23.,d);
	ton+=zeste*vec3(.016,.046,.039);
	float auvent=fenetre(local.z,16.176,20.214,.043)*fenetre(local.x,-3.132,-1.644,.048)*fenetre(local.y,1.89,2.57,.051);
	ton+=vec3(.185,.161,.142)*auvent*nappe*(1.-smoothstep(2.167,2.411,local.y));
	float porche=fenetre(local.z,15.46,19.74,.81)*smoothstep(.012,.794,local.x)*(1.-smoothstep(.69,2.994,local.y));
	ton=mix(ton,vec3(.621,.816,.656)*ton+vec3(.004,.01,.006),porche);
	float venelle=fenetre(local.z,3.8,15.631,1.04)*fenetre(local.x,-4.535,-1.494,.312)*fenetre(local.y,.0,2.59,.52);
	ton+=vec3(.037,.068,.017)*venelle*smoothstep(4.2,12.,d);
	float seuil=fenetre(local.z,-2.11,1.456,.322)*fenetre(local.x,-7.41,6.64,.558);
	ton+=vec3(.045,.037,.033)*seuil*smoothstep(3.399,5.854,local.y);
	ton*=1.-.37*smoothstep(6.831,8.19,local.y)*fenetre(local.z,-9.616,-2.48,.328)*fenetre(local.x,-10.32,-1.891,.47);
	float claie=smoothstep(2.943,3.537,local.x)*fenetre(local.z,9.758,11.283,.21);
	ton+=vec3(.136,.113,.054)*claie*fenetre(local.y,.844,3.257,.338)*smoothstep(5.18,7.732,d);
	ton+=vec3(.053,.031,.034)*claie*fenetre(local.y,2.961,3.417,.383)*fenetre(local.z,9.366,10.437,.272);
	float passage=smoothstep(.216,.784,-r.z)*smoothstep(3.163,12.502,d);
	float pierre=fenetre(local.z,2.3,17.13,1.37)*smoothstep(1.572,3.486,local.x);
	ton=mix(ton,vec3(.94,1.081,1.134)*ton+vec3(.009,.031,.046),passage*pierre*exp(-abs(local.y-2.161)*.492));
	ton+=vec3(.119,.237,.242)*exp(-abs(local.y-1.383)*1.269)*fenetre(local.x,.93,2.987,.71)*fenetre(local.z,5.1,10.731,2.)*passage;
	float front=fenetre(local.z,13.191,18.677,.991)*fenetre(local.x,-2.878,-1.69,.728)*fenetre(local.y,.576,1.38,.68);
	ton+=vec3(.016,.049,.021)*front*smoothstep(3.79,6.661,d);
	ton+=vec3(.029,.072,.126)*source*bas*exp(-abs(local.y-.954)*1.216)*smoothstep(11.,16.8,d);
	float ciel=derriere(d)*smoothstep(-.046,.044,r.y);
	if (ciel>.0) {
		float nuages=moutons(oeil,r);
		float azimut=clamp(-.086-1.397*r.x+1.858*r.y,.0,1.);
		vec3 matin=mix(vec3(.642,1.318,1.308),vec3(.116,.175,.391),azimut*.83);
		matin+=vec3(.356,.347,.328)*(nuages-.472);
		ton=mix(ton,matin,ciel);
	}
	ALBEDO=ton;
	ALPHA=air*(1.-smoothstep(.16,.89,soir));
}
