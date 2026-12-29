shader_type spatial;
// Pierre blanche, brique, verrière et bosquets de l'allée orientale.
render_mode cull_disabled, unshaded, fog_disabled;
#include "res://plateau/peinture.gdshaderinc"

float ligne(float t,float ep,float l){
	float f=abs(fract(t+.5)-.5);
	return 1.-smoothstep(ep*.42,ep+max(.012,l*.53),f);
}

vec3 paroi(vec3 p, vec3 n,vec3 couleur, float d){
	vec2 axe=abs(n.x)>.7?p.zy:p.xy;
	vec2 uv=axe/(touche==24.?vec2(.787,.352):vec2(.818,.421));
	uv+=vec2(.012,.009)*poussiere(axe*.967);
	vec2 g=fwidth(uv);
	uv.x+=.5*mod(floor(uv.y),2.);
	float j=max(ligne(uv.x,.017,g.x),ligne(uv.y,.034,g.y));
	j*=1.-smoothstep(.41,1.3,max(g.x,g.y));
	float pierre=poussiere((floor(uv)+.442)*.183);
	couleur*=.813+.378*pierre;
	couleur=mix(couleur,vec3(.587,.466,.281),touche==24.?.463*j:0.);
	couleur*=1.-(touche==24.?.188:.328)*j;
	float ecailles=poussiere(axe*.096+vec2(.041,.0)*poussiere(axe*.493));
	couleur*=.841+.296*ecailles;
	return couleur;
}

vec3 feuilles(vec3 p, vec3 n,vec3 t, float s,float h){
	float a=abs(p.x);
	vec2 uv=vec2(p.x+p.z*.739,p.y+p.z*.463);
	float b=poussiere(uv*.354);
	float e=poussiere(uv*1.63+.098*b);
	float l=poussiere(uv*4.77-.054*e);
	float touffe=pan(a,3.05,4.377,.189);
	float couronne=pan(a,10.865,16.198,.271)*pan(p.z,50.482,52.364,.216);
	float feuille=.48*e+.21*l+.31*b;
	float tranche=smoothstep(.441,.884,feuille+.071*n.y+.118*n.z);
	float cime=smoothstep(3.,16.,p.y)+.24*b;
	float abri=smoothstep(.087,.874,p.y+touffe*.361);
	float bord=smoothstep(.243,.677,abs(n.x));
	float eclat=.13+.923*s+.414*tranche+smoothstep(.216,.948,h)*.184;
	eclat*=.114+.886*abri;
	vec3 ton=t*eclat*(.308+.59*cime+.187*b);
	ton*=.576+.428*e+.63*l;
	ton+=vec3(.009,.044,.032)*abri*(1.-s);
	ton+=vec3(.063,.089,.009)*tranche*smoothstep(.28,.692,feuille);
	ton+=vec3(.093,.14,.012)*tranche*cime;
	ton+=vec3(.053,.081,.017)*cime*s;
	ton*=1.-.387*(1.-smoothstep(3.21,6.176,p.y))*(1.-couronne)*(1.-touffe);
	ton*=1.-.394*smoothstep(15.,29.,a);
	float fond=pan(a,10.,44.,.78)*smoothstep(4.,16.,p.z)*(1.-smoothstep(46.119,49.57,p.z));
	ton*=1.-fond*(.763-.514*smoothstep(5.77,14.517,p.y)*tranche);
	ton*=1.-.34*(1.-touffe)*(1.-smoothstep(.243,.821,feuille));
	ton*=1.-.23*couronne;
	ton+=vec3(.004,.01,.004)*smoothstep(14.,21.,a);
	ton*=mix(vec3(1.),vec3(.537,.879,.986),couronne);
	ton+=vec3(.031,.067,.017)*touffe*tranche;
	ton+=vec3(.062,.127,.013)*couronne*tranche*(.401+bord);
	return ton;
}

