// Pierre, ferronnerie et émaux propres au niveau 20 de la tour du 001.
// Repère identique à la verrière. Aucun changement de profil ou de lumière
// de la promenade pour la grotte, les autres paliers ou les zones de surface.
#include "res://plateau/iris.gdshaderinc"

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
	float ray=length(pied);
	float point=max(abs(pied.x),abs(zcol));
	float etage=p.z< -42.?1.8:0.;
	float h=p.y-etage;
	float axe=1.-smoothstep(2.4,8.9,abs(p.x));
	float demi=2.915+1.942*smoothstep(13.13,18.42,p.z)*(1.-smoothstep(31.72,41.8,p.z));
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
			ton*=mix(.46,1.432,jour);
			ton*=1.-.531*(1.-smoothstep(.761,1.317,length(vec2(x-8.101,p.z+36.653))));
		}else{
			float rai=.5+.5*cos(p.z*.424+x*.311+.27*bris);
			ton*=.634+.456*rai+.178*smoothstep(1.,13.,p.z);
			ton+=vec3(.029,.031,.047)*rai*smoothstep(4.,8.,x);
		}
		ton*=liss*(.886+.251*relief)*(1.-.279*piqures-.552*fissure);
		ton*=1.-.686*joint-.097*rainure;
		ton*=1.-.61*trou;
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
				if(fil)ton=vec3(.444,.443,.419)*(.631+.427*relief);
				else ton=vec3(.088,.036,.029)*(.632+.52*relief);
			}
			ton*=mix(vec3(.591,.541,.642),vec3(1.),proche);
			ton*=1.-.383*piqures;
			float ombre=.57+.43*pow(abs(sin(p.z*.122-.83*p.x)),2.);
			ton+=vec3(.009,.013,.012)*eclair*(.631+.395*grain)*ombre;
			ton+=vec3(.017,.021,.029)*(.144+.856*ombre)*smoothstep(.086,.924,bleu);
			ton+=palette_nef(projection*.524,bleu)*f*(.082+.113*bleu);
			ton+=vec3(.016,.016,.018)*pow(1.-clamp(r.y,0.,1.),4.);
			float coulee=pow(abs(cos(p.x*3.1+.44*tache+.72*p.y)),4.01);
			ton+=vec3(.022,.031,.042)*coulee*(.364+.836*veine);
			float rasant=smoothstep(.767,1.,1.-r.y);
			ton=mix(ton,vec3(.021,.017,.024)+.021*relief,rasant*(.14+.6*(1.-proche)));
			ton*=1.-.29*dalle;
		}
		ton+=palette_nef(p.xz*.78,relief)*(.107+.064*axe)*f*hiver;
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
		ton*=.614+.41*smoothstep(.33,1.126,h);
		ton*=.522+.489*proche;
		ton+=vec3(.091,.123,.179)*pow(max(0.,n.y),2.412)*step(9.051,h);
		float blanc=smoothstep(5.718,5.861,h)*(1.-smoothstep(9.819,10.03,h));
		float face=step(0.,n.x*sign(p.x));
		ton*=mix(1.,.313+.415*blanc,f);
		ton+=f*(vec3(.042,.027,.063)+mix(vec3(.037,.013,.049),vec3(.167,.112,.166),face)*impact)*(.207+blanc*1.231);
		ton+=f*vec3(.198,.154,.119)*pow(max(0.,dot(n,normalize(vec3(-.386*sign(p.x),0.,.917)))),32.)*(.332+.521*veine+.224*grain);
		ton+=f*vec3(.285,.328,.257)*pow(ourlet,2.4);
	}else if(p.z<=-36.452 && p.z>=-42.09 && abs(p.x)<6.319 && p.y<1.92){
		float haut=smoothstep(.071,.621,n.y);
		float angle=atan(abs(p.x)-1.813,p.z+42.);
		float taille=1.-smoothstep(.15,.834,fract((angle-.273)*7.70537));
		if(abs(p.x)<1.821)taille=smoothstep(.081,.45,mod(p.z, .5));
		float ran=texture(bruit,p.xz*.379+relief*.274).r;
		float lueur=smoothstep(.54,.91,relief*.375+.313*ran+.367*veine+.071*patine);
		float poli=smoothstep(2.07,4.28,length(vec2(abs(p.x)-1.813,p.z+42.)));
		ton=mix(vec3(.013,.015,.039),vec3(.051,.07,.124),haut);
		ton*=.375+.858*taille+.23*lueur;
		ton+=vec3(.181,.209,.264)*lueur*(.264+.704*taille)*poli*haut;
		ton*=1.-.494*piqures-.446*fissure;
		ton*=.73+.24*veine;
		if(haut<.4)ton+=vec3(.027,.032,.039)*(.35+.393*patine);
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
		ton*=.633+1.528*luminance;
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
			ton=vec3(.044,.046,.069)*(.771+.363*foyer)*(.833+.344*relief);
			ton*=.48+.485*smoothstep(-56.932,-54.739,p.z);
			if(p.y>1.834)ton*=1.119;
			ton+=vec3(.008,.013,.018)*smoothstep(.241,.81,patine);
			ton*=1.-.39*trait;
			if(vitrine)ton+=vec3(.011,.097,.083);
		}
		if(abs(p.x)<2.842 && h>.63){
			ton*=.909;
			if(luminance>.24)ton+=vec3(.019,.021,.036);
		}
		ton*=1.-.265*piqures-.295*fissure;
		ton*=.704+.312*baie;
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
	if(p.y>8.17 && abs(p.x)>9.31 && p.z< -7.11 && p.z> -12.02){
		float dessous=1.-smoothstep(9.08,9.58,p.y-(p.z+7.61)*-.706);
		ton*=mix(vec3(.871,.931,1.04),vec3(.243,.177,.34),dessous);
	}
	float fond=smoothstep(24.,73.,d);
	ton*=.898+.085*smoothstep(-6.,2.,p.z)+f*.103*(1.-smoothstep(11.,23.,d));
	ton=mix(ton,vec3(.041,.032,.066),.495*fond);
	if(attente>.0){
		float entree=1.-smoothstep(19.,44.,d);
		vec3 nuit=ton*vec3(.214,.187,.212)*entree;
		if(point<1.337 || abs(p.x)>9.331 || p.y>10.23){
			nuit+=vec3(.013,.009,.009)*entree*(.394+.527*grain);
		}
		nuit*=.813+.352*axe;
		nuit+=vec3(.008,.012,.017)*(1.-axe)*entree;
		if(point<1.37 && h>4.621)nuit*=.73;
		if(p.y<.076 && p.z> -37. && abs(p.x)<demi && p.y>.003)nuit*=vec3(.474,.511,.501);
		nuit+=vec3(.0072,.0068,.0068)*entree;
		if(p.y<.076 && p.z> -37. && abs(p.x)<demi && p.y>.011){
			nuit=mix(nuit,fil?vec3(.038,.031,.031):vec3(.031,.015,.013),.944*entree);
		}
		ton=mix(ton,nuit,attente);
	}
	return max(ton,vec3(.00045));
}

vec3 brume_du_seuil(vec3 p,vec3 e){
	float z=clamp((-56.831-e.z)/min(-.001,p.z-e.z),0.,1.);
	vec3 a=mix(e,p,z);
	float gaze=texture(bruit,a.xy*vec2(.517,1.038)+vec2(0.,-.015)*TIME).r;
	float haut=smoothstep(3.977,6.764,a.y+.53*gaze);
	float ras=1.-smoothstep(1.534,2.742,a.y-.348*gaze);
	vec3 nuit=vec3(.0137,.0161,.0189);
	return nuit+vec3(.023,.026,.037)*haut+vec3(.054,.052,.095)*ras*(.243+.717*gaze);
}
