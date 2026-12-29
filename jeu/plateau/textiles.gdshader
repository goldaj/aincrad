shader_type spatial;
// La même lumière éclaire le bossage, le tissu et la joue des cageots.
render_mode cull_disabled, unshaded, fog_disabled;
#include "res://plateau/peinture.gdshaderinc"

float toile(vec3 p,float x,float debut,float fin,float hauteur) {
	float y=hauteur-p.y;
	float portee=(p.x-x)*sign(x);
	float z=p.z-.392*y;
	float b=.023+.031*max(0.,y);
	return smoothstep(-b,b,portee+.143*y)*pan(z,debut,fin,b)*smoothstep(-.032,.04,y);
}

void fragment() {
	vec3 p=position_locale;
	vec3 oeil=CAMERA_POSITION_WORLD;
	vec3 monde=(INV_VIEW_MATRIX*vec4(VERTEX,1.)).xyz;
	vec3 r=normalize(oeil-monde);
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	if(dot(n,r)<0.)n=-n;
	vec3 a=normalize(vec3(incidence.x,1.,incidence.y));
	float e=dot(n,a);
	float jour=soleil_local(p,n)*smoothstep(-.015,.104,e);
	vec3 couche=pinceau(COLOR.rgb,p,n,UV);
	float fin=pan(p.z,-3.,19.56,1.77);
	float debout=pan(p.x,-4.58,4.264,.138);
	float dos=pan(p.z,-1.286,1.286,.825);
	float lumiere=jour*(.568+.508*e);
	float sol=(1.-smoothstep(.056,.097,p.y))*smoothstep(.792,.922,n.y);
	float pied=1.-smoothstep(.066,.668,p.y);
	float haut=smoothstep(2.1,6.284,p.y);
	float arc=pan(p.x,-1.793,1.51,.173)*dos;
	float aile=pan(p.z,2.1,20.13,.61);
	float etal=pan(p.x,1.097,3.349,.221)*pan(p.z,9.982,15.87,.183)*(1.-smoothstep(1.47,2.16,p.y));
	float frais=pan(p.x,-4.561,-1.163,.28)*pan(p.z,5.04,20.02,.413)*(1.-smoothstep(1.63,2.16,p.y));
	float feu=pan(p.x,3.272,3.957,.079)*pan(p.z,9.376,16.891,.352);
	float auvent=pan(p.z-.321*(3.211-p.y),11.872,15.819,.081)*(1.-smoothstep(3.92,4.122,p.y));
	float niche=feu*auvent;
	float abri=max(toile(p,-1.876,16.153,19.505,2.079),toile(p,-1.863,11.727,15.283,2.132));
	abri=max(abri,toile(p,-1.34,6.892,10.719,2.042));
	float reflet=pan(p.x,2.45,8.94,.104)*pan(p.z,17.584,17.794,.021);
	float fond=pan(p.z,15.868,17.672,.024)*pan(p.x,2.305,2.62,.029);
	vec3 ombre=mix(vec3(.138,.179,.154),vec3(.243,.292,.283),haut);
	ombre+=n.y*vec3(.032,.026,.021);
	vec3 ambre=vec3(1.133,1.196,1.073);
	vec3 irradiation_locale=ombre+ambre*lumiere;
	irradiation_locale*=mix(vec3(1.),vec3(.336,.318,.266),abri);
	vec3 renvoi=mix(vec3(1.74,1.591,1.224),vec3(  .069,.077,.067),auvent);
	irradiation_locale=mix(irradiation_locale,renvoi,feu);
	irradiation_locale=mix(irradiation_locale,mix(vec3(.244,.251,.161),vec3(1.315,1.249,1.088),smoothstep(2.475,2.794,p.y)),reflet);
	irradiation_locale=mix(irradiation_locale,vec3(.093,.174,.149),fond);
	irradiation_locale=mix(irradiation_locale,vec3(.274,.289,.282)*(.548+.449*max(.0,n.y)+.129*n.z),etal);
	irradiation_locale=mix(irradiation_locale,vec3(.163,.171,.149)+vec3(.221,.219,.225)*max(.0,n.y),frais);
	irradiation_locale*=1.-.361*arc-.153*pied*(1.-sol);
	vec3 ton=couche*irradiation_locale;
	float grain=poussiere(p.zy*.154+.077*p.x);
	float nord=pan(p.z,-3.,2.,.15)*pan(p.x,-7.2,5.1,1.12);
	float profond=smoothstep(.03,1.74,abs(p.x));
	float sous=1.-smoothstep(.0,.41,p.y);
	float entree=pan(p.z,11.31,17.4,.136)*pan(p.x,1.042,2.644,.141);
	float abri_haut=pan(p.z,2.84,16.428,.47)*pan(p.x,3.126,4.103,.216);
	ton*=1.-.351*sous*profond;
	ton+=vec3(.207,.223,.118)*nord*profond*grain*step(1.89,p.y);
	ton*=1.-.731*abri_haut*(1.-feu)*smoothstep(2.119,3.14,p.y);
	ton*=1.-.41*pan(p.z,15.804,20.301,.319)*pan(p.x,-4.484,-3.762,.116)*(1.-smoothstep(.972,2.167,p.y));
	ton+=vec3(.007,.009,.006)*fin*debout*(1.-sol*.994);
	if(sol>.0) {
		float humidite=poussiere(p.xz*.113+grain*.052);
		float lichen=smoothstep(.33,.86,humidite+.179*cos(.46*p.z));
		vec3 pierre=couche*mix(vec3(.123,.149,.106),vec3(1.027,1.277,1.012),jour);
		pierre=mix(pierre,pierre*vec3(.741,1.094,.469),lichen*.718);
		pierre*=1.-.34*smoothstep(.916,3.24,abs(p.x));
		pierre*=1.-.343*arc;
		// Cassure de l'ombre entre l'étal et la saillie d'angle.
		float plis=.037*sin(2.84*p.z)+.016*cos(8.166*p.z);
		float saillie=.093*(p.z-16.412)+.653*smoothstep(17.084,17.274,p.z)-.241*smoothstep(17.56,18.493,p.z);
		saillie=clamp(saillie,-.331,.761);
		float store=smoothstep(-.079,.057,p.x+plis+saillie-.022);
		store*=pan(p.z,9.31,20.781,.782);
		// La galerie et le store interceptent le même jour. Le rebond
		// reste unique dans leur recouvrement, y compris sur les joints.
		vec3 ombre_portee=couche*vec3(.113,.184,.128)*(.78+.36*humidite);
		pierre=mix(pierre,ombre_portee,store);
		pierre*=1.-.306*pan(p.x,-4.46,-1.62,.242)*aile;
		float vert=poussiere(p.xz*.147+humidite*.03);
		pierre+=(vec3(.256,.261,.074)*smoothstep(.23,.677,vert)+vec3(.127,.324,.173)*smoothstep(.33,.661,humidite)-.136)*jour*(1.-store);
		pierre*=1.-.162*pan(p.z,14.61,18.86,.42)*smoothstep(.127,.694,humidite);
		pierre=mix(pierre,pierre*vec3(.514,.899,.719)+vec3(.044,.091,.062),pan(p.x,-2.16,-.192,.386)*pan(p.z,15.632,19.194,.75)*jour*.822*(1.-store));
		pierre=mix(pierre,pierre*vec3(1.057,.784,.708)+vec3(.124,.021,.022),pan(p.x,-.89,.291,.331)*pan(p.z,16.59,17.666,.318)*(1.-store)*jour);
		float contact=.0;
		for(int j=0;j<7;j++){
			vec2 pot=j==0?vec2(1.518,11.831):j==1?vec2(1.537,12.56):j==2?vec2(.822,18.62):j==3?vec2(1.924,18.136):j==4?vec2(-2.057,19.39):j==5?vec2(-2.159,18.243):vec2(-2.122,17.536);
			float rad=j==0?.313:j==3?.391:j==2?.29:j==1?.247:.236;
			float dn=length(p.xz-pot);
			contact=max(contact,1.-smoothstep(rad*.623,rad*1.467,dn));
		}
		float socle=pan(p.x,1.41,3.611,.196)*pan(p.z,12.974,16.688,.103);
		pierre*=1.-.736*max(socle,contact);
		ton=mix(ton,pierre,sol);
	}
	if(touche==2.){
		ton+=vec3(.006,.006,.003)*grain;
		float clair=smoothstep(.022,.194,n.y);
		float chant=1.-smoothstep(.21,.528,abs(n.z));
		float fibre=poussiere(vec2(p.z*4.178+p.x*2.628+p.y*.208,p.y*.281));
		float nervure=poussiere(vec2(p.z*10.15+p.x*7.68,p.y*.1+.056*fibre));
		float planche=poussiere(vec2(.051*p.z+.497*p.x,.096*p.y+.058*grain));
		float avec=sin(391.1*p.z+131.*p.x+7.13*fibre+.72*nervure);
		ton*=.655+.307*chant+.213*planche+.304*(fibre-.5)+.182*(nervure-.5)+.034*avec;
		ton*=mix(vec3(1.),vec3(1.227,1.476,2.135),max(frais,etal));
		ton*=1.-.712*sous;
		ton*=1.-.44*(1.-smoothstep(.737,.931,p.y))*pan(p.x,1.903,2.821,.092)*aile;
		ton*=.655+.432*smoothstep(-.621,.351,n.y);
		ton+=vec3(.037,.042,.023)*clair;
		float gorge=smoothstep(-.137,.432,n.z)*entree;
		ton*=1.-.631*gorge;
		ton*=1.-.296*entree*pow(abs(n.y),3.29);
		ton*=1.-.468*pan(p.z,13.026,13.741,.021)*entree*step(.896,p.x)*smoothstep(1.173,1.839,p.x);
		float bordure=pan(p.x,1.816,2.088,.141)*pan(p.y,.139,.792,.084)*pan(p.z,11.021,16.66,.08);
		ton+=vec3(.045,.037,.021)*bordure;
		ton*=1.-.51*pan(p.z,11.6,13.886,.112)*pan(p.x,1.906,3.731,.101)*pan(p.y,.822,.883,.009);
		ton+=vec3(.029,.031,.023)*entree*smoothstep(.16,.88,p.y);
		ton+=vec3(.014,.013,.011)*pow(max(.0,n.x*-1.),4.)*entree;
		ton+=vec3(.044,.045,.031)*pow(max(.0,n.y),3.7)*grain;
	}
	if(touche==43.){
		ton=couche*.31+mix(vec3(.004,.006,.003),vec3(.012,.012,.008),smoothstep(1.59,3.4,p.y));
	}
	if(touche==25. || touche==9. || touche==42. || touche==10.){
		vec3 journee=normalize(vec3(-.84,.37,-.29));
		vec3 gris=vec3(.72,.76,.669);
		float ecorce=1.-abs(n.y);
		float liseret=pow(1.-clamp(dot(n,r),.0,1.),2.88);
		float lobe=pow(max(.0,dot(n,normalize(journee+r))),14.);
		float bord=smoothstep(-.146,.741,n.y);
		float brillant=pow(max(.0,dot(n,normalize(journee+r))),67.);
		float vernis=pow(max(.0,dot(n,normalize(vec3(-.96,.21,-.218)))),5.);
		if(touche==25.){
			float pot=pan(p.x,1.016,1.99,.16)*pan(p.z,11.371,12.832,.085);
			float glacure=pow(max(.0,dot(n,normalize(vec3(-.821,.42,.287)))),6.);
			ton=mix(couche,vec3(dot(couche,vec3(.272,.625,.103))),.716)*(.196+.213*n.y);
			ton+=(.127+.974*pot)*gris*(.003+.065*bord+.016*liseret+.482*lobe+.114*brillant+.173*vernis+.247*glacure);
			ton+=vec3(.363,.397,.328)*(1.-pot)*pow(max(.0,dot(n,normalize(vec3(.44,.07,.87)))),11.);
			ton*=.582+.43*smoothstep(.051,.861,p.y);
			ton+=vec3(.022,.029,.028)*liseret*(.8+grain);
			ton*=.683+.36*grain+.341*poussiere((p.zy+.73*p.x)*1.477);
			ton*=1.-.613*step(.275,p.x)*(1.-pot);
			ton*=1.-.422*pot*pow(abs(n.z),2.);
			ton*=1.-.426*pot*pow(max(0.,-n.y),1.31);
			ton*=1.-.36*pow(max(.0,-n.y),3.);
		}else if(touche==10.){
			ton=couche*(.206+.453*bord+.221*lumiere)*(.511+.731*max(.0,-n.x));
			ton+=vec3(1.094,.786,.293)*(.169*lobe+.343*brillant+.014*liseret);
		}else{
			ton+=couche*.086+gris*(.061*bord+.023*liseret+.116*lobe+.127*brillant);
			ton*=1.-.232*ecorce;
		}
	}
	if(touche==21.){
		float bleu=smoothstep(.01,.08,couche.b-couche.r);
		float soie=pan(p.z,19.119,20.861,.037)*pan(p.y,2.144,3.137,.063);
		float dessous=soie*(1.-smoothstep(.021,.164,abs(n.x)));
		float pli=poussiere(p.xy*.438+p.z*.21);
		float papier=pan(p.z,10.81,15.821,.018)*(1.-smoothstep(.893,1.296,p.y));
		ton=couche*mix(vec3(.806,.782,.713),vec3(1.083,1.097,1.117),.43+.428*jour+.161*n.y);
		ton*=1.-.722*papier;
		ton*=mix(vec3(1.),vec3(.436,.312,.262),bleu);
		ton*=1.-.307*soie;
		ton+=vec3(.114,.129,.143)*(.168+.356*pli)*bleu;
		float drap=pan(p.x,1.58,3.764,.048)*pan(p.z,12.362,16.982,.077)*pan(p.y,2.207,4.022,.078);
		vec3 azur=mix(vec3(.018,.035,.065),vec3(.123,.204,.31),smoothstep(2.31,3.972,p.y));
		azur*=.769+.239*pli+.161*poussiere(p.zx*.295);
		ton=mix(ton,azur,drap*bleu*.86);
		ton*=1.-.151*(1.-smoothstep(.0,.79,abs(n.x)))*pan(p.z,17.29,20.61,.12);
		float soierie=pan(p.x,-2.131,-1.743,.093)*pan(p.y,1.641,2.137,.023)*pan(p.z,16.,20.294,.037);
		ton*=1.+soierie*(.441*pli-.146+.148*cos(8.13*p.z+19.*p.y)-.173*grain);
		ton+=soierie*vec3(.091,.136,.153)*smoothstep(.31,.88,pli);
		ton*=1.-.864*dessous;
		ton*=1.-.396*soie*(1.-dessous)*pow(.5+.5*cos(p.z*14.64+p.y*1.72),5.);
		ton+=vec3(.138,.053,.008)*smoothstep(.714,.914,poussiere(p.xy*.323+p.z*.099))*soie;
		ton*=1.-.281*soierie*pow(.5+.5*cos(17.224*p.z+8.77*p.y),3.7);
		ton=mix(ton,vec3(.824,.732,.741),soierie*smoothstep(18.958,19.314,p.z)*.177);
		ton*=.986-.103*(1.-smoothstep(.765,1.36,p.y));
		ton*=1.-.219*pan(p.z,11.103,16.185,.184)*pan(p.y,.617,1.64,.073);
		ton*=1.- .047*pan(p.z,17.711,20.411,.15)*pan(p.y,.719,2.041,.115);
		ton*=1.-.233*pan(p.z,11.214,16.739,.027)*smoothstep(.741,.889,abs(n.x))*(1.-bleu);
		ton+=vec3(.096,.027,.014)*pow(max(.0,-n.y),4.)*(.741-.682*bleu)*soie;
	}
	ton*=1.-.099*fin*(1.-aile)*(1.-sol);
	float filets=smoothstep(.494,.814,poussiere((p.xy+p.z*vec2(.441,.122))*.412));
	if(touche==20.){
		float empreinte=poussiere((p.xy+vec2(.41,.152)*p.z)*1.591);
		ton*=.792+.221*empreinte+.131*filets+.103*grain;
	}
	if(touche==2.){
		vec2 ruban=vec2(32.4*p.y,1.3*(p.z+p.x));
		float strie=pow(.5+.5*cos(ruban.x*2.71+.917*grain),9.);
		float tranche=entree*(1.-smoothstep(.1,.673,n.y));
		ton*=1.-.118*strie*tranche;
		ton*=1.-.647*tranche*pan(p.z,13.438,13.793,.018)*smoothstep(-.37,.761,n.z);
		ton*=1.-.405*tranche*pan(p.z,13.802,14.802,.39)*(1.-smoothstep(.859,1.027,p.y));
		float coutures=1.-smoothstep(.019,.087,abs(fract(p.z/.148)+.017*grain-.5));
		float debouture=pan(p.x,1.931,2.139,.083)*pan(p.z,10.473,15.83,.085)*pan(p.y,.018,.812,.021);
		ton*=1.-.481*debouture*coutures;
		ton+=vec3(.039,.032,.011)*abs(n.y);
		float chaine=pan(p.x,1.066,1.896,.034)*pan(p.z,13.928,14.823,.037)*pan(p.y,.132,.694,.02);
		ton+=vec3(.029,.031,.018)*chaine*sin(217.*p.y+1.512*grain);
		ton*=1.-.561*frais*(1.-smoothstep(.642,.941,p.y));
	}
	float vinaigre=pan(p.z,17.503,18.958,.116)*pan(p.x,.43,2.438,.122);
	ton*=1.-.67*vinaigre*(1.-sol)*pan(p.y,.056,1.869,.067);
	float noir=pan(p.x,-2.441,-1.733,.186)*pan(p.z,18.131,18.54,.044);
	if(touche==21.){
		ton+=vec3(.446,.461,.522)*noir*(1.-smoothstep(.514,.581,p.y));
		ton+=vec3(.091,.078,.042)*pan(p.z,11.67,12.879,.075)*pan(p.y,.758,1.441,.072);
	}
	float etain=pan(p.z,11.38,12.974,.035)*pan(p.x,1.102,1.866,.174);
	if (touche==25.) {
		float ventre=pow(max(.0,dot(n,normalize(vec3(-.919,.244,.268)))),8.);
		ton+=vec3(.186,.181,.166)*ventre*etain;
	}
	if (touche==2.) {
		float caisse=pan(p.z,13.139,13.881,.048)*pan(p.x,1.211,1.927,.036);
		float bord=smoothstep(.15,.83,-n.x);
		float trait=smoothstep(.641,.957,.5+.5*cos(p.y*37.77));
		ton*=mix(vec3(1.),mix(vec3(.44,.637,.417),vec3(1.369,1.376,1.079),bord)*(.669+.436*smoothstep(.72,1.45,p.y)+.169*trait),caisse);
		ton*=1.-.554*caisse*pow(.5+.5*cos(p.y*82.122),12.);
		float panneau=pan(p.z,11.24,15.872,.129)*pan(p.x,1.903,2.206,.026)*(1.-smoothstep(.69,.92,p.y));
		ton*=1.-.55*panneau*pow(.5+.5*sin(p.z*41.7),19.);
	}
	if (touche==43. || touche==9.) {
		ton+=vec3(.016,.017,.007)*pan(p.x,3.271,3.586,.097)*pan(p.z,9.43,10.624,.074)*pan(p.y,1.622,3.212,.061);
	}
	ton+=mix(vec3(.017,.011,.002),vec3(.022,.005,.021),smoothstep(1.601,2.536,p.y))*niche*(1.-step(42.5,touche));
	float angle=abs(dot(n,r));
	float retour=pan(p.z,9.18,16.784,.477)*pan(p.x,3.037,4.145,.098);
	ton*=1.-.87*(1.-smoothstep(.2,.621,angle))*retour*(1.-step(20.5,touche));
	ton*=1.-.553*pan(p.z,11.365,11.481,.024)*pan(p.x,3.379,3.836,.08);
	ton*=1.-.167*step(8.15,p.y);
	float loggia=pan(p.z,-.335,3.319,.182)*pan(p.x,1.433,4.629,.175)*pan(p.y,5.25,9.525,.212);
	ton+=vec3(.696,.784,.641)*loggia*(.327+.517*grain)*smoothstep(.026,.218,couche.g);
	ton+=vec3(.512,.473,.389)*pow(clamp(dot(n,normalize(vec3(.56,.71,.402))),.0,1.),13.)*step(8.43,p.y);
	ton*=1.-.311*pan(p.z,8.231,15.741,.49)*smoothstep(1.162,1.952,p.x)*(1.-smoothstep(.431,1.586,p.y))*(1.-smoothstep(.251,.598,angle));
	if(touche==20.) {
		float patine=pan(p.z,15.961,17.872,.028)*pan(p.x,2.369,5.816,.034)*(1.-feu);
		float grain_pierre=poussiere((p.xy+p.zy)*.44);
		ton*=1.+.612*(grain_pierre-.474)*patine;
		ton+=vec3(.099,.094,.047)*patine*pow(smoothstep(.519,.736,poussiere((p.xy+p.zy)*3.222)),4.)*grain_pierre;
		ton*=1.-.488*pan(p.z,11.278,11.462,.025)*pan(p.x,3.414,3.878,.052)*smoothstep(.17,.97,n.z*-1.);
	}
	float dome=pan(p.z,-9.6,-2.16,.27)*pan(p.x,-11.,-2.084,.166)*smoothstep(8.42,8.697,p.y);
	ton*=mix(vec3(1.),vec3(.299,.631,.752),dome*(1.-.525*pow(max(0.,dot(n,normalize(vec3(.561,.41,.69)))),6.)));
	ton=mix(ton,ton*vec3(1.131,.626,.341)+vec3(.021,.006,.003),soir);
	ALBEDO=distance_rue(ton,monde,oeil);
}
