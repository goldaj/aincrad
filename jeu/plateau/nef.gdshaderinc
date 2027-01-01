// Pierre, ferronnerie et émaux propres au niveau 20 de la tour du 001.
// Repère identique à la verrière. Aucun changement de profil ou de lumière
// de la promenade pour la grotte, les autres paliers ou les zones de surface.
#include "res://plateau/iris.gdshaderinc"

// Repère du pivot décrit dans vantaux_tour.py. Les nœuds de pierre et les
// feuilles de porte partagent un maillage. Seules les feuilles sont repérées.
bool vantail_nef(float cle,float mat) {
	// Sur les parois à la chaux, UV2.y mesure la hauteur du mur (jusqu'à
	// 16,30 m). Un sommet de ce mur ne doit jamais pivoter avec l'ouvrant.
	return cle>=10.5 && cle<14.5 && (mat==8. || mat==9. || mat==20. || mat==25.);
}

void gonds_nef(inout vec3 local,inout vec3 normale,float cle, float regard_z) {
	bool haut=cle>12.5;
	float s=mod(round(cle),2.)<.5?1.:-1.;
	vec2 axe=haut?vec2(1.114*s,-57.046):vec2(2.71*s,43.);
	float distance_porte=regard_z-axe.y;
	float ferme=haut?smoothstep(5.372,6.146,distance_porte):smoothstep(4.284,10.704,distance_porte);
	float angle=-s*ferme*(haut?1.57079633:1.18859265);
	float c=cos(angle),v=sin(angle);
	mat2 rotation=mat2(vec2(c,v),vec2(-v,c));
	local.xz=axe+rotation*(local.xz-axe);
	normale.xz=rotation*normale.xz;
}

// Lueur des deux corbeilles de feu sur le trajet effectivement visible.
// Le segment s'arrête sur la pierre, même en se retournant devant le foyer.
vec3 braises_nef(vec3 p,vec3 e,float temps) {
	vec3 d=p-e;
	float longueur=max(.001,length(d));
	d/=longueur;
	vec3 lueur=vec3(.0);
	for(int j=0;j<2;j++) {
		float k=float(j);
		float souffle=.91+.047*sin(4.23*temps+3.*k)+.026*sin(9.43*temps+k);
		vec3 feu=vec3((2.*k-1.)*2.235,3.129+.029*sin(temps*5.4+k),48.061);
		vec3 centre=feu-e;
		float t=dot(centre,d);
		vec3 rayon=centre-d*clamp(t,.0,longueur);
		float r=length(rayon*vec3(1.09,.891,1.));
		float cinabre=exp(-2.51*r*r)*(.921+.079*sin(3.8*temps+k));
		float travers=smoothstep(.03,1.41,t)*smoothstep(-.62,.21,longueur-t);
		float foyer=smoothstep(2.26,2.658,p.y)*travers;
		lueur+=vec3(.666,.241,.046)*souffle*travers*exp(-2.349*r);
		lueur+=vec3(1.954,1.141,.089)*souffle*foyer*cinabre*exp(-.896*r*r);
	}
	return lueur;
}

vec3 bronze_nef(vec3 p,vec3 n,vec3 ton,float mat,float grain,float veine,float cle) {
	float use=.634+.432*veine+.307*grain;
	float changeant=.736+.599*abs(n.y)+.253*abs(n.x);
	if(cle>12.5){
		vec3 nuit=(.05*vec3(.47,.443,.88)+ton*vec3(.144,.156,.198))*use;
		float fer=mat==9.?1.:.0;
		nuit*=vec3(.824,.81,.617);
		nuit*=.642+.357*smoothstep(1.79,4.,p.y);
		nuit+=vec3(.027,.031,.042)*fer*changeant;
		return nuit;
	}
	float bande=.527+.433*smoothstep(.061,4.2,p.y);
	float feu=exp(-.409*distance(vec2(abs(p.x)-2.235,p.y-3.23),vec2(.0)));
	vec3 metal=vec3(.9,.64,.423)*(mat==9.?.244:.09);
	vec3 fond=vec3(.017,.014,.017)+ton*metal;
	return fond*use*bande*changeant*.71+vec3(.093,.054,.03)*feu*(.42+.451*abs(n.z));
}

float filet_nef(float x,float l){
	float seuil=max(.0006,fwidth(x));
	return (1.-smoothstep(l*.37,l+.578*seuil,abs(fract(x+.5)-.5)))*(1.-smoothstep(.42,.91,seuil));
}

float maille_nef(vec2 q){
	vec3 z=fract(q.xyx*vec3(.1131,.1019,.13276));
	z+=dot(z,z.yzx+36.33);
	return fract((z.x+z.y)*z.z);
}

