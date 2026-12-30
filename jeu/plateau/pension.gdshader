shader_type spatial;
// Intérieur de l'aile orientale, de la grande salle aux boiseries du salon.
render_mode cull_disabled, unshaded, fog_disabled;
#include "res://plateau/peinture.gdshaderinc"

float savonnette(float t, float l){
	float u=abs(fract(t+.5)-.5);
	return 1.-smoothstep(l*.48,l*1.193,u);
}

float encadrement(vec3 p){
	float axe=p.x+p.z*.411;
	float vitrage=pan(axe,5.325,7.976,.247)+pan(axe,9.256,11.86,.332)
		+pan(axe,13.188,15.762,.291)+pan(axe,17.093,19.667,.35);
	float entrant=pan(p.y+.753*p.z,.762,4.039,.327);
	float meneau=.84+.16*smoothstep(.011,.142,abs(fract(axe/.876)-.5));
	return vitrage*entrant*meneau;
}

vec3 fil_du_bois(vec3 p, vec3 n, float table){
	vec2 cote=(abs(n.x)>.717?p.zy:p.xy);
	if(abs(n.y)>.68)cote=mix(p.xz,p.zx*vec2(.81,.727)+vec2(.236*p.x,.0),table);
	if(abs(n.z)>.811 && p.x< -6.)cote=cote.yx;
	float a=poussiere(cote*vec2(.472,3.239));
	float b=poussiere(cote*vec2(.617,8.094)+vec2(.022,.056)*a);
	float c=poussiere(cote*vec2(.082,1.091)+vec2(.005,.058)*b);
	float fil=.694+.337*a+.181*b+.217*c;
	return vec3(fil,fil*.996,fil*.991);
}

// Tamisage des ombres de contact. L'empreinte reste au pied du service
// quand on contourne la table et complète les ombres des croisées.
float soucoupe(vec2 p,vec2 centre){
	vec2 t=(p-centre-vec2(.004,.016))*vec2(1.,.817);
	return 1.-smoothstep(.043,.106,length(t));
}

float ombre_du_the(vec2 p){
	float contact=soucoupe(p,vec2(-10.,4.46))+soucoupe(p,vec2(-10.598,3.892))
		+soucoupe(p,vec2(-10.751,4.938))+soucoupe(p,vec2(-11.573,4.41))
		+soucoupe(p,vec2(-11.177,3.68));
	vec2 a=p-vec2(-10.172,4.679);
	float bec=1.-smoothstep(.033,.098,length(a));
	float diffuse=1.-smoothstep(.032,.128,length((a-vec2(-.059,.124))*vec2(1.,.46)));
	return clamp(contact+bec+.39*diffuse,.0,1.);
}

vec3 sol_de_la_salle(vec3 p,vec3 teinte,float s,float clair,float sel){
	vec2 motif=p.xz*vec2(4.241,.427);
	motif.y+=floor(motif.x)*.571;
	// Parquet en panneaux à lames croisées, joints du carrelage dans le salon.
	vec2 panneau=p.xz*vec2(.864);
	float sens=mod(dot(floor(panneau),vec2(1.)),2.);
	vec2 latte=mix(panneau,panneau.yx,sens);
	if(touche==20.)motif=p.xz*2.381;
	else motif=latte*vec2(6.,1.);
	float joint=max(savonnette(motif.x,.017),savonnette(motif.y,touche==20.?.017:.002));
	float t=poussiere((floor(motif)+vec2(.32,.68))*.137);
	float patine=poussiere((touche==20.?p.xz:latte)*vec2(3.21,.218)+.017*t);
	vec3 sol=teinte*(.579+.34*t+.487*patine);
	if(touche==20.){
		float filet=max(savonnette(motif.x,.067),savonnette(motif.y,.067));
		sol+=vec3(.11,.149,.153)*filet;
	}
	sol*=1.-.541*joint;
	sol*=.144+.511*s+.594*clair;
	sol*=1.-.457*(1.-smoothstep(.096,.974,min(abs(p.z),abs(9.757-p.z))));
	sol*=1.-.376*sel;
	sol+=vec3(.026,.019,.011)*clair*s;
	if(touche==22.){
		float occulte=pan(p.x,10.31,15.17,.731)*pan(p.z,1.685,3.361,.611)+pan(p.x,10.37,14.71,.632)*pan(p.z,4.997,6.176,.601)
			+pan(p.x,16.681,20.158,.684)*pan(p.z,3.62,4.843,.629);
		vec2 chant=abs(fract(panneau)-.5);
		float bord=smoothstep(.454,.467,max(chant.x,chant.y));
		float voile=smoothstep(.21,.32,abs(chant.x-chant.y));
		sol*=vec3(.257,.272,.314)*(1.-.6*occulte)*(.92+.141*sens+.062*voile-.21*bord);
	}
	return sol;
}

