shader_type spatial;
// Théâtre du premier plateau. Joints arrondis par le passage, patine de calcaire,
// ombre réelle des hauts gradins et des galeries latérales sur l'orchestre.
render_mode cull_disabled,unshaded,fog_disabled;
#include "res://plateau/peinture.gdshaderinc"

// Même module que bati_plan.degres. Toutes les valeurs radiales
// ci-dessous sont exprimées en fraction de ce module.
const float RANGS=14.;
const float DIVISION=2.;
const float BANC=12.18/RANGS;
const float MARCHE=BANC/DIVISION;
const float HAUTEUR=4.32/RANGS;

float ligne(float x, float ep) {
	float a = abs(fract(x+.5)-.5);
	float pas = max(.001,fwidth(x));
	return (1.-smoothstep(ep*.56,ep+.43*pas,a))*(1.-smoothstep(.41,1.08,pas));
}

vec3 paroi(vec3 p,vec3 n,vec3 mat) {
	vec2 uv = abs(n.x)>.71 ? p.zy : p.xy;
	if(abs(n.y)>.81)uv=p.xz;
	vec2 t = uv/vec2(.869,.437);
	t += vec2(.021,.016)*(poussiere(t*.562)-.5);
	float rang=floor(t.y);
	t.x+=mod(rang,2.)*.487+.029*rang;
	float mur=poussiere(floor(t)*.077);
	float mouche=poussiere(uv*.982);
	float v=max(ligne(t.x,.009),ligne(t.y,.017));
	mat*=.738+.395*mur+.143*mouche;
	mat*=1.-v*(.378+.378*mouche);
	mat+=vec3(.118,.107,.079)*ligne(t.y-.028,.021)*mouche;
	return mat;
}

