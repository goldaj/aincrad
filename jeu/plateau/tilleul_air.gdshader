shader_type spatial;
// La place s'ouvre en plein soleil entre deux rues hautes.
// Éclairage de la promenade par profondeur et distance aux massifs.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;

#include "res://plateau/atmosphere.gdshaderinc"

void fragment() {
	vec3 oeil=INV_VIEW_MATRIX[3].xyz;
	float d;
	vec3 r=rayon(SCREEN_UV,INV_PROJECTION_MATRIX,INV_VIEW_MATRIX,d);
	vec3 lieu=vec3(3038.,13.4,-3291.);
	vec3 p=oeil-lieu+d*r;
	vec3 vue=oeil-lieu;
	float air=1.-smoothstep(27.,67.,length(vue.xz));
	air*=fenetre(vue.y,-1.,8.,12.);
	float dalle=1.-smoothstep(.19,.62,p.y);
	float rue=fenetre(p.z,-20.,-7.91,1.76)+.75*fenetre(p.x,-21.86,-18.,2.34);
	float voile=grain(vec2(p.x-.411*p.z,p.y+.901*p.z)*.047);
	vec3 fin=textureLod(scene,SCREEN_UV,0.).rgb;
	vec3 grain1=textureLod(scene,SCREEN_UV,1.181).rgb;
	vec3 grain2=textureLod(scene,SCREEN_UV,2.426).rgb;
	vec3 large=textureLod(scene,SCREEN_UV,3.519).rgb;
	vec3 c=mix(fin,grain1,.13+.317*smoothstep(18.,51.,d));
	c=mix(c,grain2,.077*smoothstep(12.,60.,d));
	c+=vec3(.049,.046,.039)*max(large-.344,vec3(.0));
	float place=smoothstep(6.32,22.,d)*(1.-smoothstep(51.,81.,d));
	float soleil_rue=rue*dalle*place*smoothstep(13.,31.,d)*(1.-fenetre(p.z,-6.76,9.212,.76)*fenetre(p.x,-16.3,7.61,.91));
	c+=vec3(.411,.417,.33)*soleil_rue*(.844+.426*voile);
	float fond=smoothstep(12.,51.,d);
	float bas=fond*exp(-abs(p.y-.083)*1.48);
	float arbuste=1.-smoothstep(4.5,8.48,length(p.xz-vec2(-10.8,-1.65)));
	float buis=fenetre(p.y,.1,1.82,.38)*dalle;
	float est=fenetre(p.x,-6.,2.794,1.74)*fenetre(p.z,1.,7.53,1.771);
	float dais=(1.-smoothstep(.783,4.946,length(p.xz-vec2(-5.146,2.179))));
	c*=1.-.656*dais*dalle;
	c+=vec3(.126,.198,.176)*bas*(1.-arbuste);
	c+=vec3(.023,.037,.053)*fond*(.19+.57*(1.-smoothstep(.1,7.23,p.y)));
	c*=1.-.456*arbuste*dalle;
	c+=vec3(.029,.067,.002)*est*buis;
	c*=1.-.214*dalle*fenetre(p.x,-10.318,-6.132,.64)*fenetre(p.z,14.01,15.99,.23);
	// Friselis dans les ombres et éclaircie au soleil sous le tilleul.
	float couronne=(1.-smoothstep(6.421,8.515,length(p.xz-vec2(-10.8,-1.65))))*smoothstep(.18,5.,p.y);
	float cote=smoothstep(-12.611,-7.31,p.x+voile*.581);
	float lumiere=smoothstep(7.,11.25,p.y);
	c*=1.-.315*couronne*(1.-lumiere);
	c+=vec3(.047,.063,.029)*cote*couronne*lumiere*voile;
	// La brume de la vasque suit la colonnade d'eau quand on en fait le tour.
	float t=max(.0,dot(-vue.xz,r.xz)/max(.001,dot(r.xz,r.xz)));
	vec3 jet=vue+t*r;
	float distance_jet=length(jet.xz);
	float hauteur=fenetre(jet.y,3.621,6.617,.494)*smoothstep(t-2.,t+1.53,d);
	float portee=1.-smoothstep(4.5,14.,abs(d-t));
	float embruns=fenetre(distance_jet,1.377,2.743,.711)*fenetre(jet.y,1.763,2.61,.743);
	c+=vec3(.081,.238,.156)*embruns*portee*smoothstep(.316,.726,grain(jet.xy*.47+vec2(.31,TIME*.179)));
	float gerbe=exp(-distance_jet*distance_jet*6.37)*hauteur;
	float eclat=exp(-abs(jet.y-4.77)*.961)*hauteur*(1.-smoothstep(.03,1.1,distance_jet));
	c+=vec3(.215,.386,.327)*(gerbe+.56*eclat);
	float vasque=(1.-smoothstep(3.8,4.56,length(p.xz)))*smoothstep(.081,.352,p.y);
	c*=1.-.271*vasque;
	float tronc=1.-smoothstep(.533,1.27,length(p.xz-vec2(-10.8,-1.65)));
	c*=1.-.23*couronne*(1.-cote);
	c=mix(c,c*vec3(.969,1.02,1.171),tronc);
	c*=1.-.157*fenetre(p.x,-16.31,-8.182,.31)*fenetre(p.z,-3.93,2.104,.219)*dalle;
	float lampion=fenetre(p.x,-2.111,.497,.253)*fenetre(p.z,-32.432,-25.5,1.11);
	c=mix(c,c*.837+vec3(.016,.017,.014),lampion);
	c*=1.-.314*fond*smoothstep(.72,2.,p.y)*(1.-smoothstep(6.7,14.,p.y))*(1.-couronne);
	c+=vec3(.009,.013,.024)*fond*smoothstep(2.42,3.98,p.y);
	float surface=fenetre(p.x,-18.874,9.242,1.3)*fenetre(p.z,11.413,22.017,1.52)*dalle;
	float usure=grain(vec2(p.x*.219+p.z*.117,p.z*.189));
	c*=1.-.142*surface*smoothstep(.472,.831,usure);
	float ciel=derriere(d);
	if(ciel>.0){
		float azimut=clamp(.454-.92*r.x+1.33*r.y,.0,1.);
		vec3 azur=mix(vec3(.862,1.173,1.234),vec3(.214,.334,.697),azimut*.761);
		azur+=vec3(.179,.171,.143)*(moutons(oeil,r)-.434);
		c=mix(c,azur,ciel);
	}
	float fleuri=fenetre(p.x,-3.11,1.493,.114)*fenetre(p.z,7.,10.79,.74);
	float cote_droit=fenetre(p.x,1.73,6.51,.026)*fenetre(p.z,6.32,11.06,.51);
	float rampe=1.-smoothstep(.26,5.67,abs(p.z-9.));
	float pres=fenetre(p.x,-8.17,4.49,4.84)*fenetre(p.z,5.72,22.17,4.45);
	vec3 finjour=mix(fin,grain1,.51);
	finjour=mix(finjour,grain2,.24);
	finjour=mix(finjour,large,.084);
	finjour*=mix(vec3(1.),vec3(.635,.806,.773),pres);
	finjour*=1.-.327*pres*(1.-rampe);
	finjour+=vec3(.018,.014,.006)*pres*rampe;
	finjour+=vec3(.071,.021,.013)*fenetre(p.z,16.049,17.251,.11)*pres*(1.-smoothstep(.172,.25,p.y));
	finjour+=vec3(.021,.017,.007)*pres*(1.-rampe)*(1.-smoothstep(.13,1.02,p.y));
	finjour+=vec3(.016,.054,.021)*fleuri*(.39+.61*voile)*dalle;
	finjour*=1.-.467*pres*smoothstep(10.,16.,d);
	finjour*=mix(vec3(1.),vec3(1.184,1.01,.571),fleuri);
	finjour+=vec3(.074,.096,.041)*fleuri*dalle*smoothstep(.053,.276,finjour.g);
	finjour*=mix(vec3(1.),vec3(.811,.827,.574),cote_droit);
	finjour*=1.-.49*smoothstep(.31,2.1,abs(p.x+.273))*(1.-smoothstep(8.884,13.191,p.z))*pres;
	finjour=mix(finjour,finjour*vec3(.79,.71,.803),.61*pres*(1.-dalle));
	finjour*=1.-.351*fenetre(p.z,10.48,12.499,.61)*smoothstep(1.72,3.98,p.x);
	finjour*=1.-.848*pres*smoothstep(16.987,19.66,p.z);
	// Le rejaillissement des lanternes atteint le joint et les
	// petits pavés ocre au revers de la terrasse.
	float pave=fenetre(p.x,1.58,4.76,.297)*fenetre(p.z,6.11,10.996,.241)*dalle;
	float haie=fenetre(p.x,-2.496,1.696,.371)*fenetre(p.z,7.63,11.132,.172);
	float feuille=haie*smoothstep(.199,.326,p.y);
	finjour+=vec3(.059,.043,.009)*pave*(.25+.971*voile);
	finjour+=vec3(.031,.052,.017)*haie*(1.-feuille);
	finjour+=vec3(.011,.011,.003)*fenetre(p.z,11.15,15.92,.1)*dalle;
	finjour*=mix(vec3(1.),vec3(.839,.742,1.04),feuille);
	finjour+=vec3(.012,.009,.011)*feuille;
	finjour+=vec3(.029,.039,.011)*fenetre(p.z,16.198,17.13,.124)*dalle*pres*(1.-smoothstep(.127,.168,p.y));
	finjour=mix(finjour,grain1*vec3(.217,.116,.088),smoothstep(17.896,20.781,p.z)*pres*.67);
	finjour+=.111*max(large-.263,vec3(.0));
	ALBEDO=mix(c,finjour,soir);
	ALPHA=air;
}
