shader_type spatial;
// Théâtre du premier plateau. Joints arrondis par le passage, patine de calcaire,
// ombre réelle des hauts gradins et des galeries latérales sur l'orchestre.
render_mode cull_disabled,unshaded,fog_disabled;
#include "res://plateau/peinture.gdshaderinc"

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
		float niveau=abs(fract(p.y/.48+.5)-.5);
		float ass=mod(r-8.94+.015,12.18/9.);
		float intime=mod(r-8.94+.013,12.18/27.);
		float aval=1.-smoothstep(.12,1.366,ass);
		float pied=1.-smoothstep(8.86,14.18,r);
		ton*=mix(vec3(.717,.731,.521),vec3(1.02,1.03,1.),polie);
		float giron=1.-smoothstep(.062,.134,niveau);
		float doux=mix(1.-smoothstep(.027,.464,intime),aval,giron);
		float jus=mix(.169,.891,doux)+.39*(grain-.5);
		float patine=smoothstep(.761,1.32,ass);
		jus*=.692+.274*smoothstep(8.76,19.74,r);
		jus*=1.-.39*patine;
		ton*=mix(vec3(1.),vec3(.633,.81,.82),smoothstep(4.,12.,p.x)*.743);
		ton*=vec3(1.,1.029,.782)*jus;
		float passage=1.-smoothstep(.059,.193,abs(ass-1.153));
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
	float voile=ruine*smoothstep(.96,6.51,p.y)*(.24+.197*lointain);
	vec3 azur=mix(vec3(.291,.197,.278),vec3(.701,.663,.911),smoothstep(.12,.62,h));
	ton=mix(ton,azur,voile);
	if(p.z>.085 && p.y>.719){
		float cote=pan(p.x,6.803,7.44,.038)*pan(p.z,.71,3.913,.24);
		cote+=pan(p.x,-8.746,-6.564,.126)*pan(p.z,.41,3.831,.206);
		float portail=pan(p.x,-1.149,1.255,.047)*pan(p.z,3.54,8.615,.21);
		ton*=mix(vec3(1.),vec3(.44,.451,.54),min(1.,cote));
		ton*=mix(vec3(1.),vec3(1.323,1.379,1.191),smoothstep(.12,.517,h));
		float loges=pan(p.x,-6.034,5.483,.72)*pan(p.z,1.704,4.031,.54);
		ton*=mix(vec3(1.),vec3(1.243,1.262,1.094),loges*(.468+.532*s));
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
		ton+=vec3(.21,.196,.146)*haut*axe*(.811+.342*grain);
	}
	// Pied assombri de chaque dalle et reprise de taille au milieu du gradin.
	if(r>8.906 && r<21.094 && p.z<-.87 && p.y<4.326){
		float pas=12.18/9.;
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
	ton+=vec3(.141,.12,.086)*pan(p.z,-1.14,-.111,.201)*pan(p.y,.661,.781,.07)*pan(p.x,-9.6,9.6,.234);
	float couchant = smoothstep(-12.,5.,p.z);
	ton+=vec3(.016,.017,.013)*lointain;
	ton=mix(ton,ton*vec3(.26,.122,.095)*(.546+.541*couchant)+vec3(.004,.006,.013),soir);
	ALBEDO=distance_rue(ton,monde,oeil);
}
