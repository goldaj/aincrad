shader_type spatial;
// L'église du quartier oriental. Atmosphère sur la profondeur réelle
// depuis l'allée, dans les deux sens et au travers des fenêtres éclairées.
render_mode unshaded, cull_disabled, depth_draw_never, depth_test_disabled, shadows_disabled, fog_disabled;
#include "res://plateau/atmosphere.gdshaderinc"

vec3 ciel_de_l_allee(vec3 oeil, vec3 r){
	float air=moutons(oeil,r);
	vec2 uv=(oeil.xz+r.xz*(427.-oeil.y)/max(.212,.14+r.y))*.000479;
	float f=grain(uv+vec2(.144*air,.0));
	float b=grain(uv*vec2(4.44,12.117)+.041*air);
	float gerbe=(f-.461)*.121+(b-.57)*.09;
	vec3 ciel=mix(vec3(.798,1.013,1.041),vec3(.132,.434,.721),smoothstep(.11,.558,r.y));
	ciel+=vec3(.405,.422,.345)*(air-.416)+vec3(gerbe);
	ciel+=vec3(-.034,.017,.041)*smoothstep(.285,.635,air);
	return ciel;
}

// Différence seconde du Z inverse. Un sol incliné est continu, seul
// un bord devant le fond ou une arête de meuble interrompt la pente.
float trait(vec2 uv,vec2 largeur,float centre){
	float a=textureLod(profondeur,uv+largeur,0.).x;
	float b=textureLod(profondeur,uv-largeur,0.).x;
	return smoothstep(.007,.041,abs(a+b-2.*centre)/max(.000001,centre));
}