void fragment() {
	vec3 monde=(INV_VIEW_MATRIX*vec4(VERTEX,1.)).xyz;
	vec3 oeil=CAMERA_POSITION_WORLD;
	vec3 v=normalize(oeil-monde);
	vec3 normale=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	if(dot(normale,v)<0.)normale=-normale;
	vec3 n=vec3(normale.z,normale.y,-normale.x);
	vec3 r=vec3(v.z,v.y,-v.x);
	vec3 a=position_locale;
	vec3 p=vec3(a.z,a.y-.092,20.692-a.x);
	vec3 c=COLOR.rgb;
	float visage=clamp(dot(n,r),.0,1.);
	float coin=1.-smoothstep(-6.07,-5.182,p.x);
	float salle=smoothstep(2.214,2.681,p.x);
	float d=distance(monde,oeil);
	float incidence_interieure=dot(n,normalize(vec3(.21,.856,-.879)));
	float feux=soleil_local(a,normale);
	float ciel=encadrement(p);
	float rayon=(.396+.604*feux)*max(.013,incidence_interieure)*(.371+.629*ciel);
	float hauteur=1.-smoothstep(2.518,4.693,p.y);
	float air=.161+.439*hauteur;
	float contact=smoothstep(.0,.236,p.y);
	float axe=length(p.xz-vec2(-10.82,4.238));
	float table=1.-smoothstep(1.09,1.154,axe);
	vec2 uv=vec2(p.x-.451*p.z,p.y+.087*p.z);
	float base=poussiere(uv*.277);
	float grain=poussiere(uv*1.23);
	float ferrure=step(8.95,touche)*step(touche,9.1);
	vec3 ton=c*air;
	float aube=pan(p.x,3.721,20.317,1.082)*(1.-smoothstep(.951,9.242,p.z));
	float faisceau=pan(p.x+.073*p.z,-2.886,.127,.601)*(1.-smoothstep(.112,8.613,p.z));
	if(touche==22. || touche==20.){
		ton=sol_de_la_salle(p,c,feux,ciel+faisceau,coin);
	}else if(touche==2.){
		vec3 fibres=fil_du_bois(p,n,table);
		float lueur=.223+.534*air+.139*feux+.154*rayon;
		lueur*=.719+.218*max(.06,n.y)+.123*max(.01,n.z);
		lueur+=.286*aube+.109*faisceau;
		lueur*=mix(1.,.417,coin);
		float porte=1.-smoothstep(.195,.411,p.z);
		float planche=pan(p.y,.731,.771,.009)*smoothstep(.537,.917,n.y);
		lueur*=mix(1.,.281+.316*planche-.205*porte,salle);
		ton=c*fibres*lueur;
		ton*=.686+.32*contact;
		ton+=vec3(.012,.009,.005)*max(0.,n.y)*contact*(1.-.711*salle);
		ton*=mix(vec3(1.),vec3(.911,.953,.994),salle);
		ton+=vec3(.008,.006,.003)*salle*visage;
		ton+=vec3(.017,.027,.014)*porte*salle*encadrement(vec3(p.x,1.55,p.z))*smoothstep(.336,1.22,p.y);
		float montant=pan(p.z,1.529,2.545,.24);
		ton*=1.-.116*coin*smoothstep(.15,.43,abs(n.z))*montant;
		ton*=1.-.23*(1.-smoothstep(.21,.716,visage));
		ton*=mix(vec3(1.),vec3(.929,1.017,1.19),coin);
		float galbe=pan(p.z,2.218,2.38,.021)*pan(p.x,-11.342,-9.443,.062);
		float etroite=smoothstep(.244,.746,poussiere(p.xy*vec2(4.091,.712)));
		ton*=1.-galbe*.18*etroite;
		ton*=1.-coin*.26*(1.-table)*(1.-smoothstep(.172,1.043,p.z));
		float plateau=table*pan(p.y,.718,.797,.006);
		float eclaire=pow(max(0.,dot(normalize(r+normalize(vec3(.173,.477,-.941))),n)),24.);
		float bassin=exp(-pow(abs(p.x+10.756-.419*(p.z-4.141)),2.)*5.61);
		float aura=bassin*smoothstep(3.948,5.168,p.z);
		vec2 trait=vec2(p.x-.514*p.z,p.z+.214*p.x);
		float irise=poussiere(trait*vec2(2.273,.186)+.012*grain);
		float anneaux=poussiere(trait*vec2(7.418,.261)+.095*irise);
		float ride=smoothstep(.287,.71,.83*anneaux+.235*irise);
		float vernis=pow(max(0.,dot(normalize(r+normalize(vec3(.157,.382,-.96))),n)),68.);
		vec3 cafe=vec3(.019,.018,.012)+vec3(.204,.197,.114)*aura+.024*eclaire+.117*vernis*ride;
		cafe*=fibres*(.714+.071*feux)*(.09+.91*smoothstep(.673,.947,n.y));
		if(plateau>.0){
			cafe*=.537+.481*irise+.323*ride;
			cafe*=1.-.872*ombre_du_the(p.xz);
			cafe+=vec3(.018,.014,.008)*smoothstep(.793,.986,n.y)*ride;
			cafe*=1.-.214*smoothstep(.31,.573,anneaux)*(1.-smoothstep(.746,.891,irise));
		}
		ton=mix(ton,cafe,plateau);
		ton*=1.-.107*coin*pan(p.z,1.615,2.523,.096);
		ton*=1.-.204*coin*(1.-plateau);
		ton+=vec3(.0041,.0054,.0026)*coin*pan(p.z,1.572,2.567,.12);
		ton=mix(ton,ton*vec3(.919,.937,1.124)+vec3(.0112,.0099,.0091),salle);
	}else if(touche==4.){
		ton=c*(.427+.303*rayon)*(.773+.257*grain);
		ton*=mix(vec3(1.),vec3(.131,.159,.178),coin);
		ton*=mix(vec3(1.),vec3(.227,.259,.237),salle);
		ton*=.531+.469*hauteur;
		ton*=.74+.26*contact;
	}else if(touche==25.){
		// Faïence claire, filet gris et reflet étroit de la croisée.
		float f=dot(n,normalize(vec3(-.562,.477,.868)));
		float eclat=pow(max(.0,dot(n,normalize(r+vec3(-.89,.544,.227)))),28.);
		ton=c*(.123+.247*smoothstep(-.788,.126,f)+.476*smoothstep(.094,.227,f));
		ton+=vec3(.249,.266,.281)*eclat;
		ton*=.276+.724*smoothstep(.018,.281,visage);
		ton*=.849+.152*feux;
		ton*=mix(vec3(1.),vec3(.997,.992,1.032),coin);
		float ombre=pan(p.y,.807,.916,.039)*(1.-smoothstep(.021,.071,abs(p.x+10.107)))*pan(p.z,4.658,4.77,.028);
		ton*=1.-.161*ombre;
	}else if(touche==7.){
		float petite=step(.49,p.z);
		vec3 baie=vec3(1.092,1.327,.437)*(.779+.291*grain+.383*smoothstep(1.3,1.92,p.y));
		vec3 flamme=vec3(1.937,.976,.174);
		ton=mix(baie,flamme,petite);
	}else if(touche==44.){
		// Raie blanche verticale sur le verre bleu, liquide pâle vu de haut.
		vec2 reflet=normalize(r.xz+normalize(vec2(-.21,.87)));
		float caustique=pow(max(0.,dot(n.xz,reflet)),84.);
		float voile=caustique+pow(max(0.,dot(n.xz,normalize(r.xz+vec2(.13,.21)))),141.);
		float arc=smoothstep(.181,.896,visage);
		float hauteur_eau=smoothstep(.805,.888,p.y);
		ton=vec3(.019,.065,.158)*(.281+.903*arc);
		ton+=vec3(.027,.07,.131)*hauteur_eau;
		ton+=vec3(1.124,1.276,1.429)*voile*arc;
		ton+=vec3(.066,.113,.163)*pan(p.y,.874,.88,.002);
		ton+=vec3(.421,.551,.618)*smoothstep(.611,.934,n.y);
		float levre=smoothstep(.875,.886,p.y);
		ton=mix(ton,vec3(.312,.267,.143)*(.529+.618*visage),levre*.827);
		ton+=vec3(.362,.413,.427)*voile*levre;
		ton*=.364+.624*arc;
		ton*=.372+.635*smoothstep(.779,.816,p.y);
	}else if(touche==21.){
		vec2 motif=p.xz+vec2(.131*p.y);
		float trame=poussiere(motif*vec2(1.317,4.291));
		float lumiere=.559+.197*feux+.121*ciel;
		ton=c*lumiere*mix(.824,1.112,trame);
		ton+=vec3(.069,.063,.017)*smoothstep(.7,.944,COLOR.r);
		ton*=1.-.842*coin;
		ton*=vec3(1.091,1.166,1.034);
		ton*=1.-.853*(1.-smoothstep(.424,.816,p.z))*salle;
		// Les contacts sont tissés dans le dégradé de chaque nappe par vaisselle.py.
		float pli=poussiere(motif*vec2(1.164,.588));
		ton*=.944+.162*pli;
		ton*=mix(vec3(.701,.624,.489),vec3(1.),smoothstep(.016,.278,c.r));
	}else if(ferrure>.5 || touche==42.){
		float point=pow(max(.0,dot(n,normalize(r+vec3(-.462,.831,.431)))),16.);
		ton=c*(.21+.171*incidence_interieure+point);
		ton*=1.-.617*coin;
		ton+=vec3(.123,.08,.019)*point*(1.-.807*coin);
	}else{
		ton=c*(.557+.248*smoothstep(.189,.462,incidence_interieure)+.142*feux);
		ton*=.626+.374*smoothstep(.103,.427,visage);
		ton*=.916+.178*grain;
		ton*=mix(vec3(1.),vec3(.657,.678,.737),salle);
		if(touche==24.)ton*=.876;
		if(touche==43. && salle>.0){
			float cuisson=poussiere(p.xz*7.54);
			float croute=smoothstep(.781,.869,p.y);
			float pepite=poussiere((p.xz+vec2(.873,-.234)*p.y)*29.733);
			float farine=smoothstep(.318,.917,.691*cuisson+.362*pepite);
			ton*=.439+.254*croute+.333*cuisson+.216*pepite;
			ton*=vec3(1.,1.096,1.25);
			ton+=vec3(.108,.105,.093)*smoothstep(.419,.94,n.y)*farine;
			ton+=vec3(.037,.022,.018)*smoothstep(.173,.71,visage)*croute;
		}
		if(touche==43. && coin>.7)ton*=vec3(.638,.688,.793)*(.439+.511*visage);
		if(touche==10.){
			ton*=1.084+.126*smoothstep(.814,.887,p.y);
			ton*=.854+.331*grain;
			ton+=vec3(.14,.126,.112)*pow(max(0.,dot(n,normalize(r+vec3(-.386,.652,-.649)))),27.);
			ton*=.568+.428*smoothstep(.176,.738,visage);
			float persil=step(c.r*1.215,c.g)*step(c.b,c.g);
			float herbe=smoothstep(.21,.781,dot(n,normalize(vec3(.471,.639,-.618))));
			ton*=1.-.514*persil*(1.-herbe)*(.346+.642*grain);
			ton+=vec3(.034,.063,.017)*persil*herbe;
		}
		if(touche==24. && salle>.0){
			ton+=vec3(.047,.031,.023)*(.13+.9*visage)*(.741+.331*grain);
			ton*=.18+.86*smoothstep(.779,.812,p.y);
			ton+=vec3(.072,.041,.018)*smoothstep(.296,.793,incidence_interieure);
			ton*=.624+.372*smoothstep(.022,.318,visage);
		}
		ton*=1.-.657*coin;
	}
	ton+=vec3(.007,.006,.003)*(.416+.581*base);
	ton*=mix(vec3(1.),vec3(1.012,.631,.426),soir);
	ton+=vec3(.016,.006,.002)*soir;
	ALBEDO=distance_rue(ton,monde,oeil);
}
