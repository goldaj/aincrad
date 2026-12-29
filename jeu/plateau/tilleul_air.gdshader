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
	c+=vec3(.298,.317,.234)*soleil_rue*(.844+.426*voile);
	float fond=smoothstep(12.,51.,d);
	float bas=fond*exp(-abs(p.y-.083)*1.48);
	float arbuste=1.-smoothstep(4.5,8.48,length(p.xz-vec2(-10.8,-1.65)));
	float buis=fenetre(p.y,.1,1.82,.38)*dalle;
	float est=fenetre(p.x,-6.,2.794,1.74)*fenetre(p.z,1.,7.53,1.771);
	float dais=(1.-smoothstep(.783,4.946,length(p.xz-vec2(-5.146,2.179))));
	c*=1.-.656*dais*dalle;
	c+=vec3(.069,.103,.091)*bas*(1.-arbuste);
	c+=vec3(.023,.037,.053)*fond*(.19+.57*(1.-smoothstep(.1,7.23,p.y)));
	c*=1.-.391*arbuste*dalle;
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
	c=mix(c,c*vec3(.94,1.174,.691),tronc);
	c*=1.-.157*fenetre(p.x,-16.31,-8.182,.31)*fenetre(p.z,-3.93,2.104,.219)*dalle;
	float lampion=fenetre(p.x,-2.111,.497,.253)*fenetre(p.z,-32.432,-25.5,1.11);
	c=mix(c,c*.961+vec3(.01,.011,.008),lampion);
	// Le lait de chaux du fond reçoit la réverbération du bassin.
	float logis=fenetre(p.x,-36.,-1.,2.)*fenetre(p.z,-38.,-20.,2.46)*smoothstep(.831,2.1,p.y);
	c=c*mix(vec3(1.),vec3(1.37,1.35,1.293),logis);
	float auvent=fenetre(p.z,11.331,24.86,1.7)*dalle;
	c+=vec3(.077,.086,.084)*auvent*max(vec3(.0),fin-.195);
	c=mix(c,c*.51+grain1*vec3(.407,.384,.417)+vec3(.007,.009,.012),.916*couronne);
	c*=1.-.37*couronne*(1.-cote);
	c=mix(c,c*vec3(.818,.798,.72),tronc*smoothstep(.0,.157,p.y));
	c*=mix(vec3(1.),vec3(.931,1.038,.78),fenetre(p.z,-3.,10.146,1.721)*fenetre(p.x,-21.,4.46,2.)*dalle);
	c+=vec3(.031,.054,.074)*auvent*max(vec3(.0),fin-.209);
	c+=vec3(.017,.034,.008)*smoothstep(.42,.85,voile)*dalle*arbuste;
	c*=1.-.314*fond*smoothstep(.72,2.,p.y)*(1.-smoothstep(6.7,14.,p.y))*(1.-couronne);
	c+=vec3(.009,.013,.017)*fond*smoothstep(2.42,3.98,p.y);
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
	// Le soir, la lumière des fenêtres tombe en travers de la rue.
	// La face du muret et son retour suivent la pente de la haie réelle.
	float z_rive = p.z + .21172*(2.514-clamp(p.x,-4.33,2.514));
	float pres=fenetre(p.x,-8.17,4.49,4.84)*fenetre(p.z,5.72,22.17,4.45);
	float couchant=smoothstep(1.795,4.22,p.x+.107*(p.z-13.));
	float pres_sol=pres*dalle;
	float haie=fenetre(p.x,-2.496,2.346,.474)*fenetre(p.z,7.63,11.132,.172);
	float feuille=haie*smoothstep(.205,.416,p.y);
	// Suivre la coupe du chanfrein au lieu d'éclairer un rectangle.
	float bord=2.651+.2817*clamp(9.845-p.z,.0,2.169)+1.299*clamp(7.676-p.z,.0,1.331)
		-.1128*clamp(p.z-9.845,.0,.736)-1.204*clamp(p.z-10.581,.0,.465);
	float cote_pave=smoothstep(-.102,.139,p.x-bord);
	float pave=cote_pave*fenetre(p.x,1.78,4.76,.297)*fenetre(p.z,6.11,10.996,.241)*dalle;
	float pelouse=(1.-cote_pave)*fenetre(p.x,-4.991,5.13,.217)*
		fenetre(p.z,5.101,11.02+.213*(min(p.x,2.008)-2.008),.143);
	float rive=fenetre(z_rive,16.137,17.432,.193)*fenetre(p.x,-4.29,2.637,.069);
	vec3 finjour=mix(fin,grain1,.458+.146*feuille);
	finjour=mix(finjour,grain2,.188);
	finjour=mix(finjour,large,.054);
	finjour*=mix(vec3(1.),vec3(.852,.854,.868),pres);
	finjour*=1.-.231*feuille;
	finjour*=mix(vec3(1.),vec3(.889,.727,.744),pres*(1.-dalle));
	finjour+=vec3(.005,.007,.004)*feuille;
	finjour+=vec3(.016,.011,.006)*pave*(.25+.971*voile);
	finjour+=vec3(.002,.003,.001)*pres_sol;
	float semis=smoothstep(.074,.086,p.y)*pelouse*(1.-smoothstep(.137,.209,p.y));
	finjour+=vec3(.011,.007,.006)*pres_sol;
	finjour+=vec3(.008,.003,.002)*pres_sol*couchant;
	finjour+=vec3(.041,.060,.012)*semis*(.59+.741*voile);
	finjour+=vec3(.05,.041,.013)*pave*smoothstep(.083,.126,p.y);
	finjour+=vec3(.004,.008,.001)*semis*(.487+.61*voile);
	finjour*=mix(vec3(1.),vec3(1.038,1.233,1.179),semis);
	finjour*=1.-.284*pres_sol*(1.-semis)*(1.-rive)*smoothstep(14.4,16.4,z_rive);
	finjour*=1.-.517*pres_sol*couchant*fenetre(p.z,10.474,18.733,.543);
	finjour+=vec3(.01,.009,.005)*rive*pres_sol*(.457+.539*voile);
	finjour*=1.-.536*pres*smoothstep(17.052,18.271,z_rive)*(1.-smoothstep(19.356,22.214,z_rive));
	// Le feuillage intercepte une partie de la lumière. Une seule
	// fonction sert au pied des buis et aux ombres au sol.
	float pied_buis=min(length(p.xz-vec2(1.592,9.801))-.469,
		min(length(p.xz-vec2(.098,9.848))-.262,length(p.xz-vec2(-.679,9.62))-.165));
	float interne=(1.-smoothstep(-.048,.384,pied_buis))*haie*dalle;
	finjour*=1.-.627*interne;
	finjour=mix(finjour,vec3(.148,.198,.039)*(voile*.416+.823),semis*.024);
	finjour+=.111*max(large-.263,vec3(.0));
	ALBEDO=mix(c,finjour,soir);
	ALPHA=air;
}