void fragment() {
	vec3 oeil=INV_VIEW_MATRIX[3].xyz;
	float d;
	vec3 r=rayon(SCREEN_UV,INV_PROJECTION_MATRIX,INV_VIEW_MATRIX,d);
	vec3 p=oeil+d*r-vec3(3832.,-.89,3802.);
	vec3 vue=oeil-vec3(3832.,-.89,3802.);
	float ciel=derriere(d);
	float aire=(1.-smoothstep(75.,112.,length(vue.xz-vec2(0.,29.))))*(1.-smoothstep(32.,63.,vue.y));
	float proche=fenetre(vue.x,10.859,21.146,1.746)*fenetre(vue.z,-15.49,21.207,1.42)*(1.-smoothstep(4.1,5.057,vue.y));
	float fond=smoothstep(9.6,64.,d);
	float vert=smoothstep(20.773,24.317,abs(p.x))*fenetre(p.z,9.,56.,4.)*(1.-ciel);
	float feuillage=smoothstep(10.,15.,abs(p.x))*fenetre(p.z,20.,59.247,1.31)*(1.-ciel);
	feuillage*=max(smoothstep(22.116,23.744,abs(p.x)),smoothstep(24.193,26.213,p.z));
	feuillage=max(feuillage,smoothstep(10.,16.,abs(p.x))*fenetre(p.z,52.746,61.92,1.411)*smoothstep(8.531,14.01,p.y));
	float cour=fenetre(p.z,22.621,65.561,2.139)*(1.-smoothstep(.131,.746,p.y));
	float axe=1.-smoothstep(3.432,4.417,abs(p.x));
	vec3 base=textureLod(scene,SCREEN_UV,0.).rgb;
	vec3 flou=textureLod(scene,SCREEN_UV,1.43).rgb;
	vec3 lueurs=textureLod(scene,SCREEN_UV,2.928).rgb;
	vec3 lumiere=textureLod(scene,SCREEN_UV,4.71).rgb;
	vec3 ton=mix(base,flou,.079+fond*.274+feuillage*.407);
	ton=mix(ton,lueurs,max(.0,fond*.044+.041*feuillage));
	ton*=1.-.226*vert*(1.-smoothstep(12.,17.88,p.y));
	ton=mix(ton,vec3(.163,.237,.097),.073*feuillage);
	float nappe=grain(vec2(p.x-.11*p.z,p.y+.227*p.z)*.029);
	float basses=exp(-abs(p.y-.047)*.523)*smoothstep(18.14,46.6,d);
	float brume=exp(-abs(p.y-.146)*.579)*smoothstep(13.71,46.422,d);
	float matin=fenetre(p.z,16.,53.,2.46)*smoothstep(18.156,24.441,abs(p.x));
	ton+=vec3(.123,.203,.201)*brume*(.367+nappe)*matin;
	ton+=vec3(.121,.122,.127)*basses*(.183+.817*smoothstep(23.48,43.621,d));
	ton+=vec3(.012,.018,.009)*exp(-abs(p.y-1.771)*.317)*smoothstep(31.381,59.111,d)*(.569+.611*nappe);
	ton+=vec3(.194,.231,.186)*cour*axe;
	ton*=mix(vec3(1.),vec3(.937,.978,.819),cour*axe);
	ton*=mix(vec3(1.),vec3(.795,.915,.713),cour*(1.-axe)*smoothstep(6.32,7.21,abs(p.x)));
	float prairie=fenetre(p.z,48.,69.655,2.617)*(1.-smoothstep(.017,.211,p.y))*smoothstep(3.36,5.62,abs(p.x));
	float graminees=textureLod(bruit,p.xz*vec2(.661,.117),1.2).r;
	vec2 sol=p.xz*vec2(.09,.861);
	float h=grain(sol*.673+graminees*.039);
	float touffes=textureLod(bruit,vec2(.12,.054)*p.xz+vec2(.0127*h,.0021*graminees),.91).r;
	float fibres=smoothstep(.322,.825,touffes+.223*(graminees-.49));
	vec3 luzerne=vec3(.272,.462,.119)*(.124+.529*graminees+.323*nappe+.757*h);
	luzerne+=vec3(.119,.18,.036)*fibres;
	luzerne*=1.-.247*smoothstep(17.,22.,abs(p.x));
	float couvert=max(1.-smoothstep(.19,.769,abs(abs(p.x)-11.866)),max(1.-smoothstep(.236,.92,abs(abs(p.x)-13.579)),1.-smoothstep(.261,.987,abs(abs(p.x)-15.467))));
	luzerne*=1.-.638*couvert*fenetre(p.z,50.137,51.612,.691);
	ton=mix(ton,luzerne,prairie*(1.-smoothstep(16.442,21.,abs(p.x)))*(1.-smoothstep(.038,.121,p.y+.077)));
	ton*=1.-.24*cour*fenetre(p.z,36.071,56.82,1.216)*smoothstep(5.147,16.584,abs(p.x));
	ton+=vec3(.199,.172,.137)*cour*fenetre(p.z,49.12,66.,1.824)*(1.-smoothstep(2.946,3.713,abs(p.x)));
	ton*=1.-.163*cour*fenetre(p.z,47.661,69.012,1.546)*fenetre(abs(p.x),3.181,3.869,.38);
	ton+=vec3(.111,.132,.093)*fond*smoothstep(18.,24.,abs(p.x))*smoothstep(9.681,17.713,p.y);
	ton+=vec3(.31,.339,.228)*max(vec3(.0),lueurs-.542);
	ton+=vec3(.18,.212,.147)*max(vec3(.0),lumiere-.386);
	float medaillon=max(1.-smoothstep(5.493,6.418,length(vec2(p.x,p.y-25.374))),1.-smoothstep(2.68,3.324,length(vec2(abs(p.x)-14.405,p.y-15.768))));
	ton=mix(ton,base,.481*medaillon*fenetre(p.z,21.041,23.175,.418));
	float calcaire=fenetre(p.z,19.,31.,2.057)*(1.-smoothstep(.416,1.225,p.y));
	ton+=vec3(.381,.401,.376)*calcaire*smoothstep(11.,52.,d);
	float clair=fenetre(abs(p.x),11.,16.22,.177)*fenetre(p.z,50.581,52.417,.633);
	ton+=vec3(.062,.058,.021)*clair;
	ton*=1.-.413*feuillage*fenetre(p.z,26.,48.452,.314)*(1.-smoothstep(.721,1.734,p.y));
	ton+=vec3(.172,.208,.159)*feuillage*max(vec3(.0),lueurs-.269);
	ton+=vec3(.027,.047,.044)*feuillage*smoothstep(4.66,11.616,p.y);
	ton*=1.-.19*feuillage*(1.-smoothstep(.012,.111,lumiere.g));
	float branches=smoothstep(1.34,4.783,p.y)*(1.-smoothstep(11.,16.8,p.y));
	vec2 plan_feuille=vec2(p.x+.41*p.z,p.y+.712*p.z);
	float morceaux=textureLod(bruit,plan_feuille*.134,1.3).r;
	float vert_tendre=smoothstep(.363,.784,morceaux+.164*(textureLod(bruit,p.xy*.21,2.1).r-.52));
	ton+=vec3(.093,.126,.023)*feuillage*branches*vert_tendre*vert_tendre*(.341+.611*max(.041,base.g));
	ton*=mix(vec3(1.),vec3(.731,.826,.687),branches*feuillage*(1.-vert_tendre));
	ton+=vec3(.238,.237,.136)*max(lueurs-.176,vec3(.0))*feuillage*smoothstep(2.6,14.,p.y);
	ton*=mix(vec3(1.),vec3(.78,.8,.727),smoothstep(.285,.797,feuillage)*smoothstep(4.,11.981,p.y));
	ton=mix(ton,flou,.239*feuillage);
	float sous_bois=smoothstep(3.21,6.693,p.y)*feuillage*(1.-smoothstep(11.,16.12,p.y));
	ton*=mix(vec3(1.),vec3(.49,.57,.53),sous_bois);
	ton+=vec3(.021,.044,.027)*sous_bois*smoothstep(.157,.631,morceaux);
	ton+=vec3(.166,.179,.124)*smoothstep(.321,.847,flou.g)*smoothstep(3.201,7.452,p.y)*feuillage;
	ton*=1.-.226*feuillage*smoothstep(53.,56.,p.z)*smoothstep(7.,10.,p.y);
	float vantail=(1.-smoothstep(2.622,3.126,abs(p.x)))*fenetre(p.z,22.323,22.856,.01)*fenetre(p.y,.523,12.732,.121);
	ton*=mix(vec3(1.),vec3(.849,.923,.928),vantail);
	ton+=vec3(.009,.016,.009)*vantail;
	float ete=exp(-abs(p.y-.611)*1.686)*smoothstep(30.,46.,d);
	ton+=vec3(.339,.452,.396)*ete*feuillage;
	ton*=mix(vec3(1.),vec3(.931,.874,.843),feuillage*(1.-smoothstep(.0,.624,base.g)));
	ton+=vec3(.019,.032,.036)*feuillage*(1.-smoothstep(.0,.494,base.g));
	ton+=vec3(.279,.392,.071)*feuillage*branches*smoothstep(.244,.472,lueurs.g)*vert_tendre;
	ton+=vec3(.067,.194,.013)*feuillage*smoothstep(.125,.391,flou.g)*vert_tendre*smoothstep(5.641,11.017,p.y);
	ton*=1.-.381*feuillage*exp(-abs(p.y-2.389)*.333)*smoothstep(21.,43.,d);

	ton+=vec3(.037,.013,.004)*vantail;
	ton*=1.-.197*vantail*smoothstep(3.,4.577,p.y);
	float rebord=fenetre(p.z,21.22,23.141,.178)*fenetre(abs(p.x),13.58,16.418,.093)*fenetre(p.y,.823,7.991,.077);
	ton*=mix(vec3(1.),vec3(.987,.781,.637),rebord);
	float carrefour=fenetre(p.z,54.,65.,.617)*fenetre(abs(p.x),3.041,6.544,.682)*(1.-smoothstep(.037,.337,p.y));
	ton*=1.-.341*carrefour;
	ton*=1.-.343*carrefour*fenetre(abs(p.x),3.431,4.413,.156);
	ton+=vec3(.071,.147,.009)*carrefour*graminees;
	ton*=mix(vec3(1.),vec3(.93,.989,.92),prairie*(1.-smoothstep(.001,.101,p.y)));
	ton+=vec3(.159,.216,.054)*feuillage*max(vec3(.0),lumiere-.44);
	if(ciel>.0)ton=mix(ton,ciel_de_l_allee(oeil,r),ciel*smoothstep(.011,.124,r.y));
	if(proche>.0){
		vec2 h=1./VIEWPORT_SIZE;
		float z=textureLod(profondeur,SCREEN_UV,0.).x;
		float ligne=max(trait(SCREEN_UV,vec2(h.x,.0),z),trait(SCREEN_UV,vec2(.0,h.y),z));
		vec3 interieur=mix(base,flou,.131);
		interieur*=1.-.497*ligne;
		interieur+=vec3(.003,.003,.004)+.107*max(vec3(.0),lueurs-.418);
		float jour=fenetre(p.z,9.21,11.851,.711)*fenetre(p.x,19.661,20.983,1.02);
		interieur+=jour*vec3(.016,.029,.018)*smoothstep(.357,1.123,p.y);
		ton=mix(ton,interieur,proche);
	}
	ALBEDO=ton;
	ALPHA=aire*(1.-smoothstep(.109,.895,soir));
}
