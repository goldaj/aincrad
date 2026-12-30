shader_type spatial;
// Maisons, vasques et plate-bande de la place à Tolbana.
render_mode cull_disabled, unshaded, fog_disabled;
#include "res://plateau/peinture.gdshaderinc"

float joints(float t,float ep,float l){
	float f=abs(fract(t+.5)-.5);
	return 1.-smoothstep(.41*ep,ep+max(.012,l*.56),f);
}

vec3 brique(vec3 p,vec3 n,vec3 c){
	vec2 t=abs(n.x)>.72?p.zy:p.xy;
	vec2 uv=t/vec2(.191,.116);
	uv+=vec2(.007,-.021)*poussiere(t*1.6);
	vec2 g=fwidth(uv);
	uv.x+=.487*mod(floor(uv.y),2.);
	float j=max(joints(uv.x,.017,g.x),joints(uv.y,.039,g.y));
	j*=1.-smoothstep(.25,1.1,max(g.x,g.y));
	float k=poussiere((floor(uv)+.059)*.118);
	c*=.684+.583*k;
	return mix(c,vec3(.633,.511,.367),.57*j);
}

float amas(vec3 q){
	vec2 t=q.xy+q.z*vec2(.68,.929);
	float a=poussiere(t*.148);
	float b=poussiere(t*.547+.141*a);
	float c=poussiere(t*1.731+.085*b);
	float d=poussiere(t*3.13-.079*c);
	return .16*a+.33*b+.322*c+.188*d;
}

// Pointillé à deux fréquences, filtré avant de passer sous le pixel.
float tison(vec2 q){
	vec3 z=fract(q.xyx*vec3(.1391,.117,.1412));
	z+=dot(z,z.yzx+33.43);
	return fract((z.x+z.y)*z.z);
}

float petites_feuilles(vec2 q){
	float densite=max(fwidth(q.x),fwidth(q.y));
	vec2 g=floor(q);
	vec2 f=fract(q);
	f=f*f*(3.-2.*f);
	float r=mix(mix(tison(g),tison(g+vec2(1.,0.)),f.x),
	            mix(tison(g+vec2(0.,1.)),tison(g+vec2(1.)),f.x),f.y);
	return mix(r,.5,smoothstep(.37,1.47,densite));
}

// Même champ de feuilles dans les trois directions. En passant sous un
// bouquet, les nervures ne s'étirent plus le long du plan de projection.
float bouquet(vec3 q){
	float densite=max(fwidth(q.x),max(fwidth(q.y),fwidth(q.z)));
	vec3 g=floor(q);
	vec3 f=fract(q);
	f=f*f*(3.-2.*f);
	vec2 pas=vec2(21.,47.);
	vec2 a=g.xy+g.z*pas;
	vec2 b=a+pas;
	float bas=mix(mix(tison(a),tison(a+vec2(1.,0.)),f.x),
	              mix(tison(a+vec2(0.,1.)),tison(a+vec2(1.)),f.x),f.y);
	float haut=mix(mix(tison(b),tison(b+vec2(1.,0.)),f.x),
	               mix(tison(b+vec2(0.,1.)),tison(b+vec2(1.)),f.x),f.y);
	float t=mix(bas,haut,f.z);
	return clamp(.5+(t-.5)*1.143*(1.-smoothstep(.41,1.51,densite)),.0,1.);
}