void fragment() {
	vec3 p=position_locale;
	vec3 oeil=CAMERA_POSITION_WORLD;
	vec3 monde=(INV_VIEW_MATRIX*vec4(VERTEX,1.)).xyz;
	vec3 r=normalize(oeil-monde);
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	if(dot(n,r)<0.)n=-n;
	vec3 a=normalize(vec3(incidence.x,1.,incidence.y));
	float d=distance(oeil,monde);
	float h=dot(n,a);
	float s=soleil_local(p,n)*smoothstep(-.033,.37,h);
	vec3 teinte=pinceau(COLOR.rgb,p,n,UV);
	vec3 ton;
	float x=abs(p.x);
	float chaleur=.43+.327*max(h,.0)+.125*n.z;
	float jour=poussiere(p.xy*.129+vec2(.792,.863)*p.z);
	float grain=poussiere(p.xy*.836+vec2(.781,.144)*p.z);
	float contact=1.-.63*(1.-smoothstep(-.061,.526,p.y));
	float cote=pan(p.z,21.21,23.91,.121);
	if(touche==46. || touche==0.){
		// Feuillage périphérique porté par les rameaux, masses ajourées en retrait.
		// Le grain reste attaché à l'espace, même pendant un déplacement de tête.
		vec2 peau=vec2(.831*p.x+.715*p.z,.367*p.z-p.y-.227*p.x);
		float tache=poussiere(peau*.571);
		float paquet=poussiere(peau*.232+vec2(.028,.071)*tache);
		float brins=poussiere(vec2(p.z-.391*p.x,p.y-.216*p.z)*2.399);
		float feuilles_fines=.391*tache+.348*paquet+.261*brins;
		float ajour=.396+.041*abs(n.y)+.066*(1.-abs(dot(n,r)));
		ajour+=.053*smoothstep(7.,10.4,p.y);
		if(touche==0. && feuilles_fines<ajour)discard;
		ton=feuilles(p,n,COLOR.rgb,s,h);
		float elance=pan(x,10.664,16.494,.09)*pan(p.z,50.482,52.364,.216);
		float haie=(1.-smoothstep(.15,.359,p.y))*pan(p.z,57.756,66.18,.306)*pan(x,3.456,11.012,.351);
		float massif=max(elance,haie);
		float lumineuse=smoothstep(.552,.728,.41*tache+.29*brins+.21*paquet+.122*dot(n,a)+.242*s);
		float clairiere=smoothstep(2.478,10.728,p.y);
		ton*=mix(vec3(1.),vec3(.224,.348,.377),(1.-massif)*step(7.,x)*(.35+.56*(1.-lumineuse)));
		ton*=.614+.705*smoothstep(.254,.791,paquet+.1*(brins-.418));
		ton+=vec3(.391,.486,.109)*lumineuse*lumineuse*(.103+.896*clairiere)*(.219+.819*paquet);
		ton+=vec3(.079,.172,.037)*smoothstep(.433,.777,brins)*clairiere;
		ton+=vec3(.015,.039,.005)*(1.-lumineuse);
		ton+=vec3(.018,.012,.007)*elance;
		ton*=mix(vec3(1.),vec3(.916,.797,.716),haie);
		ton+=vec3(.116,.17,.041)*smoothstep(.471,.717,brins)*massif;
		ton+=vec3(.031,.119,.021)*s*(.553+.773*paquet)*pan(p.z,50.,52.5,.381)*elance;
		ton*=1.-.531*smoothstep(4.,4.7,x)*(1.-elance)*(1.-s)*(1.-haie);
		float dent=poussiere(peau*1.854);
		ton*=mix(vec3(1.),vec3(.39,.614,.549)*(.764-.431*n.x+.341*dent),elance);
		ton*=.816+.372*brins;
		float haut=smoothstep(3.887,9.832,p.y);
		float vernis=smoothstep(.417,.676,.231*tache+.415*paquet+.321*brins+.296*max(0.,n.y)+.076*jour);
		ton+=vec3(.126,.226,.018)*vernis*vernis*haut*max(.184,.962-n.x*.319)*(.279+.659*s);
		ton+=vec3(.096,.076,.013)*s*smoothstep(.433,.787,paquet)*haut;
		ton+=vec3(.056,.076,.021)*haie;
		ton*=mix(vec3(1.),vec3(.92,.916,.973),haut);
		float gerbe=pan(p.z,36.47,62.551,.231)*smoothstep(8.191,11.132,x)*(1.-elance);
		float trouee=smoothstep(.376,.731,.356*brins+.242*tache+.391*paquet+.149*n.y);
		float flanc=smoothstep(-.096,.719,dot(n,normalize(vec3(-.72,.526,.419))));
		ton*=1.-.493*gerbe*(1.-trouee);
		ton+=vec3(.302,.459,.093)*trouee*flanc*gerbe*smoothstep(3.721,10.251,p.y);
		ton*=mix(vec3(1.),vec3(.471,.674,.563)*(.631+.717*flanc),elance);
		ton+=vec3(.268,.379,.113)*trouee*flanc*flanc*elance;
		float caresse=pow(max(0.,dot(n,normalize(vec3(-.731,.171,.524)))),1.91);
		vec3 frond=vec3(.029,.049,.012)*(.431+paquet+.872*trouee);
		frond+=vec3(.237,.366,.054)*caresse*(.524+.711*trouee);
		frond+=vec3(.194,.278,.043)*pow(trouee,2.4)*(.119+.641*caresse);
		ton=mix(ton,frond,elance*.779);
		ton*=1.-.374*elance*(1.-smoothstep(.172,.883,p.y));
		ton+=vec3(.111,.162,.076)*smoothstep(.271,.691,brins)*elance*flanc;
		ton*=mix(vec3(1.),vec3(.657,.729,.967),elance);
		float verger=(1.-elance)*smoothstep(12.,17.,x)*pan(p.z,12.,58.,4.);
		ton*=1.-.26*verger*(1.-.834*trouee);
		ton*=1.-.18*verger*(1.-smoothstep(5.,15.,p.y));
	}else if(touche==29. || touche==47.){
		vec2 uv=p.xz*vec2(.117,.139);
		float b=poussiere(uv+.036*grain);
		float t=poussiere(uv*7.61+vec2(.066*b,.024*grain));
		ton=vec3(.217,.328,.085)*(.539+.489*s)*(.631+.17*jour+.456*b+.19*t);
		if(touche==47.)ton=teinte*(.614+1.141*s);
		ton*=.512+.488*smoothstep(3.767,4.948,x);
	}else{
		if(touche==4. || touche==24.)teinte=paroi(p,n,teinte,d);
		vec3 bain=vec3(.184,.212,.172)+vec3(.144,.144,.123)*max(.036,n.z);
		vec3 direct=vec3(1.03,1.02,.918)*chaleur*s;
		float reflet=pow(1.-clamp(abs(dot(n,r)),.0,1.),2.);
		float rose=1.-smoothstep(6.125,6.894,length(vec2(p.x,p.y-25.374)));
		rose=max(rose,1.-smoothstep(3.101,3.376,length(vec2(x-14.405,p.y-15.768))));
		float ombre=pan(x,7.372,8.086,.951)+pan(x,10.217,10.898,.411);
		float niche=pan(x,.0,5.521,.392)*pan(p.y,.239,12.88,.542);
		ton=teinte*(bain+direct)*contact;
		ton*=1.-.38*ombre*cote*(1.-step(22.921,p.z));
		ton*=1.-.277*niche*cote;
		ton*=1.-.172*(1.-smoothstep(3.289,11.741,p.y))*cote;
		if(touche==25.){
			ton=teinte*(.615+.28*s+.184*jour)+vec3(.016,.03,.021)*grain;
			ton+=vec3(.027,.043,.039)*reflet;
			ton*=1.-.529*smoothstep(23.35,47.432,x);
		}
		if(touche==1.) {
			float tuile=fract(p.y*3.86+sin(p.z*18.47)*.073);
			ton*=.791+.371*tuile;
		}
		if(touche==5.)ton*=.257+.513*grain;
		if(touche==9. || touche==23.)ton+=vec3(.429,.296,.043)*s*pow(max(0.,dot(n,a)),5.);
		if(touche==2.){
			ton*=.684+.271*grain;
			ton*=mix(vec3(1.),vec3(.652,.671,.656),smoothstep(4.93,6.902,p.y));
			ton+=vec3(.028,.021,.005)*smoothstep(.421,.992,jour);
		}
		if(touche==20.)ton+=vec3(.052,.049,.036)*max(.0,n.z);
		ton*=1.-.087*cote*rose;
		ton*=mix(vec3(1.),vec3(.659,.69,.604),cote);
		ton*=mix(vec3(1.),vec3(.812,.819,.72),step(21.86,x)*step(9.,p.y));
		float profondeur=step(21.3,p.z)*max(1.-smoothstep(.1,.92,abs(length(vec2(p.x,p.y-25.374))-6.522)),1.-smoothstep(.066,.36,abs(length(vec2(x-14.405,p.y-15.768))-3.272)));
		ton*=1.-.717*profondeur*step(p.z,mix(22.417,21.746,smoothstep(8.,11.,x)));
		ton+=vec3(.114,.129,.114)*profondeur*step(mix(22.658,21.9,smoothstep(8.,11.,x)),p.z);
		ton+=vec3(.074,.097,.083)*step(21.33,p.z)*smoothstep(27.994,33.829,p.y)*step(.32,COLOR.r);
		ton+=vec3(.034,.009,.006)*pan(p.x,-2.523,2.532,.197)*cote*pan(p.y,6.422,11.601,.631);
		ton*=mix(vec3(1.),vec3(.952,.719,.693),pan(x,0.,2.783,.36)*pan(p.y,1.019,8.231,.352)*cote);
		if(touche==2.){
			float lambris=cote*(pan(x,.0,2.67,.02)+pan(x,13.4,16.58,.017));
			float v=abs(n.z);
			ton*=mix(vec3(1.),vec3(1.002,.931,.819),lambris);
			ton*=1.-.625*lambris*(1.-v);
			ton+=vec3(.041,.022,.009)*lambris*step(.278,COLOR.r);
			ton*=1.-.463*lambris*step(.217,COLOR.r)*(1.-step(.306,COLOR.r));
			ton+=vec3(.067,.029,.012)*lambris*pan(p.y,6.941,11.311,.312);
			ton*=1.-.45*lambris*pan(p.y,6.513,6.846,.086);
			ton*=1.-.356*lambris*step(.106,COLOR.r)*(1.-step(.223,COLOR.r));
		}
		ton*=1.-.321*cote*pan(x,7.199,7.821,.612);
		ton*=1.-.325*cote*pan(x,10.361,10.954,.359);
		ton*=1.-.376*cote*pan(x,18.998,19.394,.761);
		ton*=1.-.487*cote*pan(x,.0,2.994,.242)*pan(p.y,5.5,12.732,.742);
		ton*=1.-.331*cote*pan(x,13.542,16.75,.338)*pan(p.y,3.261,7.664,.63);
		ton+=vec3(.026,.036,.011)*cote*pan(p.y,1.,4.914,.397);
		if(touche==24.)ton*=vec3(.941,1.083,1.144);
		if(touche==2.)ton*=vec3(1.023,1.163,1.232);
		float decor=cote*rose;
		ton=mix(ton,ton*vec3(1.214,1.16,1.31)+vec3(.067,.069,.061),decor);
		ton+=vec3(.016,.016,.007)*decor*(1.-step(.42,COLOR.r));
		ton+=vec3(.016,.006,.003)*pan(p.y,10.,27.04,.552)*cote;
		ton*=1.-.384*cote*pan(p.y,28.432,32.037,.603)*(1.-smoothstep(.086,.862,abs(length(vec2(p.x,p.y-25.374))-6.132)))*step(.928-COLOR.r,0.);
		ton*=1.-.39*decor*(1.-smoothstep(.011,.026,COLOR.g-.093))*step(11.,x);
		ton+=vec3(.014,.013,.003)*pan(x,.0,2.733,.41)*cote*pan(p.y,8.118,11.132,.432);
		ton*=.944+.144*jour;
		if(touche==2.) {
			float nef=pan(x,.0,2.669,.04)*pan(p.z,22.335,22.639,.026);
			float bas_cote=pan(x,13.43,16.584,.04)*pan(p.z,21.572,21.834,.022);
			float fond_porte=poussiere(vec2(p.x*1.776+.027*grain,p.y*.124));
			ton*=1.-.32*max(nef,bas_cote)*smoothstep(6.414,8.929,p.y);
			ton*=mix(vec3(1.),vec3(.73,.841,.946)*(.851+.413*fond_porte),max(nef,bas_cote));
			ton*=1.-.441*nef*(1.-smoothstep(22.509,22.543,p.z));
			ton+=vec3(.091,.076,.056)*nef*pan(p.z,22.538,22.542,.0007)*(.341+.677*grain);
		}
		float feuillure=pan(x,.0,2.674,.023)*pan(p.z,22.341,22.632,.023);
		if(touche==2.){
			float veinure=poussiere(vec2(.172*p.x,1.355*p.y)+grain*.021);
			float retour=clamp(dot(n,normalize(vec3(.419,.593,.719))),0.,1.);
			float placage=smoothstep(.531,.792,veinure)*grain;
			float fond_haut=smoothstep(6.54,8.48,p.y);
			ton+=vec3(.111,.074,.032)*feuillure*(.284+.674*retour)*(.741+.397*jour+.271*placage);
			ton*=1.-.638*feuillure*fond_haut*smoothstep(8.168,13.218,p.y);
			ton*=1.-.496*feuillure*pan(p.z,22.488,22.508,.003);
			ton+=vec3(.03,.024,.021)*feuillure*(1.-fond_haut)*pan(p.z,22.537,22.541,.001);
			ton*=1.-.462*feuillure*pan(p.y,6.572,7.144,.074);
		}
		float vantaux=pan(x,13.418,16.58,.037)*pan(p.z,21.547,21.841,.018);
		float guichet=pan(x,13.859,14.716,.029)*pan(p.y,3.168,3.759,.021);
		ton*=1.-.861*guichet*vantaux;
		float passejour=exp(-pow(abs((p.y-2.731)*.993),2.));
		ton*=1.-vantaux*(.274+.247*smoothstep(3.,4.,p.y));
		ton+=vec3(.109,.092,.049)*vantaux*pan(p.y,.426,4.093,.052)*(1.-guichet)*(.258+.164*grain+.916*passejour);
		ton*=1.-.461*vantaux*pan(p.z,21.749,21.765,.002);
		ton*=1.-.351*vantaux*pan(p.z,21.743,21.753,.002)*pan(p.y,2.489,2.63,.023);
		float noeud=length(vec2(p.x,p.y-25.374));
		ton*=1.-.431*pan(noeud,6.169,7.125,.318)*pan(p.z,22.28,23.088,.057);
		if(touche==25.) ton*=mix(vec3(1.),vec3(.472,.528,.603),cote*rose);
		ton+=vec3(.411,.415,.369)*pan(noeud,.0,.686,.181)*pan(p.z,22.291,23.233,.073);
		ton+=vec3(.027,.026,.008)*smoothstep(12.,37.,p.y);
	}
	ton=mix(ton,ton*vec3(1.2,.612,.379)+vec3(.016,.01,.021),soir);
	ALBEDO=distance_rue(ton,monde,oeil);
}