void fragment() {
	vec3 monde=(INV_VIEW_MATRIX*vec4(VERTEX,1.)).xyz;
	vec3 oeil=CAMERA_POSITION_WORLD;
	vec3 p=position_locale;
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	if(dot(n,oeil-monde)<0.)n=-n;
	n.xz=mat2(vec2(.996802,.079915),vec2(-.079915,.996802))*n.xz;
	vec3 a=normalize(vec3(incidence.x,1.,incidence.y));
	float h=dot(n,a);
	float s=soleil_local(p,n);
	float v=smoothstep(-.179,.341,h)*s;
	float r=length(p.xz);
	float d=distance(oeil,monde);
	vec2 proj=p.xy+p.z*vec2(.491,.863);
	float tache=poussiere(proj*.119);
	float trou=poussiere(proj*.566+.113*tache);
	float chaux=poussiere(proj*2.347+.058*trou);
	float grain=tache*.354+trou*.452+chaux*.194;
	vec3 c=pinceau(COLOR.rgb,p,n,UV);
	if(touche==4.) c=paroi(p,n,c);
	if(touche==2.){
		float a1=poussiere(p.xz*vec2(2.46,.096)+.03*grain);
		float a2=poussiere(p.xz*vec2(9.34,.182)+a1*.071);
		c*=.577+.514*a1+.324*a2;
		c*=mix(vec3(1.,.959,.977),vec3(.997,1.044,1.017),smoothstep(.28,.65,tache));
	}
	float k=clamp(.27+.352*n.y+.161*h+.255*grain,.136,1.);
	vec3 ton=c*(vec3(.201,.193,.19)*(.479+.799*k)+vec3(.201,.192,.176)*v+vec3(.714,.758,.801)*max(0.,h)*s);
	float ruine = smoothstep(-1.3,-.74,p.z);
	if(p.z<-.76 && r>=8.824 && p.y<5.64){
		float polie=.169+.831*smoothstep(-.14,.91,n.y);
		float niveau=abs(fract(p.y/HAUTEUR+.5)-.5);
		float ass=fract((r-8.94+.012)/BANC);
		float intime=fract((r-8.94+.016)/MARCHE);
		float aval=1.-smoothstep(.08,.996,ass);
		float pied=1.-smoothstep(8.86,14.18,r);
		ton*=mix(vec3(.717,.731,.521),vec3(1.02,1.03,1.),polie);
		float giron=1.-smoothstep(.062,.134,niveau);
		float doux=mix(1.-smoothstep(.043,1.,intime),aval,giron);
		float jus=mix(.169,.891,doux)+.39*(grain-.5);
		float patine=smoothstep(.61,.978,ass);
		jus*=.692+.274*smoothstep(8.76,19.74,r);
		jus*=1.-.39*patine;
		ton*=mix(vec3(1.),vec3(.633,.81,.82),smoothstep(4.,12.,p.x)*.743);
		ton*=vec3(1.,1.029,.782)*jus;
		float passage=1.-smoothstep(.058,.121,abs(ass-.857));
		ton*=1.-.135*passage;
		ton+=vec3(.039,.032,.006)*pow(doux,4.)*max(n.y,0.);
		float loge=smoothstep(7.,11.,p.x)*smoothstep(-7.3,-1.3,p.z)*(1.-smoothstep(2.6,3.223,p.y));
		ton*=mix(vec3(1.),vec3(.714,.816,.692),loge);
		ton*=mix(vec3(1.),vec3(.793,.803,.714),smoothstep(14.,21.,r)*smoothstep(1.7,4.4,p.y));
		if(p.x>8.46 && p.z>-.323*p.x && p.y>2.669){
			ton=mix(ton,c*vec3(.35,.362,.28)*(.47+.683*grain)+vec3(.734,.721,.594)*max(n.y,0.)*s,.829);
		}
		ton*=1.-.37*(1.-aval)*pied*(1.-niveau);
		ton*=.961+.186*smoothstep(8.91,16.3,r);
	}
	if(p.y<.923 && r<8.93 && p.z<.09){
		float bord=smoothstep(6.32,9.12,r);
		ton*=vec3(.791,.874,.597)*(1.-.231*bord);
		ton*=1.-.214*(1.-smoothstep(.14,.46,abs(r-8.9)));
		if(touche==2.){
			ton*=1.-.647*ligne((p.x+7.41)*29./14.82,.021);
			ton=mix(ton,ton*vec3(.489,.64,.59),smoothstep(.63,.936,grain)*.743);
		}
		ton*=1.-.267*smoothstep(-1.498,-.548,p.z)*(1.-smoothstep(.086,.311,p.y));
	}
	float retour=pan(p.x,-1.34,1.34,.154)*pan(p.z,3.55,5.48,.174);
	ton*=1.-.743*retour*(1.-smoothstep(3.432,3.691,p.y));
	float assise=smoothstep(.62,2.127,p.y);
	ton*=mix(vec3(1.),mix(vec3(.71,.682,.649),vec3(1.),assise),ruine);
	if(touche==25.) ton=c*vec3(.941,.955,1.293);
	ton*=.726+.551*grain;
	float lointain=smoothstep(14.,42.,d);
	float voile=ruine*smoothstep(.96,6.51,p.y)*(.129+.079*lointain);
	vec3 azur=mix(vec3(.291,.197,.278),vec3(.701,.663,.911),smoothstep(.12,.62,h));
	ton=mix(ton,azur,voile);
	if(p.z>.085 && p.y>.719){
		float cote=pan(p.x,6.803,7.44,.038)*pan(p.z,.71,3.913,.24);
		cote+=pan(p.x,-8.746,-6.564,.126)*pan(p.z,.41,3.831,.206);
		float portail=pan(p.x,-1.149,1.255,.047)*pan(p.z,3.54,8.615,.21);
		ton*=mix(vec3(1.),vec3(.44,.451,.54),min(1.,cote));
		ton*=mix(vec3(1.),vec3(1.323,1.379,1.191),smoothstep(.12,.517,h));
		float loges=pan(p.x,-6.034,5.483,.72)*pan(p.z,1.704,4.031,.54);
		ton*=mix(vec3(1.),vec3(1.058,1.052,1.001),loges*(.468+.532*s));
		ton*=mix(vec3(1.),vec3(.715,.78,.825),cote);
		float aile=pan(p.x,6.822,15.46,.17)*pan(p.z,.738,5.338,.17);
		ton*=mix(vec3(1.),vec3(.806,.861,.934),aile);
		ton*=mix(vec3(1.),vec3(.233,.22,.316),portail*(1.-smoothstep(2.84,3.146,p.y)));
	}
	if(p.z>5.28 && p.z<8.631 && p.y<3.19 && abs(p.x-1.195)<4.616)ton*=.14;
	if(p.z>-.92 && p.z<5.4 && p.y<2.755 && abs(p.x-10.731)<.864)ton*=.471;
	if(p.y>5.54 && r>20.663){
		float sommet=smoothstep(.761,.985,n.y);
		float veinure=poussiere(proj*1.155);
		float lichen=smoothstep(.572,.84,grain+.147*(veinure-.5));
		ton*=mix(vec3(.806,.803,.684),vec3(1.357,1.368,.903),sommet);
		ton*=1.-.602*lichen;
		ton*=.792+.394*veinure;
	}
	// En haut du dernier rang l'ombre des colonnes se prolonge sur le chemin.
	if(p.y>5.54 && r>20.663 && n.y<.71){
		ton*=vec3(.864,.966,.817);
	}
	if(p.y>.12 && p.y<.781 && p.z<-.43 && abs(p.x)<9.62){
		float bordure=pan(p.x,-1.03,1.03,.04);
		ton=mix(ton,vec3(.564,.47,.273)*(.744+.471*grain),.243+.32*bordure);
	}
	// Le ciel froid se réfléchit sous les tablettes. Les deux loges restent baignées d'ocre.
	if(p.y>1.91 && p.z>-.72){
		float axe=pan(p.x,-5.64,4.83,1.133)*pan(p.z,1.667,3.626,.31);
		float pan_gauche=pan(p.x,6.53,7.37,.114)*pan(p.z,.581,3.984,.168);
		ton*=mix(vec3(1.),vec3(.643,.657,.756),pan_gauche);
		ton+=vec3(.084,.083,.162)*pan_gauche*smoothstep(2.31,5.63,p.y);
		float haut=smoothstep(3.683,4.04,p.y);
		ton+=vec3(.061,.053,.029)*haut*axe*(.811+.342*grain);
	}
	// Pied assombri de chaque dalle et reprise de taille au milieu du gradin.
	if(r>8.906 && r<21.094 && p.z<-.87 && p.y<4.326){
		float pas=BANC;
		float strie=ligne((r-8.94)/pas-.512,.009);
		float chant=mix(.63,1.052,smoothstep(.058,.476,abs(fract((r-8.94)/pas+.02)-.5)));
		float secteur=1.-smoothstep(.907,1.226,abs(atan(p.x,-p.z)));
		ton*=mix(vec3(1.),vec3(.864,.903,.865)*(.516+.617*chant-.216*strie),secteur);
		float nez=ligne((r-8.94)/pas-.03,.031);
		ton+=vec3(.071,.061,.025)*nez*secteur;
	}
	if(p.x>8.943 && p.z>-.226*p.x && p.y>.061){
		float patine=pan(p.x,9.02,13.775,.623)*pan(p.z,-3.,.07,.1);
		ton=mix(ton,vec3(.101,.102,.069)+ton*vec3(.861,.831,.78),.687*patine);
		float arc=pan(p.x,9.983,11.46,.21)*pan(p.z,-.92,.17,.23);
		ton*=1.-.625*arc*(1.-smoothstep(2.209,2.638,p.y));
	}
	float ombre=pan(p.x,-1.148,1.335,.02)*pan(p.z,3.612,4.234,.168)*(1.-smoothstep(2.726,3.08,p.y));
	ton=mix(ton,c*vec3(.593,.497,.376),ombre*smoothstep(.676,.85,abs(p.x-.093)));
	ton*=1.-.12*pan(p.x,6.743,6.918,.037)*smoothstep(1.71,2.938,p.z);
	if(p.y<.074 && r<8.93 && p.z<0.){
		float creux=1.-smoothstep(.074,.529,abs(r-8.077));
		ton*=vec3(.913,.978,.909)*(1.-creux*.097);
		ton+=vec3(.058,.037,.018)*smoothstep(.729,.873,grain);
	}
	float cimes=smoothstep(.92,3.867,p.y);
	ton+=vec3(.081,.058,.063)*ruine*cimes*pan(p.x,-6.18,5.63,.357)*(1.-smoothstep(3.815,4.223,p.z));
	ton+=vec3(.068,.056,.031)*pan(p.z,-1.14,-.111,.201)*pan(p.y,.661,.781,.07)*pan(p.x,-9.6,9.6,.234);
	float couchant = smoothstep(-12.,5.,p.z);
	// La tranche des gradins est à l'ombre entre deux allées.
	// Continuité des cinq volées lorsque le joueur remonte les rangées.
	if(p.z<-.68 && r>8.906 && r<21.11 && p.y<4.326) {
		float angle=degrees(atan(p.x,-p.z));
		float cote=min(abs(angle+46.884),abs(angle+80.412));
		cote=min(cote,min(abs(angle-50.367),abs(angle-69.41)));
		float pente=min(cote,abs(angle-8.147));
		float marche=1.-smoothstep(4.23,4.59,pente);
		float surface_horizontale=smoothstep(.147,.76,n.y);
		float bord=smoothstep(.036,.743,fract((r-8.94+.006)/BANC));
		float noir=1.-smoothstep(4.59,6.41,pente);
		ton*=1.-.409*marche-.462*(1.-surface_horizontale)*noir;
		ton*=mix(vec3(1.),vec3(.768,.797,.661),smoothstep(.4,4.,-p.x));
		ton*=mix(vec3(1.),vec3(.811,.828,.72),pan(p.x,-2.61,3.54,2.4));
		ton+=vec3(.007,.009,.022)*marche;
		ton+=vec3(.066,.065,.044)*surface_horizontale*(1.-marche)*(1.-bord);
		ton+=vec3(.037,.038,.007)*surface_horizontale*(1.-marche)*smoothstep(.107,.537,grain);
	}
	// Percements et embrasures des tours latérales.
	if(p.z>1.31 && p.z<4.114 && p.y>1.07 && abs(p.x)<6.27) {
		float creux=pan(p.y,1.173,3.719,.127);
		float jour=smoothstep(.37,.86,n.y);
		float fond=pan(p.x,-5.27,-2.62,.321)+pan(p.x,1.813,4.306,.321);
		float arcade=pan(p.z,2.781,3.68,.176);
		ton*=1.-.392*creux*fond*arcade;
		ton+=vec3(.083,.097,.083)*creux*fond*(.336+.783*grain);
		if(touche==25.) ton=mix(ton,vec3(.019,.017,.041),.883);
		float mur=pan(p.z,3.616,3.821,.007);
		ton=mix(ton,c*vec3(.753,.676,.544),mur*pan(p.y,.92,3.114,.149)*pan(abs(p.x),.904,1.32,.014));
		ton*=1.-.122*creux*(1.-jour)*smoothstep(.913,1.497,abs(p.x));
	}
	// La loge et le palier prolongent les assises de l'anneau.
	if(p.x>6.427 && p.z<1.726){
		float haut_degre=pan(p.z,-9.491,1.738,1.847)*smoothstep(1.506,2.919,p.y);
		float bord_haut=pan(p.x,9.047,20.84,.646)*haut_degre;
		float expose=smoothstep(.017,.84,n.y);
		vec3 pierre=vec3(.158,.157,.083)*(.623+.886*grain);
		pierre+=vec3(.069,.084,.099)*smoothstep(3.,4.517,p.y);
		pierre+=vec3(.558,.604,.438)*expose;
		ton=mix(ton,pierre,bord_haut*.813);
		float sous_voute=pan(p.x,9.011,12.493,.19)*pan(p.z,-1.011,.053,.08)*pan(p.y,.619,3.158,.23);
		float bord_baie=smoothstep(.602,.728,abs(p.x-10.731));
		ton=mix(ton,vec3(.171,.158,.096)*(.619+.81*grain),sous_voute*bord_baie*.819);
	}
	if(p.z>.003 && p.y>.85 && p.y<5.189 && p.x< -7.413){
		ton+=vec3(.133,.087,.033)*pan(p.x,-15.575,-8.613,.309)*pan(p.z,.037,.136,.152);
		ton=mix(ton,ton*vec3(.88,.943,1.131)+vec3(.094,.058,.049),pan(p.x,-8.11,-7.16,.532));
	}
	float tableau=pan(p.z,3.474,4.089,.014)*pan(p.y,.758,3.156,.027);
	float chanfrein=pan(abs(p.x-.044),.826,1.203,.049);
	ton=mix(ton,c*vec3(.887,.83,.688)*(.814+.379*grain),tableau*chanfrein*.956);
	float entree=pan(p.y,.721,2.927,.143)*pan(p.z,4.074,8.52,.11);
	ton=mix(ton,vec3(.027,.024,.044)+ton*.231,entree*pan(p.x,-.835,.924,.17));
	float loge_haute=pan(p.x,-5.601,4.653,.123)*pan(p.z,2.07,3.143,.047);
	ton+=vec3(.023,.026,.008)*loge_haute*smoothstep(3.616,3.94,p.y);
	float gradin_haut=pan(p.x,9.174,18.447,.633)*pan(p.z,-7.828,.173,.147);
	float usure=pan(p.x,8.666,18.347,2.734)*pan(p.z,-9.438,1.3,1.331)*smoothstep(2.37,3.717,p.y);
	ton*=1.-.208*usure*(1.-smoothstep(.203,.74,grain));
	// Le dernier rayon passe au-dessus du seuil du vomitoire. La patine
	// occupe ses joues, la tranche supérieure reste claire.
	float rive=pan(p.x,9.183,19.483,.873)*pan(p.z,-3.212,1.752,.717)*smoothstep(2.387,3.396,p.y);
	ton+=vec3(.113,.122,.069)*rive*(.724+.531*grain);
	float ouest=pan(p.x,5.118,13.037,.634)*pan(p.z,-14.056,-5.482,1.778);
	ton*=1.-.183*ouest;
	float lumiere_loge=pan(p.y,1.263,3.546,.197)*pan(p.z,2.218,3.692,.342)*loge_haute;
	ton+=vec3(.041,.059,.028)*lumiere_loge*smoothstep(.04,.62,n.x+.34);
	float voile_voute=pan(p.x,-2.496,1.92,.133)*pan(p.z,2.01,2.437,.039)*pan(p.y,.783,1.044,.034);
	ton+=vec3(.014,.027,.02)*voile_voute;
	ton*=1.-.318*(1.-smoothstep(.0,.54,n.y))*gradin_haut;
	float carrelage=pan(p.y,-.087,.176,.261)*pan(p.z,-8.734,-.94,.178);
	ton*=1.-.049*carrelage;
	// Intrados de la loge latérale. La découpe de sa joue gauche est
	// visible sur plusieurs mètres avant que le mur de fond apparaisse.
	float tunnel=pan(p.x,9.999,11.464,.028)*pan(p.z,-.851,5.221,.037)*(1.-smoothstep(2.36,2.671,p.y));
	ton=mix(ton,vec3(.014,.019,.016)+ton*.076,tunnel);
	float jupe=pan(p.x,9.971,11.514,.067)*pan(p.z,-1.157,-.845,.021)*pan(p.y,2.027,2.72,.174);
	ton*=1.-.437*jupe;
	float socle=pan(abs(p.x),1.027,3.184,.011)*pan(p.z,2.21,3.637,.148)*pan(p.y,.76,1.087,.018);
	ton*=mix(vec3(1.),vec3(.449,.629,.596),socle*(1.-smoothstep(.58,.93,n.y)));
	float rade=pan(p.z,-.671,2.71,1.092)*pan(p.x,-9.613,9.631,.374)*pan(p.y,.679,.845,.074);
	ton*=mix(vec3(1.),vec3(.842,.943,.878),rade);
	ton+=vec3(.016,.017,.013)*lointain;
	ton=mix(ton,ton*vec3(.26,.122,.095)*(.546+.541*couchant)+vec3(.004,.006,.013),soir);
	ALBEDO=distance_rue(ton,monde,oeil);
}