void fragment(){
	vec3 oeil=CAMERA_POSITION_WORLD;
	vec3 monde=(INV_VIEW_MATRIX*vec4(VERTEX,1.)).xyz;
	vec3 p=monde-vec3(3038.,13.4,-3291.);
	vec3 r=normalize(oeil-monde);
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	if(dot(n,r)<0.)n=-n;
	vec3 a=normalize(vec3(incidence.x,1.,incidence.y));
	float d=distance(oeil,monde);
	float h=dot(n,a);
	float s=soleil_local(p,n);
	float v=smoothstep(-.079,.371,h)*s;
	float grain=amas(p+vec3(.004,.17,.041));
	vec3 c=pinceau(COLOR.rgb,p,n,UV);
	if(touche==20. && p.y<.235){
		float patine=petites_feuilles(p.xz*1.63);
		float trous=petites_feuilles(p.xz*9.137);
		float sable=petites_feuilles(p.xz*31.29);
		c*=.636+.327*patine+.132*trous+.114*sable;
		c*=.794+.379*petites_feuilles(p.xz*.617);
		c*=1.-.281*smoothstep(.69,.901,.46*trous+.364*patine+.174*sable);
	}
	vec3 ton;
	float terrain=step(p.y,.198);
	float tronc=length(p.xz-vec2(-10.8,-1.65));
	float pied=length(p.xz);
	float reflets=amas(vec3(p.x*.735,p.y+.031*TIME,p.z*.692));
	if(touche==10.){
		float cime=smoothstep(3.1,7.28,p.y);
		vec3 uv=(p+vec3(-.311*p.y+.302*p.z,.33*p.z-.118*p.x,.295*p.x+.17*p.y))*mix(2.596,.866,step(3.84,p.y));
		float e=bouquet(uv*5.64);
		float l=bouquet(uv.zxy*13.187);
		float m=bouquet(uv.yzx*23.37);
		float k=bouquet(uv*1.89);
		float contre=smoothstep(-.774,.718,n.x*.74+n.y);
		float t=.115*k+.24*e+.361*l+.284*m;
		float nervure=smoothstep(.423,.788,.375*e+.279*l+.326*m);
		float eclat=smoothstep(.351,.835,contre*.31+.661*t);
		float soleil_cime=smoothstep(6.72,10.15,p.y+.653*t)*smoothstep(-14.18,-8.29,p.x+2.07*t);
		float ouverture=(.017+.767*soleil_cime)*cime;
		vec3 fond=mix(vec3(.018,.056,.014),vec3(.026,.046,.039),cime);
		ton=mix(fond,c*(.32+.31*eclat+.37*soleil_cime+.154*v),.98*t+.091);
		ton*=.505+.742*t+.302*e;
		ton*=.877+.189*smoothstep(.153,.813,n.y+.29);
		ton+=vec3(.131,.199,.037)*nervure*(.48+.38*eclat+.24*v);
		ton+=vec3(.016,.039,.037)*cime*(.76-.391*soleil_cime);
		ton+=vec3(.298,.368,.191)*ouverture*(.357*e+.941*eclat+.287*nervure);
		ton*=.586+.421*smoothstep(.04,.44,p.y);
		float bas=1.-cime;
		ton*=mix(vec3(1.),vec3(.822,.871,.944),bas);
		ton+=vec3(.037,.062,.047)*smoothstep(.481,.716,t)*bas;
		ton*=1.-.537*cime*(1.-smoothstep(-14.53,-6.47,p.x+.172*p.z+k));
		ton*=.46+.763*smoothstep(.249,.693,t);
		ton+=vec3(.129,.197,.082)*smoothstep(.506,.797,l*.55+e*.45)*smoothstep(.4,.99,contre);
		ton*=vec3(1.01,1.083,.915);
		ton*=.847+.436*smoothstep(2.,6.,p.y)+.185*max(.0,n.y);
		ton+=vec3(.131,.192,.041)*smoothstep(.43,.831,t)*ouverture;
		// Rendre lisibles les trouées sous le houppier et séparer les étages de feuilles.
		float face_sombre=(1.-soleil_cime)*cime;
		float groupe=smoothstep(.22,.764,.447*k+.292*e+.261*grain);
		ton*=mix(vec3(1.),vec3(.337,.292,.406)+.479*groupe,face_sombre);
		ton+=vec3(.012,.006,.02)*face_sombre;
		ton+=vec3(.176,.154,.087)*soleil_cime*eclat;
		ton*=mix(vec3(1.),vec3(1.13,1.055,.861),bas);
	} else if(touche==5.){
		// Écorce striée dans le sens de la sève, creusée à l'aisselle des branches.
		float jonction=1.-smoothstep(2.7,4.78,p.y);
		vec3 axe=p-vec3(-10.8,-.012,-1.65);
		vec2 collet=axe.xz-vec2(.191*p.y-.231,.07*sin(1.63*p.y));
		float aubier=bouquet(vec3(collet.x*7.31,p.y*.82,collet.y*6.79));
		vec3 fibre=vec3(collet.x+aubier*.052,p.y*.047,collet.y-.071*grain);
		float nervure=bouquet(fibre*22.438);
		float liege=bouquet(fibre*59.663);
		float veine=smoothstep(.22,.749,.546*nervure+.358*aubier+.096*liege);
		float soleil_bois=clamp(.12+.381*max(.0,h)+.381*max(.0,n.z)+.317*n.x,.0,1.);
		float trouee=petites_feuilles((axe.xy+.552*axe.z)*1.944+vec2(.79*grain,.122*liege));
		vec3 bois=mix(vec3(.128,.072,.036),vec3(.086,.08,.019),.55*jonction);
		ton=bois*(.466+.764*veine+.308*liege)*(.562+.82*soleil_bois)*(.59+.463*v);
		ton+=vec3(.094,.088,.027)*smoothstep(.589,.88,nervure)*soleil_bois;
		ton=mix(ton,c*(.294+.491*v),.134);
		ton*=1.-.431*(1.-smoothstep(.046,.531,p.y));
		ton+=vec3(.181,.153,.062)*smoothstep(.589,.836,aubier*.57+liege*.16+.437*trouee)*soleil_bois;
		ton+=vec3(.381,.339,.222)*smoothstep(.561,.804,trouee)*(.136+.864*veine)*soleil_bois;
	} else if(touche==43.){
		float fond=amas(vec3(p.x*.548,p.z*.548,p.y*.719));
		float clair=smoothstep(.116,.889,fond);
		float tache=smoothstep(.47,.714,reflets);
		float o=1.-smoothstep(1.06,5.996,tronc);
		float soleil_filtre=mix(s,.134+.259*clair,1.-smoothstep(3.916,6.486,tronc));
		float j=.278+.733*soleil_filtre;
		c*=.849+.371*grain;
		ton=c*vec3(.666,1.109,.659)*(.607+.553*clair)*j;
		ton*=1.-.621*o-.618*(1.-smoothstep(4.07,5.04,pied));
		ton+=vec3(.048,.089,.012)*tache*(.52+.58*j);
		ton+=vec3(.007,.036,.027)*(1.-soleil_filtre);
		ton*=1.-.383*(1.-smoothstep(.088,.136,p.y))*(1.-terrain+.47);
		ton*=.959+.12*sin(2.1*p.x+.749*grain);
	} else {
		if(touche==4.)c=brique(p,n,c);
		if(touche==1.){
			float u=p.y*5.68+.141*grain;
			float k=poussiere(floor(UV*vec2(12.,9.))*.27);
			c*=.711+.399*k+.109*fract(u);
			c*=1.-.183*joints(u,.055,fwidth(u));
		}
		float mur=1.-smoothstep(.221,.806,abs(n.y));
		float contre=1.-smoothstep(-.877,.166,n.z);
		float rehaut=1.-smoothstep(4.25,4.582,pied);
		float direct=.533+.309*v+.042*n.z+.123*max(h,.0)+.137*grain;
		ton=c*direct;
		ton+=vec3(.018,.021,.029)*(1.-v);
		ton*=1.-.257*contre*mur;
		ton*=1.-.25*mur*(1.-smoothstep(.103,.743,p.y));
		float couloir=pan(p.x,-2.898,.41,.154)*pan(p.z,-32.84,-25.34,.041);
		ton*=1.-.814*couloir;
		float auberge=pan(p.x,-2.31,13.43,.67)*pan(p.z,-38.,-20.,1.);
		ton*=mix(vec3(1.),vec3(.478,.687,.539),auberge*step(.23,n.z));
		ton*=mix(vec3(1.),vec3(.748,1.046,1.268),couloir);
		ton*=mix(vec3(1.),vec3(.921,.797,.668),rehaut*(.944-.312*v));
		if(touche==4.)ton*=mix(vec3(1.),vec3(.742,.819,.688),couloir);
		if(touche==2.)ton*=mix(vec3(1.),vec3(1.881,2.65,1.973),couloir);
		if(touche==3.)ton*=1.-.179*couloir*petites_feuilles(p.zy*3.14);
		if(touche==2.)ton*=.714+.461*grain;
		if(touche==3. || touche==20.){
			ton+=(1.-.914*couloir)*vec3(.052,.057,.032)*mur*smoothstep(.291,.82,grain);
			ton*=1.-.371*rehaut;
			ton+=vec3(.029,.053,.041)*rehaut*smoothstep(.422,.873,reflets);
			ton+=vec3(.018,.042,.037)*rehaut*smoothstep(.041,.981,n.y);
			ton+=vec3(.081,.074,.046)*rehaut*smoothstep(.593,.859,grain);
		}
		if(touche==25.){
			ton*=vec3(.796,1.034,1.107);
			// Le ciel se reflète dans les carreaux hauts et l'arcade sur le bas.
			float carreaux=step(.49,p.y)*(1.-couloir);
			float reflet=petites_feuilles(vec2(p.x+p.z,p.y*.728)*1.287);
			ton*=1.-.386*carreaux;
			ton+=vec3(.052,.097,.097)*carreaux*smoothstep(.16,.71,reflet);
			ton+=vec3(.092,.091,.088)*carreaux*pow(max(.0,1.-abs(n.y)),6.)*
				smoothstep(.462,.951,sin(2.84*p.y+.693*p.x+.948*p.z));
			ton+=vec3(.032,.067,.072)*(1.-.549*couloir)*smoothstep(.147,.794,reflets);
		}
		if(touche==9.)ton+=vec3(.192,.136,.075)*pow(max(0.,dot(n,a)),5.);
		if(touche==21.)ton*=vec3(1.184,.699,.751);
		if(touche==1.)ton*=vec3(.694,.53,.624)*(.81+.376*grain);
		if(touche==25.){
			float pignon=pan(p.x,-29.4,-25.5,.217)*pan(p.z,-12.3,-1.7,.342);
			float fournil=pan(p.x,-36.,-24.,.377)*pan(p.z,-27.9,-23.9,.215);
			float ciel=smoothstep(7.033,7.429,p.y);
			ton*=1.-pignon*(.741-.614*ciel);
			ton*=mix(vec3(1.),vec3(.867,.701,.469),fournil);
			ton+=vec3(.09,.124,.092)*fournil*(1.-smoothstep(.69,1.413,p.y));
		}
		// Pans de chaux orientés au soleil, rive gauche de la ruelle sous les toits.
		float angle_ouest=pan(p.x,-40.,-26.,.36)*pan(p.z,-11.63,.93,.289);
		float cote=angle_ouest*pan(p.y,6.825,13.97,.108)*smoothstep(.59,.87,n.z);
		ton*=mix(vec3(1.),vec3(.491,.433,.487),cote);
		float tour=pan(p.x,-1.,12.99,.356)*pan(p.z,-38.2,-23.5,.27);
		if(touche==1.){
			float conduit=petites_feuilles(p.xy*1.76);
			ton*=mix(vec3(1.),vec3(1.18,.822,.988)*(.784+.435*conduit),tour);
			float pignon_tuiles=angle_ouest*smoothstep(7.5,8.,p.y);
			ton=mix(ton,vec3(.087,.054,.072)*(.488+.432*v+.392*grain+.193*conduit),pignon_tuiles);
		}
		if(p.y>.01 && p.y<1.135){
			float stand=pan(p.x,-14.29,-6.84,.041)*pan(p.z,13.06,16.186,.042);
			float ombre_table=1.-smoothstep(.525,.754,p.y);
			ton*=1.-.49*stand*ombre_table;
			if(touche==21.)ton*=mix(vec3(1.),vec3(.829,.831,.946),stand);
		}
		// La façade de l'auberge se retourne sur le canal à l'ombre du nouveau pignon.
		if(p.z< -4.7 && p.z> -34.51 && p.x> -22.){
			float retour=pan(p.z,-27.,-12.914,.816)*pan(p.x,1.,9.,.632);
			ton*=mix(vec3(1.),vec3(.648,.744,.782),retour);
		}
		float chaux=pan(p.x,-42.,-26.,.36)*pan(p.z,-12.,1.,.352);
		if(touche==3. || touche==4.){
			float ombre_avance=pan(p.y,2.904,4.823,.891)*pow(clamp(abs(n.z),0.,1.),3.);
			ton*=1.-.349*chaux*ombre_avance;
		}
		// Décrochement volontaire de la tuile. Avant-toit abrité, contrasté sous le chéneau.
		if(touche==2. || touche==1.){
			ton*=1.-.281*chaux*(1.-smoothstep(-.71,.19,n.y));
		}
		float murs_fond=pan(p.z,-72.,-38.619,1.291)*smoothstep(6.76,9.24,p.y);
		ton*=1.-.33*murs_fond*(1.-s);
		if(touche==3. || touche==4.){
			float ruelle=pan(p.z,-44.,-24.76,1.342)*pan(p.x,-42.,-1.621,1.348);
			float bord=mix(.77,1.22,n.x*.49+.5);
			float lueur=smoothstep(.22,.926,petites_feuilles((p.xy+.49*p.z)*1.722));
			ton*=mix(1.,(.742+.31*lueur)*bord,ruelle);
		}
		if(p.y<.2){
			ton*=vec3(.888,.86,.744);
			ton*=1.-.533*(1.-s);
			ton*=1.-.284*(1.-smoothstep(.5,2.,abs(p.z-14.858)))*pan(p.x,-10.71,-6.8,.47);
		}
	}
	// Enduit du porche et lumière indirecte venant des dalles.
	float renfoncement=pan(p.x,-2.945,.332,.2)*pan(p.z,-32.84,-25.34,.213);
	if (renfoncement>.01) {
		float e=petites_feuilles(p.zy*4.576);
		float l=petites_feuilles(p.zy*18.73);
		vec3 doux=ton*vec3(1.034,.857,.795);
		if(touche==3.)doux=ton*vec3(1.81,1.182,1.176)+vec3(.004,.003,.006);
		if(touche==4.)doux=ton*vec3(1.217,1.064,.967);
		if(touche==20.)doux=ton*vec3(1.029,.993,.796);
		if(touche==25.)doux=ton*vec3(1.17,.82,.706)+vec3(.042,.037,.036)*(.51+.84*smoothstep(2.159,2.074+.666,p.y));
		if(touche==9.)doux+=vec3(.024,.022,.005);
		if(touche==3.)doux=vec3(dot(doux,vec3(.198,.667,.135)))*vec3(1.068,1.066,.987);
		if(touche==25.)doux+=vec3(.009,.021,.041)*(1.-smoothstep(2.079,2.271,p.y));
		if(touche==9.)doux*=vec3(.707,.749,.641);
		if(touche==2.)doux+=vec3(.003,.002,.001)*smoothstep(.639,.911,l);
		doux*=.856+.073*e+.115*l;
		if(touche==20. && p.z>-29.89) doux*=vec3(.802,.714,.732);
		doux*=1.-.277*smoothstep(.67,.907,e*.74+l*.26);
		float travers=dot(p.xz-vec2(6.,-29.),vec2(-.149438,.988771));
		float dormant=pan(travers,-1.026,-.383,.012)*pan(p.y,1.652,2.359,.014);
		if (touche==20.)doux=mix(doux,vec3(.034,.033,.031)*(.867+.21*l),dormant);
		if (touche==2.)doux*=1.-.171*dormant;
		if (touche==2. && travers>.362){
			float nervure=petites_feuilles(vec2(travers*33.,p.y*.87));
			doux=mix(doux,doux*vec3(1.26,1.09,1.)*(.536+.69*nervure),.93);
		}
		// Retour de la pile, petits éclats d'enduit et reflet de
		// la ferrure du vantail. Axe commun avec le perron de pierre.
		if(touche==3. || touche==4.){
			float joue=pan(travers,-1.672,-1.632,.016);
			doux*=1.-.38*joue;
			doux*=1.-.219*smoothstep(.739,.908,petites_feuilles(p.zy*39.13))*e;
		}
		if(touche==2. && travers>.362){
			doux*=vec3(.655,.591,.657);
			doux*=1.-.269*smoothstep(.67,.845,petites_feuilles(vec2(travers*111.,p.y*.696)));
		}
		if(touche==9. && travers>.363){
			doux*=vec3(.438,.47,.47);
			doux+=vec3(.041,.045,.039)*pow(max(0.,dot(n,normalize(vec3(-.716,.226,.668)))),5.);
		}
		doux+=vec3(.195,.152,.051)*(1.-smoothstep(1.356,1.369,p.y+(travers+2.441)*2.41))*(.513+.429*e+.231*l)*(.5+2.364*ton.g);
		ton=mix(ton,doux,renfoncement);
	}
	if(pied<4.279 && p.y>.16){
		float face_coupe=.58+.42*dot(n,normalize(vec3(.41,.21,.76)));
		ton*=mix(vec3(.441,.493,.426),vec3(.971,1.079,1.039),face_coupe);
		ton+=vec3(.117,.109,.071)*pow(max(0.,dot(n,normalize(vec3(.868,.286,.479)))),7.);
		float joints_pierre=.5+.5*cos(16.*atan(p.z,p.x));
		ton*=.801+.138*grain+.104*face_coupe-.087*joints_pierre*step(3.851,pied);
		ton*=mix(vec3(.542,.715,.596),vec3(1.),smoothstep(-2.,2.15,p.x+.69*n.x));
		ton*=1.-.381*(1.-smoothstep(.017,.106,abs(p.y-.868)))*smoothstep(3.676,4.082,pied);
		ton*=1.-.277*(1.-smoothstep(1.393,2.046,pied))*pan(p.y,3.073,3.591,.147);
		float rive=pan(pied,3.671,4.36,.097);
		ton*=1.-.475*rive*(1.-smoothstep(-2.516,1.841,p.x));
		ton*=1.-.482*rive*(1.-smoothstep(.157,.585,p.y));
		ton*=1.-.352*pan(p.y,2.652,3.264,.232);
		ton+=vec3(.045,.054,.042)*pan(p.y,2.367,2.598,.031)*grain;
	}
	float dujour=smoothstep(28.,71.,d);
	vec3 brume=vec3(.581,.741,.752)+vec3(.092,.048,.0)*smoothstep(3.,16.,p.y);
	ton=mix(ton,brume,(1.-soir)*.093*dujour);
	float bassin=1.-smoothstep(1.44,6.,pied);
	float torche=1.-smoothstep(.743,8.52,length(p-vec3(.42,.979,9.12)));
	vec3 soir_loc=ton*vec3(.026,.019,.016)+vec3(.004,.003,.006);
	soir_loc+=ton*vec3(.226,.132,.068)*torche;
	soir_loc+=ton*vec3(.724,.684,.533)*bassin;
	if(touche==43.){
		float pointe=smoothstep(.094,.246,p.y);
		soir_loc=ton*vec3(.391,.292,.121)*(.15+.796*torche);
		soir_loc+=vec3(.113,.148,.029)*(.143+torche*.898)*pointe*(.529+.867*grain);
	}
	// Les lanternes sont fixées aux consoles. Les reflets restent sur la chaux
	// et sur le verre indépendamment du côté par lequel on entre sur la place.
	if(soir>.001 && p.y>.205 && p.z<2.){
		float maison=pan(p.x,-42.,-1.,1.62)*pan(p.z,-38.9,1.3,1.125);
		float enseignes=pan(p.z,-26.093,-22.14,.28)*pan(p.x,4.14,11.44,.515);
		float quai=pan(p.x,8.,14.,.452)*pan(p.z,-22.37,-12.63,.465);
		float lucarne=pan(p.x,-3.3,13.269,.475)*pan(p.z,-36.642,-22.98,.242);
		float foyer=clamp(maison+lucarne+quai,0.,1.);
		float ouverture=smoothstep(.306,.782,.6*grain+.2*n.z+.41);
		float base=.061+.075*ouverture;
		soir_loc+=ton*vec3(.864,.537,.325)*base*(.56+.83*foyer);
		if(foyer>.0 && touche==25.){
			float ombre=pan(p.x,-3.062,.288,.524)*pan(p.z,-34.,-25.,.246);
			float rangee=sin(floor(p.x*.44)*7.383+floor(.519*p.y)*.86+floor(.41*p.z)*1.623);
			float rideau=pow(abs(sin((p.x+p.z)*11.61)),3.3);
			float salle=.291+.629*smoothstep(-.47,.138,rangee);
			float traversant=1.-.86*ombre;
			soir_loc+=vec3(1.042,.494,.119)*foyer*traversant*salle*(.716+.163*rideau+.252*grain)*(.571+.412*ouverture);
		}
		float lum=0.;
		if(p.x< -24. && p.z> -14.37){
			vec2 depart=vec2(-26.73,-11.3);
			if(p.z> -6.14)depart=vec2(-39.27,-2.7);
			float dir=p.z> -6.14?1.:-1.;
			vec2 axe=vec2(.9968,.07985)*dir;
			float s0=dot(p.xz-depart,axe);
			float x=s0<2.31?.0:(s0<7.147?4.616:9.639);
			vec2 q=depart+axe*x;
			vec3 delta=vec3(p.x-q.x,p.y-3.114,p.z-q.y);
			float rayon=length(delta);
			lum=(.312+.237*smoothstep(.0,.646,abs(n.z)))/(1.+rayon*rayon*2.013);
			if(touche==25.)soir_loc+=vec3(1.82,.941,.172)*(1.-smoothstep(.162,.287,rayon));
		}
		float auberge=1.-smoothstep(.102,3.664,length(p-vec3(8.546,4.009,-23.55)));
		float lueurs=1.-smoothstep(.173,3.812,length(p-vec3(-26.64,2.966,-7.34)));
		soir_loc+=ton*vec3(1.32,.619,.13)*(lum+.112*auberge+.273*lueurs);
		if(touche==21.)soir_loc+=vec3(.146,.049,.018)*c*(.716+enseignes+.847*lueurs);
	}
	if(touche==10.){
		float clair=smoothstep(.064,.217,ton.g);
		soir_loc=ton*vec3(.328,.384,.296)*(.36+.706*torche)*(.832+.603*clair)+vec3(.015,.017,.013);
	}
	if(touche==20. && p.y<.24){
		// Chaînes de brique, couvre-joints en grès et lit de mortier.
		// Laisser intacts les interstices, même sous la lanterne.
		float brique_lisiere=step(13.573,p.z)*smoothstep(.078,.106,p.y);
		float chant=pan(p.y,.1,.152,.013)*(1.-brique_lisiere);
		float clou=smoothstep(.039,.054,p.y);
		float rayon=length((p.xz-vec2(.138,11.882))*vec2(.597,.279));
		float lampe=1.-smoothstep(.221,2.411,rayon);
		vec3 pave=c*(.31+.718*clou)*vec3(.119,.096,.053)*(.253+.778*lampe);
		pave*=.842+.337*petites_feuilles(p.xz*4.391);
		pave*=mix(vec3(1.),vec3(2.21,2.33,1.697),chant);
		// Réserver un reflet doré aux petits carreaux du retour.
		float ocre=pan(p.y,.071,.089,.009)*pan(p.z,6.263,11.027,.073)*pan(p.x,1.51,8.243,.083);
		pave+=c*vec3(.046,.044,.019)*ocre;
		pave*=.617+.383*smoothstep(-.361,.297,n.y);
		pave=mix(pave,c*vec3(.226,.311,.322)*(.61+.633*lampe),brique_lisiere);
		soir_loc=mix(soir_loc,pave,pan(p.z,5.1,18.,2.11)*pan(p.x,-5.7,6.,2.61));
	}
	ton=mix(ton,soir_loc,soir);
	ALBEDO=distance_rue(ton,monde,oeil);
}