float pores_nef(vec2 t){
	vec2 largeur=fwidth(t);
	vec2 a=floor(t);
	vec2 f=fract(t);
	f=f*f*(3.-2.*f);
	float v=mix(mix(maille_nef(a),maille_nef(a+vec2(1.,0.)),f.x),
	            mix(maille_nef(a+vec2(0.,1.)),maille_nef(a+vec2(1.)),f.x),f.y);
	return mix(v,.5,smoothstep(.57,1.4,max(largeur.x,largeur.y)));
}

float cassure_nef(vec2 q){
	vec2 p=floor(q);
	vec2 v=fract(q);
	float d=3.;
	float d2=3.;
	for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
		vec2 k=vec2(float(i),float(j));
		vec2 r=k+vec2(maille_nef(p+k),maille_nef(p+k+.157))-v;
		float ds=dot(r,r);
		if(ds<d){d2=d;d=ds;}else if(ds<d2){d2=ds;}
	}
	float dist=sqrt(d2)-sqrt(d);
	return (1.-smoothstep(.002,.008+.536*fwidth(dist),dist))*(1.-smoothstep(.016,.052,fwidth(dist)));
}

vec3 nef_matiere(vec3 p,vec3 n,vec3 oeil,float mat,vec3 pigment){
	float d=length(oeil-p);
	vec3 r=normalize(oeil-p);
	vec2 etat=jour_nef(oeil);
	float f=etat.y;
	float attente=etat.x;
	vec2 dessin=abs(n.y)>.68 ? p.xz : (abs(n.x)>.71?p.zy:p.xy);
	dessin+=vec2(.13,.21)*dot(p,n);
	float bris=texture(bruit,dessin*.131).r;
	float tache=texture(bruit,dessin*.617+bris*.122).r;
	float veine=pores_nef(dessin*5.25+tache*.22);
	float patine=pores_nef(dessin*13.47+bris*.151);
	float grain=pores_nef(dessin*39.12+.043*veine);
	float poudre=pores_nef(dessin*91.137);
	float relief=.22*bris+.243*tache+.27*veine+.173*patine+.094*grain;
	float liss=.589+.47*relief+.166*grain+.205*poudre;
	float piqures=smoothstep(.61,.811,.42*veine+.31*patine+.178*grain+.092*poudre);
	float eclat=1.-smoothstep(.019,.206,relief-.061*grain);
	float fissure=cassure_nef(dessin*.695+vec2(.077*veine+.026*patine,.257*tache+.149*bris))*smoothstep(.426,.637,bris);
	float zcol=mod(38.2-p.z+4.97,9.94)-4.97;
	float ligne_col=p.z< -36.35 && p.z> -46.29?8.101:6.71;
	vec2 pied=vec2(abs(p.x)-ligne_col,zcol);
	if(p.x<0. && p.z< -46.29)pied=vec2(-p.x-6.206,p.z+52.043);
	float ray=length(pied);
	float point=max(abs(pied.x),abs(pied.y));
	float etage=p.z< -42.?1.8:0.;
	float h=p.y-etage;
	float axe=1.-smoothstep(2.4,8.9,abs(p.x));
	float demi=2.915+2.26*smoothstep(13.31,16.97,p.z)*(1.-smoothstep(31.72,41.8,p.z));
	float proche=1.-smoothstep(12.,60.,d);
	vec3 sol=vec3(.061,.067,.111);
	vec3 ton=sol;
	float luminance=dot(pigment,vec3(.21,.72,.07));
	bool vitrine=mat==25.;
	bool fil=mat==9.;
	if(p.y<.051 && p.z> -42. && p.z<43.){
		float x=abs(p.x);
		float joint=filet_nef((p.z-38.2)/9.94,.0069);
		float about=1.-smoothstep(.006,.042,abs(p.z+36.48+(x-5.562)*.182+.037*(patine-.5)));
		joint=max(joint,about);
		float dalle=1.-smoothstep(.014,.081,abs(x-demi));
		float rainure=1.-smoothstep(.017,.046,abs(zcol+.73));
		float trou=1.-smoothstep(.92,1.567,point);
		float hiver=smoothstep(-6.,-1.,p.z)*(1.-smoothstep(6.,14.,p.z));
		float plage=1.-smoothstep(1.46,6.6,length(vec2(x-5.31,zcol*.476)));
		ton=mix(vec3(.032,.032,.069),vec3(.094,.099,.149),plage*(.73+.27*proche));
		ton*=mix(vec3(.67,.686,.821),vec3(1.),smoothstep(-35.,-22.,p.z));
		if(p.z< -31.38){
			float jour=smoothstep(-37.63,-35.97,p.z);
			ton*=mix(.54,1.593,jour);
			ton*=1.-.531*(1.-smoothstep(.761,1.317,length(vec2(x-8.101,p.z+36.653))));
			ton=mix(ton,vec3(.071,.077,.131)*liss,.287*(1.-joint));
			ton*=1.-.533*about;
		}else{
			float rai=.5+.5*cos(p.z*.424+x*.311+.27*bris);
			ton*=.634+.456*rai+.178*smoothstep(1.,13.,p.z);
			ton+=vec3(.029,.031,.047)*rai*smoothstep(4.,8.,x);
		}
		ton*=liss*(.886+.251*relief)*(1.-.279*piqures-.552*fissure);
		ton*=1.-.686*joint-.097*rainure;
		ton*=1.-.61*trou;
		// Usure du schiste, lumière latérale et jour rasant au droit des colonnes.
		float couloir=smoothstep(-35.,-29.,p.z)*(1.-smoothstep(13.2,21.5,p.z));
		float puit=1.-smoothstep(2.,11.,length(vec2(p.x-6.,p.z-6.55)));
		float miroir=1.-smoothstep(2.,6.,length(vec2(p.x+5.4,p.z-3.441)));
		float taches=.426*tache+.289*grain+.285*patine;
		float limon=smoothstep(.552,.733,taches)*(.6+.363*grain);
		float faille=smoothstep(.68,.95,grain)*smoothstep(.46,.79,tache);
		vec3 pierre=ton*(.819+.837*puit+.289*miroir);
		pierre=mix(pierre,vec3(.039,.032,.058)*liss,.794*(1.-smoothstep(-2.,12.611,p.z)));
		pierre*=.63+.529*smoothstep(.17,.771,taches)-.444*limon-.414*faille;
		pierre*=1.-.41*smoothstep(8.7,10.,x);
		pierre*=.921+.147*smoothstep(.35,.76,patine);
		pierre+=vec3(.021,.017,.024)*(.293+.82*pow(abs(tache),3.7))*veine;
		pierre*=1.-.377*max(piqures,limon*.71);
		pierre+=vec3(.011,.043,.043)*miroir*(.469+.705*veine);
		pierre+=vec3(.039,.04,.05)*puit*(.571+grain*.481);
		pierre*=1.-.35*smoothstep(.38,.661,bris)*cassure_nef(dessin*.823+vec2(.031*grain+.111*patine));
		ton=mix(ton,pierre,couloir);
		ton*=1.-.343*smoothstep(7.11,9.93,x);
		ton*=1.-.5*dalle;
		ton+=vec3(.003,.002,.003)*patine;
		if(x<demi+.025 && p.z> -37. && p.y>.003){
			// Le fond d'émail porte l'ombre du visiteur et l'image brouillée de la voûte.
			vec2 projection=p.xz+(12.147-p.y)*reflect(-r,n).xz/max(.14,r.y);
			float bleu=texture(bruit,projection*vec2(.135,.057)+.137*relief).r;
			float eclair=smoothstep(.44,.691,bleu* .711+.73*veine-.19);
			ton=vec3(.035,.041,.045)*(.851+.417*relief)+vec3(.007,.011,.015)*eclair;
			if(p.y>.0091) {
				if(fil)ton=vec3(.343,.361,.373)*(.698+.627*relief);
				else ton=vec3(.084,.036,.027)*(.67+.489*relief);
			}
			ton*=mix(vec3(.591,.541,.642),vec3(1.),proche);
			ton*=1.-.383*piqures;
			float ombre=.57+.43*pow(abs(sin(p.z*.122-.83*p.x)),2.);
			ton+=vec3(.009,.013,.012)*eclair*(.631+.395*grain)*ombre;
			ton+=vec3(.014,.019,.027)*(.144+.856*ombre)*smoothstep(.086,.924,bleu);
			ton+=palette_nef(projection*.524,bleu)*f*(.082+.113*bleu);
			ton+=vec3(.016,.016,.018)*pow(1.-clamp(r.y,0.,1.),4.);
			float coulee=pow(abs(cos(p.x*3.1+.44*tache+.72*p.y)),4.01);
			ton+=vec3(.022,.031,.042)*coulee*(.364+.836*veine);
			float rasant=smoothstep(.767,1.,1.-r.y);
			ton=mix(ton,vec3(.021,.017,.024)+.021*relief,rasant*(.14+.6*(1.-proche)));
			ton*=1.-.29*dalle;
			float haut_jour=smoothstep(3.,7.1,oeil.y)*(1.-f);
			float nappe=1.-smoothstep(-27.,14.,p.z);
			vec3 etain=vec3(.047,.046,.069)*(.684+.416*relief)*(.62+.52*smoothstep(-11.,12.1,p.z));
			ton=mix(ton,etain,haut_jour*nappe*.718);
			ton+=vec3(.013,.015,.02)*haut_jour*eclair*smoothstep(-31.,-6.27,p.z);
		}
		// De fines inclusions de malachite bordent le ruban d’améthyste.
		// Le fond et les filets reçoivent le même jour que les fûts de verre.
		if(hiver*f>.0001 && p.z> -37. && x<9.97) {
			float place=hiver*f*(1.-smoothstep(8.7,10.,x));
			vec3 reflechi=palette_nef(p.xz*.78,relief);
			if(p.y>.003 && x<demi+.025) {
				float gerce=smoothstep(.62,.811,.51*veine+.25*tache+.24*grain);
				float coeur=smoothstep(.162,.843,.473*bris+.327*tache+.2*grain);
				float lueur=exp(-1.873*abs(p.z-.6-p.x*.125));
				vec3 email=mix(vec3(.017,.054,.023),vec3(.046,.142,.037),coeur);
				email*=.698+.527*relief+.17*grain-.594*gerce-.166*piqures;
				email=mix(email,vec3(.219,.037,.164)*(.533+tache*.886),lueur*.917);
				email+=reflechi*(.011+.043*veine+.017*patine+.052*exp(-.189*length(vec2(p.x-1.6,p.z-1.18))));
				if(p.y>.0091) {
					email=fil?vec3(.756,.68,.568):vec3(.133,.058,.191);
					email*=.697+.553*relief+.085*veine-.152*piqures;
					email+=reflechi*.018;
				}
				ton=mix(ton,email*(1.-.49*dalle),place);
			}else{
				float jointure=1.-smoothstep(.006,.045,abs(p.z-.596-.127*p.x));
				vec3 craie=vec3(.681,.656,.693)*(.81+.209*patine+.172*relief);
				craie+=reflechi*(.094+.209*veine);
				craie*=1.-.865*max(max(dalle,jointure),max(trou,joint))-.117*piqures;
				float debut_grille=p.x>0. ? -4.88 : -14.82;
				float balustre=length(vec2(x-4.565,mod(p.z-debut_grille+.8,1.6)-.8));
				if(abs(p.z-debut_grille-5.6)>6.2)balustre=1.;
				float ombre=1.-smoothstep(.091,.682,balustre);
				craie*=.686+.181*grain-.437*ombre-.231*smoothstep(.542,.78,veine);
				// Les verres des bords se poursuivent en dalle derrière le chancel.
				float retour=smoothstep(5.12,5.15,x);
				vec3 vitres=mix(vec3(.774,.221,.523),vec3(.862,1.287,.477),smoothstep(-2.,1.43,p.z));
				vitres=mix(vitres,vec3(.258,1.237,.475),smoothstep(3.8,5.96,p.z));
				vitres*=.724+.39*grain;
				vitres*=.24+.734*smoothstep(.036,.104,abs(sin(p.z*1.436+x*2.519+cos(1.661*x))));
				ton=mix(ton,mix(craie,vitres,retour*.88),place*.92);
			}
		}
	}else if(point<1.38 && p.y<11.38 && h>-.002 && p.z<40.){
		// Les reflets minces courent sur le basalte. À chaque taille plate
		// de l'octogone correspond une plage distincte d'éclairement.
		vec3 axe_lumiere=normalize(vec3(-.263*sign(p.x),.224,.944));
		float impact=max(0.,dot(n,axe_lumiere));
		float haut=smoothstep(4.55,4.619,h)*step(h,9.97);
		if(p.z>4.1 && h>5.746)haut*=.239;
		float ourlet=1.-clamp(dot(n,r),0.,1.);
		float bord=pow(ourlet,3.);
		float top=pow(max(0.,n.y),1.152);
		ton=vec3(.013,.012,.026)*(.53+.53*impact+haut*.942);
		ton+=vec3(.071,.071,.104)*(.427*impact+.573*impact*impact)*(.278+haut*.808);
		vec3 reflet=normalize(vec3(-.22*sign(p.x),.158,.911)+r);
		vec3 acier=normalize(vec3(.608*sign(p.x),.131,.695)+r);
		float vernis=pow(max(dot(n,reflet),0.),29.)+.487*pow(max(dot(n,acier),0.),33.);
		ton+=vec3(.104,.126,.159)*(vernis+.518*bord);
		ton*=1.-.32*smoothstep(.12,.922,-n.z);
		ton+=vec3(.078,.081,.132)*top;
		ton*=1.+.281*sin(1.911*h+3.018+2.318*p.x)*(.75+.31*patine);
		if(p.z>4.1 && h>1.17)ton*=.824+.243*veine;
		ton*=.643+1.137*luminance;
		ton*=(.542+.498*relief+.239*grain)*(.962+.122*patine);
		ton*=1.-.58*piqures;
		ton+=vec3(.093,.1,.152)*eclat;
		if(p.x<0. && p.z< -46.29 && abs(pied.x)<.532 && p.y<6.26 && abs(p.z+52.043)<.337){
			float poli=pow(max(0.,dot(n,normalize(vec3(.353,.012,.936)))),17.);
			ton+=vec3(.092,.114,.177)*poli*(.558+.582*veine);
			ton+=vec3(.247,.284,.316)*smoothstep(.713,.866,.47*patine+.53*grain);
		}
		ton*=.614+.41*smoothstep(.33,1.126,h);
		ton*=.522+.489*proche;
		ton+=vec3(.091,.123,.179)*pow(max(0.,n.y),2.412)*step(9.051,h);
		float blanc=smoothstep(5.718,5.861,h)*(1.-smoothstep(9.819,10.03,h));
		float face=step(0.,n.x*sign(p.x));
		ton*=mix(1.,.313+.415*blanc,f);
		ton+=f*(vec3(.042,.027,.063)+mix(vec3(.037,.013,.049),vec3(.167,.112,.166),face)*impact)*(.207+blanc*1.231);
		ton+=f*vec3(.198,.154,.119)*pow(max(0.,dot(n,normalize(vec3(-.386*sign(p.x),0.,.917)))),32.)*(.332+.521*veine+.224*grain);
		ton+=f*vec3(.285,.328,.257)*pow(ourlet,2.4);
		// Éclat étroit sur les pans de métal poli et cœur de basalte sous le cintre.
		float milieu=smoothstep(5.719,5.819,h)*(1.-smoothstep(9.80,9.999,h));
		float rampe=smoothstep(12.,38.,d);
		float coiffe=smoothstep(9.82,10.042,h)*(1.-smoothstep(10.937,11.169,h));
		ton*=mix(vec3(1.),vec3(.471,.518,.748)*(1.-.681*rampe)*(1.-.345*coiffe),f);
		ton+=f*vec3(.352,.271,.244)*(.751+.788*grain)*milieu*pow(max(0.,dot(n,normalize(vec3(-.698*sign(p.x),0.,.728)))),14.)*(1.-.815*rampe);
		ton-=min(ton*.478,vec3(.057,.044,.058))*f*coiffe;
		float chap=smoothstep(9.33,9.739,h)*(1.-smoothstep(10.428,10.81,h));
		float diademe=smoothstep(10.672,10.881,h)*(1.-smoothstep(11.296,11.38,h));
		float poli=pow(max(0.,dot(n,normalize(vec3(.147*sign(p.x),.285,.925)+r))),21.);
		ton*=1.-f*(.693*chap+.347*milieu);
		ton*=1.-.497*f*smoothstep(17.,29.,d);
		ton+=f*vec3(.197,.216,.176)*pow(ourlet,4.8)*(.559+.398*grain);
		ton+=vec3(.092,.123,.123)*f*diademe*(.081+.868*impact+.2*grain);
		ton+=vec3(.119,.135,.108)*f*chap*pow(ourlet,2.1);
		ton+=vec3(.086,.042,.024)*f*milieu*(.107+.717*grain);
		float replis=(1.-f)*smoothstep(3.21,6.37,oeil.y);
		float liseron=smoothstep(5.52,5.673,h)*(1.-smoothstep(5.928,6.286,h));
		ton*=1.-.376*replis;
		ton+=vec3(.088,.123,.141)*replis*poli*(.32+.847*veine);
		ton+=vec3(.161,.166,.18)*replis*pow(max(0.,n.y),2.412)*liseron*(.47+.488*grain);
		ton*=1.-.55*replis*(1.-smoothstep(-27.,6.38,p.z));
		// Dessus des tailloirs. Le liseré et les éclats suivent la normale de la pierre.
		float contour=smoothstep(.479,.557,ray);
		float lustrage=max(0.,dot(n,normalize(vec3(.228*sign(p.x),.655,.421)+r)));
		ton*=1.-.683*replis*max(0.,n.y);
		ton+=vec3(.113,.113,.144)*replis*poli*.391*(.313+.639*veine);
		ton+=vec3(.193,.233,.21)*replis*pow(lustrage,17.)*(.241+.716*grain)*contour;
		ton*=1.-.37*replis*smoothstep(.581,.73,relief)*smoothstep(.616,.786,grain);
		ton+=vec3(.023,.026,.031)*replis*pow(ourlet,3.)*grain;
		ton*=1.-.328*replis*smoothstep(5.55,5.71,h);
		ton+=vec3(.048,.059,.071)*replis*pow(max(0.,dot(n,normalize(vec3(-.701*sign(p.x),.343,.848)))),27.)*(.324+grain*.554);
		float disque=1.-smoothstep(.054,.138,abs(h-5.743));
		ton+=disque*vec3(.069,.071,.091)*replis*(.681+.572*patine)*pow(ourlet,2.4);
	}else if(p.z<=-36.452 && p.z>=-42.09 && abs(p.x)<6.319 && p.y<1.92){
		float haut=smoothstep(.071,.621,n.y);
		float angle=atan(abs(p.x)-1.813,p.z+42.);
		float taille=1.-smoothstep(.154,.815,fract((angle-.273)*7.70537));
		if(abs(p.x)<1.821)taille=smoothstep(.081,.45,mod(p.z, .5));
		float ran=texture(bruit,p.xz*.379+relief*.274).r;
		float lueur=smoothstep(.54,.91,relief*.375+.313*ran+.367*veine+.071*patine);
		float poli=smoothstep(2.07,4.28,length(vec2(abs(p.x)-1.813,p.z+42.)));
		ton=mix(vec3(.013,.015,.039),vec3(.051,.07,.124),haut);
		ton*=.621+.691*taille+.313*lueur;
		ton+=vec3(.133,.169,.219)*lueur*(.318+.641*taille)*poli*haut;
		ton*=1.-.494*piqures-.446*fissure;
		ton*=.822+.24*veine;
		if(haut<.4)ton+=vec3(.038,.044,.055)*(.37+.464*patine);
		if(poli>.2)ton+=vec3(.036,.051,.056)*poli*pow(veine,4.)*haut;
	}else if(p.z< -51.172 && p.y>1.672){
		float foyer=.357+.588*relief;
		float encoche=filet_nef(h/.292,.069);
		float joint=filet_nef(h/.534,.044);
		float pierre=abs(p.x);
		float baie=smoothstep(.866,1.041,abs(p.x));
		ton=mix(vec3(.022,.023,.047),vec3(.071,.077,.124),.029+.837*foyer);
		ton*=mix(vec3(1.),vec3(.804,.777,.796),smoothstep(.3,1.8,h));
		ton+=vec3(.011,.013,.017)*n.y;
		ton+=vec3(.014,.017,.031)*(1.-smoothstep(.019,1.185,abs(abs(p.x)-5.41)))*pow(1.-abs(n.y),2.);
		ton*=.637+1.482*luminance;
		ton+=vec3(.062,.066,.094)*pow(max(dot(n,normalize(vec3(.258,.153,.96)+r)),0.),33.)*step(3.13,abs(p.x));
		if(abs(n.y)<.79 && p.y>1.795){
			float voute=(1.-smoothstep(.211,.279,abs(pierre-2.449)))+
				(1.-smoothstep(.23,.275,abs(pierre-4.951)))+(1.-smoothstep(.232,.28,abs(pierre-7.683)));
			ton*=.894+.206*abs(n.z);
			ton+=vec3(.063,.061,.092)*exp(-1.65*abs(pierre-5.62))*smoothstep(-.1,1.5,h)*(.471+.689*grain);
			ton*=1.-.364*smoothstep(.61,1.,abs(n.x));
			ton*=1.-.51*(1.-smoothstep(.031,.297,abs(pierre-2.92)));
			ton*=1.-.39*(1.-smoothstep(.051,.265,abs(pierre-4.357)));
			ton*=1.-.444*(1.-smoothstep(.0,.357,h));
			ton=mix(ton,ton*(.781-.691*joint+.463*filet_nef((h-.041)/.534,.019)),voute);
			if(pierre<2.288 && (pierre>1.837 || pierre<1.339)){
				ton*=.746-.481*encoche+.328*filet_nef((h-.026)/.292,.028);
			}
			if(pierre>3.241 && pierre<4.061 && p.z> -56.941){
				float face=.144+.772*abs(n.z);
				ton=ton*(.316+.35*face);
				ton+=vec3(.097,.109,.163)*pow(max(0.,dot(n,normalize(vec3(.32,.021,1.)))),27.)*(.424+.73*veine);
				ton*=.764+.281*patine+.192*grain;
				ton*=1.+.322*filet_nef(h/1.125,.032);
			}
			if(pierre>1.33 && pierre<1.852){
				ton=mix(ton*.592,vec3(.037,.038,.061),smoothstep(.119,.317,luminance));
			}
		}
		if(abs(n.y)>.74 && p.y<2.01){
			float trait=max(filet_nef(p.z/2.037,.005),filet_nef(p.x/2.052,.005));
			ton=vec3(.041,.045,.071)*(.888+.231*foyer)*(.841+.261*relief);
			ton*=.48+.485*smoothstep(-56.932,-54.739,p.z);
			if(p.y>1.834)ton*=1.232;
			ton+=vec3(.008,.01,.013)*smoothstep(.241,.81,patine);
			ton*=1.-.39*trait;
			if(vitrine)ton+=vec3(.011,.148,.127);
			ton*=1.-.35*smoothstep(.54,.727,relief+.059*veine)*smoothstep(.581,.894,grain);
			ton+=vec3(.018,.021,.029)*(1.-smoothstep(0.,1.43,abs(p.z+54.09)))*(.53+.717*grain);
		}
		if(abs(p.x)<2.842 && h>.63){
			ton*=.909;
			if(luminance>.24)ton+=vec3(.019,.021,.036);
		}
		ton*=1.-.265*piqures-.295*fissure;
		ton*=.704+.312*baie;
		float pans=.384+.503*patine+.131*grain;
		ton=mix(vec3(.051,.057,.083)*pans,ton,.837+.143*smoothstep(.022,.777,h));
		float porte_lueur=exp(-length(vec2(abs(p.x)-5.29,h-1.144))*1.311);
		ton+=vec3(.068,.086,.084)*pans*porte_lueur;
		if(abs(n.y)<.8 && h<.137 && vitrine)ton+=vec3(.011,.096,.073);
		ton*=1.-.398*max(fissure,piqures*.719);
		if(max(0.,n.y)>.911 && h<.072){
			ton=mix(ton,vec3(.037,.045,.066),.275);
			ton*=1.-.389*fissure;
		}
		if(h<.13 && abs(n.z)>.738 && p.z> -54.391 && !vitrine)ton*=.622;
		if(p.z> -53.722 && p.z< -53.262 && p.y>1.805 && p.y<1.891 && abs(n.y)>.71) {
			float bordure=smoothstep(-53.697,-53.375,p.z);
			ton+=vec3(.039,.042,.063)*(.3+.81*bordure)*(.36+.92*veine);
		}
		if(h<.177 && abs(p.z+56.47)<.059)ton+=vec3(.034,.035,.057)*(.77+.618*grain);
		ton*=liss;
	}else{
		// Parement violet, légèrement usé contre les pieds de colonne.
		ton=vec3(.057,.061,.104)*(.784+.173*tache+.195*bris);
		float haut=smoothstep(.192,4.19,h);
		ton*=.39+.73*haut;
		if(abs(p.x)>9.86 && p.y<4.) ton=mix(ton,vec3(.091,.088,.148),smoothstep(.0,3.8,p.y));
		ton*=1.-.532*piqures-.334*fissure;
		ton*=.869+.23*patine;
		ton*=.687+.365*proche;
		if(abs(abs(p.x)-8.101)<.82 && abs(p.z+36.653)<.773 && p.y<1.184){
			ton=vec3(.026,.023,.042)*(.663+.5*relief);
			ton+=vec3(.021,.017,.043)*(max(n.y,0.)+pow(max(dot(n,normalize(vec3(.61,.331,-.362))),0.),14.));
			ton*=.513+.435*smoothstep(.028,.14,p.y);
		}
		ton*=1.-.719*filet_nef((38.2-p.z)/9.94,.002);
		if(p.y>10.229){
			float t=smoothstep(10.084,11.917,p.y);
			ton*=.654+.575*max(dot(n,normalize(vec3(-.1,.131,.867))),0.);
			ton+=f*(.012+.596*t)*vec3(.098,.067,.141)*max(n.z,0.);
			ton*=1.-f*(.748*smoothstep(14.,42.,d));
			ton*=1.-f*.537*max(0.,-n.y);
			ton+=f*vec3(.024,.037,.026)*(.18+.673*t);
		}else{
			ton+=f*vec3(.148,.089,.136)*haut;
		}
		ton*=liss;
	}
	if(abs(abs(p.x)-4.565)<.147 && p.y>.003 && p.y<1.82 && abs(p.z-(p.x>0. ? .72:-9.22))<5.737) {
		float reflet=pow(max(0.,dot(n,normalize(vec3(-.84*sign(p.x),.41,.626)+r))),21.);
		ton=vec3(.038,.024,.069)*(.66+1.516*luminance);
		ton+=vec3(.236,.176,.339)*reflet*(.61+patine*.39);
		ton+=vec3(.14,.08,.172)*max(0.,n.y)*f;
	}
	// Le dernier retour de la chapelle est encaissé sous la chaire.
	// La teinte gravée distingue le chanfrein du nez et le fond de la tresse.
	if(p.x<-.632 && p.x> -9.98 && p.y<1.799 && p.z< -43.49 && p.z> -54.4) {
		float grenaille=.69+.39*patine+.221*grain-.255*piqures-.163*fissure;
		if(p.y<.021 && n.y>.53) {
			float sillon=max(filet_nef(p.x/2.052,.007),filet_nef(p.z/2.037,.007));
			ton=vec3(.039,.036,.064)*(1.-sillon*.62)*(.68+.34*relief);
		}else{
			float pierre=smoothstep(.011,.397,luminance);
			float front=1.-.282*abs(n.x);
			ton=vec3(.069,.086,.137)*(.397+pierre*.659)*front;
			if(n.y>.41) ton*=.52+.22*sin(3.13*relief);
			if(p.x> -5.69 && p.z< -51. && p.z> -54.3 && p.x< -2.461 && p.y<1.761 && n.y>.24) {
				float chaux=grain*.24+veine*.419+relief*.341;
				ton+=vec3(.067,.093,.149)*pow(max(0.,dot(n,normalize(vec3(.172,.793,.583)))),7.)*chaux;
			}
			if(fil)ton=vec3(.011,.009,.021)*(.751+7.*luminance);
			if(vitrine)ton=vec3(.038,.107,.174);
			if(luminance>.296 && n.y>.23){
				ton+=vec3(.26,.294,.441)*smoothstep(.26,.64,luminance)*(.618+.51*veine);
			}
			ton*=.69+.438*smoothstep(-.041,.404,p.y);
			ton+=vec3(.057,.082,.141)*pow(max(0.,dot(n,normalize(vec3(.129,.76,.63)))),17.)*front;
		}
		ton*=grenaille;
	}
	// Le corps et le joint de chaque console prennent la couleur de la traverse.
	if(f>0. && p.y>7.72 && abs(p.x)>6.631 && p.z< -4.8 && p.z> -32.64){
		float retour=smoothstep(9.087,9.276,abs(p.x));
		float tirant=smoothstep(-8.361,-7.82,p.z);
		float debut=smoothstep(-16.313,-11.526,p.z);
		float corps=(.779+.367*patine)*(.23+.679*abs(n.z)+.076*abs(n.y));
		vec3 fonte=vec3(.029,.026,.057)*(.212+corps)*(.729+.553*debut);
		fonte+=vec3(.049,.04,.063)*debut*smoothstep(-.4,.611,n.y)*(.74+.478*grain);
		ton=mix(ton,fonte,retour*f);
		float ruban=smoothstep(.137,.669,-n.x*sign(p.x));
		float chant=mix(.373,.887,smoothstep(-.4,.84,n.z));
		vec3 filet=vec3(.349,.357,.413)*(.41+ruban*.657)*(.39+.76*chant)*(.799+.379*patine);
		ton=mix(ton,filet,f*tirant);
	}
	// Le front de la tribune s'efface derrière les derniers caissons de verre.
	if(f>0.)ton*=1.-f*.798*smoothstep(24.,49.,d);
	float fond=smoothstep(24.,73.,d);
	ton*=.898+.085*smoothstep(-6.,2.,p.z)+f*.103*(1.-smoothstep(11.,23.,d));
	ton=mix(ton,vec3(.041,.032,.066),.495*fond);
	if(attente>.0){
		float entree=1.-smoothstep(24.,54.,d);
		vec3 nuit=ton*vec3(.178,.174,.198)*entree;
		if(point<1.337 || abs(p.x)>9.331 || p.y>10.23){
			nuit+=vec3(.012,.009,.012)*entree*(.394+.527*grain);
		}
		nuit*=.788+.364*axe;
		nuit+=vec3(.007,.009,.013)*(1.-axe)*entree;
		float face=abs(dot(n,r));
		if(point<1.361 && h>.13){
			float olive=smoothstep(5.589,5.845,h)*(1.-smoothstep(6.371,6.419,h));
			float fuste=smoothstep(1.63,2.38,h)*(1.-smoothstep(4.466,4.59,h));
			float lamelle=pow(max(0.,dot(n,normalize(vec3(.228*sign(p.x),.058,.941)))),13.);
			nuit*=mix(.574,.882,smoothstep(4.506,4.613,h))*(1.-olive*.373);
			nuit+=entree*(.21+.53*veine+.17*grain)*vec3(.029,.032,.053)*lamelle*(.248+.621*fuste);
			nuit+=vec3(.004,.006,.013)*entree*pow(1.-clamp(face,0.,1.),2.);
		}
		if(p.y<.076 && p.z> -37. && abs(p.x)<demi && p.y>.003){
			nuit*=vec3(.517,.542,.589);
			float filet=(1.-smoothstep(.004,.121,abs(abs(p.x)-demi+.031)));
			float eclairage=pow(abs(cos(p.x*1.164+veine*.191)),4.01);
			if(p.y>.011){
				nuit=mix(nuit,fil?vec3(.062,.054,.047):vec3(.041,.019,.016),.847*entree);
				nuit*=.431+.791*smoothstep(16.1,27.127,p.z);
			}
			nuit+=vec3(.009,.014,.021)*(.115+.436*eclairage+.817*filet)*entree*(.64+.65*grain);
		}
		nuit+=vec3(.0067,.0066,.0063)*entree;
		if(p.y<.03 && abs(p.x)>demi)nuit*=vec3(.641,.681,.714);
		if(point<1.38 && h>4.5)nuit+=vec3(.0078,.0071,.0076)*entree*(.3+.89*smoothstep(.41,.961,n.z));
		nuit+=vec3(.028,.017,.026)*.58*(1.-smoothstep(.188,.778,abs(p.z-21.92)))*exp(-.171*abs(p.x));
		ton=mix(ton,nuit,attente);
	}
	return max(ton,vec3(.00045));
}

vec3 brume_du_seuil(vec3 p,vec3 e){
	float z=clamp((-56.831-e.z)/min(-.001,p.z-e.z),0.,1.);
	vec3 a=mix(e,p,z);
	float gaze=texture(bruit,a.xy*vec2(.136,.194)+vec2(0.,-.015)*TIME).r;
	float haut=smoothstep(3.977,6.764,a.y+.53*gaze);
	float ras=1.-smoothstep(1.534,2.742,a.y-.348*gaze);
	vec3 nuit=vec3(.0098,.0112,.0131);
	return nuit+vec3(.023,.026,.037)*haut+vec3(.051,.046,.078)*ras*(.381+.57*gaze);
}
