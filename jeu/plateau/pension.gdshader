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
	float entrant=pan(p.y+.753*p.z,1.,4.211,.327);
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
		float plateau=table*pan(p.y,.718,.797,.006);
		float eclaire=pow(max(0.,dot(normalize(r+normalize(vec3(.173,.477,-.941))),n)),24.);
		float bassin=exp(-pow(abs(p.x+10.756-.419*(p.z-4.141)),2.)*5.61);
		float aura=bassin*smoothstep(3.158,5.317,p.z);
		vec3 cafe=vec3(.018,.017,.009)+vec3(.242,.237,.129)*aura+.039*eclaire;
		cafe*=fibres*(.714+.071*feux)*(.09+.91*smoothstep(.673,.947,n.y));
		if(plateau>.0)cafe*=1.-.818*ombre_du_the(p.xz);
		ton=mix(ton,cafe,plateau);
		ton*=1.-.107*coin*pan(p.z,1.615,2.523,.096);
		ton*=1.-.204*coin*(1.-plateau);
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
		ton=c*(.176+.279*smoothstep(-.787,.137,f)+.311*smoothstep(.171,.284,f));
		ton+=vec3(.249,.266,.281)*eclat;
		ton*=.479+.521*smoothstep(.048,.258,visage);
		ton*=.849+.152*feux;
		ton*=mix(vec3(1.),vec3(.967,.962,.92),coin);
	}else if(touche==7.){
		float petite=step(.49,p.z);
		vec3 baie=vec3(1.092,1.327,.437)*(.779+.291*grain+.383*smoothstep(1.3,1.92,p.y));
		vec3 flamme=vec3(1.937,.976,.174);
		ton=mix(baie,flamme,petite);
	}else if(touche==44.){
		// Raie blanche verticale sur le verre bleu, liquide pâle vu de haut.
		vec2 reflet=normalize(r.xz+normalize(vec2(-.477,.68)));
		float voile=pow(max(0.,dot(n.xz,reflet)),31.);
		float arc=smoothstep(.181,.896,visage);
		float hauteur_eau=smoothstep(.812,.903,p.y);
		ton=vec3(.004,.033,.122)*(.226+.897*arc);
		ton+=vec3(.027,.05,.139)*hauteur_eau;
		ton+=vec3(1.158,1.282,1.439)*voile*arc;
		ton+=vec3(.421,.551,.618)*smoothstep(.611,.934,n.y);
		float levre=smoothstep(.858,.909,p.y);
		ton=mix(ton,vec3(.289,.281,.224)*(.436+.404*visage),levre*.625);
		ton+=vec3(.48,.517,.487)*voile*levre;
	}else if(touche==21.){
		vec2 motif=p.xz+vec2(.131*p.y);
		float trame=poussiere(motif*vec2(1.317,4.291));
		float lumiere=.439+.273*feux+.14*ciel;
		ton=c*lumiere*mix(.824,1.112,trame);
		ton+=vec3(.069,.063,.017)*smoothstep(.7,.944,COLOR.r);
		ton*=1.-.842*coin;
		ton*=vec3(1.038,1.122,.779);
		ton*=1.-.853*(1.-smoothstep(.424,.816,p.z))*salle;
		// Ombres douces au pied des assiettes de chaque rangée.
		if(p.z>.9 && p.y>.762 && p.y<.793 && salle>.0){
			vec4 metier=p.x>15.982?vec4(18.425,4.231,.86775,.29):p.z>4.?vec4(12.806,5.566,.8684,.29):vec4(12.739,2.513,.81133,.54);
			float rang=p.z>4. && p.x<15.982?.5:0.;
			vec2 local=vec2((fract((p.x-metier.x)/metier.z+rang)-.5)*metier.z*sign(p.z-metier.y),abs(p.z-metier.y)-metier.w);
			ton*=.296+.704*smoothstep(.097,.205,length(local));
			ton*=.27+.73*smoothstep(.021,.097,length(local-vec2(.263,-.166)));
			ton*=.28+.72*smoothstep(.042,.12,length(local-vec2(-.294,-.067)));
		}
	}else if(ferrure>.5 || touche==42.){
		float point=pow(max(.0,dot(n,normalize(r+vec3(-.462,.831,.431)))),12.);
		ton=c*(.21+.171*incidence_interieure+point);
		ton*=1.-.552*coin;
		ton+=vec3(.123,.08,.019)*point;
	}else{
		ton=c*(.557+.248*smoothstep(.189,.462,incidence_interieure)+.142*feux);
		ton*=.626+.374*smoothstep(.103,.427,visage);
		ton*=.916+.178*grain;
		ton*=mix(vec3(1.),vec3(.657,.678,.737),salle);
		if(touche==24.)ton*=.876;
		if(touche==43. && salle>.0){
			float cuisson=poussiere(p.xz*7.54);
			float croute=smoothstep(.781,.869,p.y);
			ton*=.71+.297*croute+.317*cuisson;
			ton+=vec3(.107,.084,.071)*smoothstep(.679,.941,n.y);
		}
		if(touche==43. && coin>.7)ton*=vec3(.653,.699,.641);
		if(touche==10.)ton*=1.078+.198*smoothstep(.814,.887,p.y);
		ton*=1.-.657*coin;
	}
	ton+=vec3(.007,.006,.003)*(.416+.581*base);
	ton*=mix(vec3(1.),vec3(1.012,.631,.426),soir);
	ton+=vec3(.016,.006,.002)*soir;
	ALBEDO=distance_rue(ton,monde,oeil);
}
