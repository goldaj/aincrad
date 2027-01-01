shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform int lieu=0;
uniform float soir=0.;
uniform bool ouverture=false;
uniform bool salle_du_trone=false;
uniform bool arene_002=false;
uniform float vent_roseaux=0.;
varying vec3 monde;
varying flat float couche;
#include "res://plateau/nef.gdshaderinc"

void vertex() {
	if(salle_du_trone && vantail_nef(UV2.y,round(UV2.x))){
		// Même angle depuis les deux yeux et depuis la passe d'ombres.
		float regard_z=MAIN_CAM_INV_VIEW_MATRIX[3].z+4501.;
		gonds_nef(VERTEX,NORMAL,UV2.y,regard_z);
	}
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	couche=round(UV2.x);
	if (vent_roseaux>0. && (couche==46. || couche==47.)) {
		float vague=sin(dot(monde.xz,vec2(.41,.216))+TIME*1.63);
		float rafale=.742+.264*sin(dot(monde.xz,vec2(.066,-.092))+TIME*.747);
		VERTEX.xz+=vent_roseaux*clamp(UV2.y,0.,1.)*rafale*vec2(.172*vague,.087*sin(monde.z*.82+TIME*2.07));
	}
	if (couche==26.) {
		float k=sin(TIME*4.83+monde.x*3.59+monde.z*2.71);
		float pointe=clamp(UV2.y,0.,1.);
		VERTEX.xz+=vec2(.044*k,.031*sin(TIME*7.61+monde.x))*pointe;
		VERTEX.y+=pointe*(.057*k+.041*sin(TIME*7.13+monde.x*14.));
	}
}

// Parement des murs et joints du sol. Les assises traversent les raccords du maillage.
vec3 joints(vec2 uv, bool appareil) {
	vec2 f=uv;
	if (appareil) f.x+=floor(f.y)*.5;
	vec2 centre=floor(f);
	vec2 bord=abs(fract(f)-.5);
	float d=.5-max(bord.x,bord.y);
	float marge=max(fwidth(d),.003);
	float ame=smoothstep(.002-marge,.012+marge,d);
	float relief=smoothstep(.011-marge,.027+marge,d);
	float rang=texture(bruit,(centre+.5)*.043).r;
	return vec3((.74+.45*rang)*(.34+.68*ame+.23*ame*(1.-relief)),relief,rang);
}

void fragment() {
	// En l'absence de brume locale, conserver le brouillard de la scène.
	FOG=vec4(0.);
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	vec3 teinte=COLOR.rgb;
	vec3 emission=vec3(0.);
	float rug=.78;
	float metal=0.;
	float ao=1.;
	float brillant=.35;
	float d=length(VERTEX);
	vec3 an=abs(n);
	bool sol=an.y>max(an.x,an.z);
	vec2 pos=sol? monde.xz : (an.x>an.z?monde.zy:monde.xy);
	vec2 dx=dFdx(pos);
	vec2 dy=dFdy(pos);
	vec3 axe=sol?vec3(1.,0.,0.):(an.x>an.z?vec3(0.,0.,1.):vec3(1.,0.,0.));
	vec3 up=sol?vec3(0.,0.,1.):vec3(0.,1.,0.);
	float variation=texture(bruit,pos*.09).r;
	float marbre=texture(bruit,pos*.556).r;
	float grain=texture(bruit,pos*3.37).r;
	vec2 relief=vec2(0.);
	if (ouverture) {
		// Jour du fond. Rivages montagneux atténués par la brume de la sortie.
		float poudre=texture(bruit,vec2(UV.x*.652,UV.y*.174)).r;
		float ligne=.26+.132*sin(UV.x*6.67+.1)+.153*poudre;
		float brume=smoothstep(ligne-.03,ligne+.16,UV.y);
		vec3 ciel=mix(vec3(.114,.27,.198),vec3(.99,.901,.69),brume);
		ciel=mix(ciel,vec3(.52,.81,.97),smoothstep(.48,1.,UV.y));
		float nuages=smoothstep(.55,.78,poudre*.81+.29*marbre);
		ciel=mix(ciel,vec3(1.,.992,.921),nuages*.55);
		float lointain=smoothstep(.403,.411,UV.y+.16*sin(UV.x*4.52)+.051*poudre);
		ciel=mix(ciel*vec3(.73,.88,.79),ciel,lointain);
		emission=ciel*mix(1.34,.66,soir);
		teinte=vec3(.01);
	} else if (couche==7. || couche==26.) {
		float flamme=couche==26.? (.83+.22*sin(TIME*5.42+monde.z*7.46)+.085*grain):1.;
		emission=teinte*flamme*(couche==26.? 2.71-.71*UV2.y:(lieu==0 ? .98:1.04));
		teinte*=.19;
	} else if (couche==10.) {
		float regard=pow(abs(dot(NORMAL,VIEW)),.83);
		emission=teinte*mix(.126,.774,regard)*(.861+.23*marbre);
		teinte*=.19+.23*regard;
		rug=.217;
		brillant=.327;
	} else if (couche==6. && lieu<0 && distance(monde.xz,vec2(160.,3930.))<94.) {
		// Verres de Taran. Le numéro de baie est constant sur une face,
		// y compris lorsqu’elle partage le mur avec une autre boutique.
		float variante=fract(round(UV2.y*16.)*.0625);
		float ouverte=1.-step(4.95,UV2.y);
		float cadre=1.-smoothstep(.0,.11,min(min(UV.x,1.-UV.x),min(UV.y,1.-UV.y)));
		float interieur=clamp(.19+.32*marbre+.55*UV.y,0.,1.);
		float incidence=clamp(1.-abs(dot(NORMAL,VIEW)),0.,1.);
		vec3 azur=mix(vec3(.019,.046,.048),vec3(.096,.174,.198),interieur);
		vec3 verre=mix(azur,teinte*.52,.31)+vec3(.23,.29,.315)*incidence*incidence;
		float lumiere=smoothstep(.15,.83,soir)*ouverte*step(.114,variante);
		float voile=.76+.216*interieur+.22*variation-.317*cadre;
		vec3 chaud=mix(vec3(.942,.257,.031),vec3(1.,.576,.174),.37*interieur+variante);
		teinte=mix(verre,chaud*.43,lumiere);
		emission=voile*lumiere*chaud*(.81+1.6*variante);
		brillant=.74;
		rug=.187+.14*grain;
	} else if (couche==6.) {
		// Lit de galets vu au travers des rides. Le miroir s'éclaircit vers
		// la rive en suivant la forme de la poche, sans carrelage de vagues.
		vec2 uv=monde.xz;
		float t=TIME*.036;
		vec2 courant=vec2(
			texture(bruit,uv*.223+vec2(.31*t,t)).r,
			texture(bruit,mat2(vec2(.71,.71),vec2(-.71,.71))*uv*.33-vec2(t,t*.47)).r)-.5;
		vec2 reflets=vec2(texture(bruit,uv*.763+courant*.31+vec2(t,-t)).r,
			texture(bruit,uv*.944+courant*.19-vec2(t*.4,t)).r)-.5;
		float profondeur=1.-smoothstep(.31,1.08,UV.y+.51*courant.x+.15*reflets.x);
		float caustique=pow(clamp(1.-6.7*abs(courant.x+.4*courant.y+reflets.x*.31),0.,1.),4.);
		vec2 lit=uv*.353+courant*.077+reflets*.032;
		Surface fond=scan(10.,lit,dx*.353,dy*.353);
		float ras=pow(1.-max(0.,dot(NORMAL,VIEW)),3.);
		vec3 bord=vec3(.132,.289,.218)*(.52+1.49*fond.albedo);
		vec3 profond=vec3(.018,.138,.152)*(.67+marbre*.57);
		teinte=mix(bord,profond,profondeur);
		teinte+=vec3(.054,.155,.13)*caustique*(1.-profondeur*.71);
		emission=vec3(.005,.061,.064)*(.28+.73*profondeur+.28*caustique)
				+vec3(.038,.063,.071)*ras*(.53+courant.x);
		brillant=.418;
		rug=.229+.16*abs(courant.x);
		relief=courant*.32+reflets*.224;
	} else if (couche==22.) {
		// Le cristal prend sa couleur dans l'épaisseur des facettes. Les arêtes
		// ne deviennent franches qu'en incidence rasante.
		float t=clamp(UV2.y,0.,1.);
		float ras=pow(1.-abs(dot(NORMAL,VIEW)),3.);
		float inclusion=smoothstep(.72,.86,grain*.44+marbre*.47+variation*.29);
		emission=teinte*(.09+.481*t+.216*ras+.067*inclusion);
		teinte*=.72+.41*inclusion;
		brillant=.53;
		rug=.214+.11*grain;
		metal=.176;
	} else if (couche==9. || couche==23. || couche==42. || couche==25.) {
		metal=couche==25.?.092:.313;
		rug=.26+.157*marbre;
		teinte*=.84+.32*grain;
		brillant=.52;
		float usure=smoothstep(.57,.846,.48*variation+.3*marbre+.33*grain);
		rug+=.127*usure;
		teinte*=1.-.264*usure;
		if(couche==25.) brillant=.284;
	} else if(couche==21.) {
		// Trame du drap et du passepoil, retirée en amont du moiré.
		vec2 f=UV*vec2(71.,93.);
		vec2 fondu=vec2(1.)-smoothstep(vec2(.12),vec2(.51),fwidth(f));
		vec2 fibres=sin(6.283*f)*fondu;
		teinte*=.72+.29*marbre+.28*grain+.091*(fibres.x+fibres.y);
		relief=vec2(.071)*fibres;
		rug=.895;
	} else if(lieu==-3 && (couche==8. || couche==27.)) {
		// Paille couchée en longueur et ardoise lisse à joints décalés.
		bool chaume=couche==27.;
		vec2 f=UV*vec2(17.,1.6);
		float fil=texture(bruit,f+marbre*.17).r;
		float brin=texture(bruit,f*.138+vec2(fil*.036,.05)).r;
		teinte*=chaume?.536+.653*fil+.43*brin:.769+.338*marbre+.092*grain;
		relief=chaume?vec2(.418*(fil-.5),.09*(brin-.5)):vec2(marbre-.5,grain-.5)*.29;
		rug=chaume?.844:.432;
	} else if(couche==5. && lieu==-3) {
		// Les plis du tronc se prolongent sur toute sa hauteur.
		vec2 ruban=pos*vec2(.427,.066)+vec2(.073*marbre,.043*variation);
		float liege=texture(bruit,ruban).r;
		float cannelure=texture(bruit,ruban*vec2(4.671,1.441)+liege*.142).r;
		float fibre=texture(bruit,ruban*vec2(18.14,4.246)).r;
		float ombre=1.-smoothstep(.187,.373,.56*cannelure+.293*liege+.14*fibre);
		teinte*=.414+.762*liege+.45*cannelure+.321*fibre-.39*ombre;
		relief=vec2(.661*(cannelure-.49)+.13*(fibre-.5),.126*(liege-.416));
		ao=.91-.419*ombre;
		rug=.738;
	} else if(couche==2.) {
		Surface bois=scan(0.,UV,dFdx(UV),dFdy(UV));
		teinte*=.55+2.2*dot(bois.albedo,vec3(.3,.57,.13));
		relief=bois.pente*.35;
		rug=.31+.44*bois.rugosite;
		ao=.43+.57*bois.cavite;
	} else if (couche==46. || couche==29. || couche==47.) {
		if(couche==47.) emission=.148*teinte;
		if(couche==29.) {
			Surface mousse=scan(8.,pos*.81,dx*.81,dy*.81);
			teinte*=.54+2.613*dot(mousse.albedo,vec3(.29,.55,.16));
			relief=mousse.pente*.57;
			ao=mousse.cavite*.79+.21;
			if(lieu==-3 && distance(monde.xz,vec2(-1344.,2935.))<18.) {
				float lumignon=smoothstep(.33,.86,.54*grain+.537*marbre);
				emission=vec3(.025,.227,.139)*(.115+lumignon*1.49);
				teinte*=vec3(.77,.94,1.);
			}
		}
		teinte*=.71+.29*marbre+.24*grain;
		rug=.72;
	} else {
		bool graviers=couche==24. && lieu==0;
		bool roc=couche==28. || couche==45. || graviers;
		bool appareil=couche==3.;
		bool dalle=couche==4.;
		float index=graviers ? 10. : 7.;
		float k=graviers ? .537 : (roc?.212:.124);
		Surface roche=scan(index,pos*k,dx*k,dy*k);
		// Conserver la strate continue sur les pans obliques. Les dalles et
		// culs-de-lampe ne paient pas les lectures des deuxième et troisième axes.
		if (roc && !graviers && qualite>=1 && d<29.) {
			vec3 poid=pow(an,vec3(3.));
			poid/=max(.001,poid.x+poid.y+poid.z);
			vec3 point=monde*k;
			vec3 px=dFdx(point);
			vec3 py=dFdy(point);
			float total=max(poid.x,max(poid.y,poid.z));
			float fondu=1.-smoothstep(20.,29.,d);
			if(poid.x>.018 && an.x<max(an.y,an.z)) {
				roche=transition(roche,scan(7.,point.zy,px.zy,py.zy),fondu*poid.x/(total+poid.x));
				total+=poid.x;
			}
			if(poid.y>.018 && !sol) {
				roche=transition(roche,scan(7.,point.xz,px.xz,py.xz),fondu*poid.y/(total+poid.y));
				total+=poid.y;
			}
			if(poid.z>.018 && an.z<max(an.x,an.y))
				roche=transition(roche,scan(7.,point.xy,px.xy,py.xy),fondu*poid.z/(total+poid.z));
		}
		float motif=dot(roche.albedo,vec3(.25,.55,.2));
		float patine=clamp(.554+motif*1.93,.493,1.52);
		teinte*=patine*(.715+.31*variation+.217*marbre+.12*grain);
		relief=roche.pente*(roc ? .73:.55);
		ao=.24+.76*roche.cavite;
		rug=.46+.37*roche.rugosite;
		if (appareil || dalle) {
			vec2 pas=appareil?vec2(1.48,.65):vec2(1.28,1.28);
			if(salle_du_trone && dalle && sol && abs(monde.x-2751.)<10.) pas=vec2(3.333,3.319);
			vec2 origine=pos/pas;
			if (lieu==1) origine+=.012*(marbre-.5);
			vec3 dessin=joints(origine,appareil);
			teinte*=dessin.x;
			if (lieu==2) {
				teinte*=appareil ? vec3(.794,.733,.77) : vec3(.81,.784,.733);
				if(appareil) {
					float base=1.-smoothstep(.85,1.02,UV2.y+.018*marbre);
					teinte=mix(teinte,teinte*vec3(.39,.55,.69),base);
					float liseret=1.-smoothstep(.012,.034,abs(UV2.y-1.024));
					teinte=mix(teinte,vec3(.564,.361,.125),liseret);
					float bande=abs(UV2.y-.873);
					float rainure=abs(abs(fract(pos.x*.633)-.5)*1.58+bande*2.85-.432);
					float net=1.-smoothstep(14.,42.,d);
					float bordure=(1.-smoothstep(.017,.041+fwidth(rainure),rainure))*net;
					float filet=1.-smoothstep(.004,.012,abs(bande-.117));
					teinte=mix(teinte,vec3(.416,.268,.096),max(filet,bordure)*step(bande,.144));
					teinte*=.594+.406*smoothstep(.689,.87,UV2.y);
					teinte*=1.-.236*smoothstep(3.21,3.717,UV2.y);
				} else {
					// Ponctuation discrète des intersections du dallage.
					vec2 dd=abs(fract(origine+.5)-.5);
					float taille=dd.x+dd.y;
					float ligne=abs(taille-.078);
					float net=1.-smoothstep(10.,23.,d);
					teinte=mix(teinte,vec3(.073,.124,.174),net*(1.-smoothstep(.08,.094,taille)));
					teinte=mix(teinte,vec3(.42,.274,.104),net*(1.-smoothstep(.004,.014,ligne)));
					teinte*=.917+dessin.z*.138;
				}
			} else {
				if(appareil && lieu>=0) {
					float pied=1.-smoothstep(.691,1.56,UV2.y);
					float ombre=1.-smoothstep(.664,.874,UV2.y);
					teinte*=mix(vec3(1.),vec3(.46,.656,.468),pied*(.538+.64*marbre));
					teinte*=1.-.47*ombre;
				}
				float moisissure=smoothstep(.592,.78,.62*variation+.38*marbre+.121*grain);
				teinte*=mix(vec3(.918,.953,.884),vec3(.443,.594,.288),moisissure*(lieu<0?.194:.85));
			}
			ao*=.51+.49*dessin.y;
			vec2 bord=fract(origine)-.5;
			relief+=step(abs(bord.yx),abs(bord.xy))*sign(bord)*.325*(1.-dessin.y);
			if (lieu==1) {
				float lichen=smoothstep(.568,.827,.57*variation+.44*marbre+.121*grain);
				teinte=mix(teinte,vec3(.156,.237,.067),lichen*.513);
				float cassure=abs(sin(dot(pos,vec2(.813,1.683))+.822*marbre+.22*variation+.13*grain));
				teinte*=1.-.53*(1.-smoothstep(.005,.046+fwidth(cassure),cassure))*smoothstep(.51,.68,dessin.z);
			}
			rug-=.18*float(dalle);
		}
		if (roc) {
			float h=monde.y+.186*monde.x+.213*monde.z;
			float strate=sin(h*7.68+3.46*marbre+.88*grain+6.84*variation);
			float fil=smoothstep(.79,.99,strate)*smoothstep(.36,.78,variation+.23*grain);
			teinte=mix(teinte,vec3(.694,.549,.371),fil*(graviers?.054:.185));
			if(couche==45.) {
				float sillon=sin(monde.y*24.+6.*grain+11.*marbre);
				teinte*=vec3(1.02,1.068,1.106)*(.934+.081*sillon);
				relief*=.77;
				emission=teinte*vec3(.035,.047,.061);
			}
			if (!graviers) {
				float oxyde=smoothstep(.47,.81,.76*variation+.24*marbre+.15*grain);
				teinte*=mix(vec3(.74,.831,.87),vec3(1.09,.907,.74),oxyde);
			}
			teinte*=mix(vec3(.74,.749,.821),vec3(1.3,1.17,1.07),marbre);
			float humide=smoothstep(.537,.777,.61*variation+.39*marbre+.117*grain);
			rug=mix(rug,.275,humide*.874+float(couche==45.)*.085);
			brillant=.306+.234*humide;
			if(couche==45.) {
				brillant=.19+.096*humide;
				rug=max(.412,rug);
			}
			if (graviers) {
				float terre=smoothstep(-1393.,-1363.,monde.z);
				Surface sable=scan(11.,pos*.313,dx*.313,dy*.313);
				float depot=smoothstep(.36,.74,variation*.72+marbre*.47+.081*grain);
				teinte=mix(teinte,sable.albedo*vec3(1.34,1.652,1.758),.71*depot);
				relief=mix(relief,sable.pente*.44,depot);
				rug=mix(rug,.632,depot*.74);
				float flaque=smoothstep(.794,.887,.643*variation+.53*marbre+.062*grain);
				teinte*=1.-.46*flaque;
				relief=mix(relief,vec2(grain-.5,marbre-.5)*.069,flaque);
				rug=mix(rug,.19,flaque);
				teinte=mix(teinte,vec3(.262,.141,.064)*patine,terre*.76);
			}
		}
	}
	if(salle_du_trone && !ouverture) {
		vec3 p=monde-vec3(2751.,87.42,-4501.);
		vec3 e=CAMERA_POSITION_WORLD-vec3(2751.,87.42,-4501.);
		// Le mobilier, ses pierres serties et le cuivre du dossier gardent leurs propres matériaux.
		float meuble=(1.-smoothstep(2.42,2.77,abs(p.x)))*smoothstep(-51.116,-50.537,p.z)*(1.-smoothstep(-46.06,-45.46,p.z))*smoothstep(1.812,1.862,p.y);
		float hall=(1.-smoothstep(9.92,10.43,abs(p.x)))*(1.-smoothstep(42.77,43.32,p.z))*smoothstep(-57.719,-57.,p.z);
		meuble*=1.-max(jour_nef(e).x,smoothstep(21.,52.,d));
		hall*=1.-meuble;
		if(hall>0.){
			vec3 peint=nef_matiere(p,n,e,couche,COLOR.rgb);
			emission=mix(emission,peint,hall);
			teinte=mix(teinte,peint*.226,hall);
			metal*=1.-hall;
			brillant*=1.-.94*hall;
			rug=mix(rug,.78,hall);
			float extinction=jour_nef(e).x*smoothstep(26.,58.,length(e-p));
			FOG=vec4(vec3(.00688,.00774,.00652),extinction*hall);
		}
		// Pénombre de la galerie au-delà des vantaux. Elle se dissipe au franchissement.
		if(e.z> -59.02 && e.z< -26.91 && p.z< -56.661 && abs(e.x)<10.) {
			float fondu=smoothstep(-59.,-56.77,e.z)*(1.-smoothstep(-41.,-26.91,e.z))*(1.-smoothstep(-57.33,-56.661,p.z));
			emission=mix(emission,brume_du_seuil(p,e),fondu);
			teinte*=1.-fondu;
			metal*=1.-fondu;
			brillant*=1.-fondu;
			FOG=vec4(brume_du_seuil(p,e),fondu);
		}
		if(vantail_nef(UV2.y,couche)){
			emission=bronze_nef(p,n,COLOR.rgb,couche,grain,marbre,UV2.y);
			teinte=emission*.131;
			brillant=.119;
			metal=.134;
			rug=.641;
			FOG=vec4(.0);
		}
		if(e.z>39. && e.z<74. && abs(e.x)<14. && p.z>40.){
			float presence=smoothstep(39.,44.,e.z)*(1.-smoothstep(65.,74.,e.z));
			if(couche==26.) {
				emission=vec3(1.894,1.062,.137)*(.878+.266*grain);
				teinte*=.337;
			}else if(!vantail_nef(UV2.y,couche) && p.z>42.906 && p.z<56.11) {
				float tour=smoothstep(42.906,43.32,p.z)*presence;
				float poix=1.-.866*tour;
				vec3 pierre=vec3(.132,.082,.041)*(.459+.284*marbre+.199*grain);
				float bord=exp(-.592*length(vec2(abs(p.x)-2.613,p.y-3.738)));
				float arche=(1.-smoothstep(43.591,44.36,p.z))*smoothstep(3.437,5.291,p.y);
				pierre*=.446+.41*bord;
				pierre+=vec3(.785,.389,.132)*bord*exp(-.452*abs(p.z-43.561));
				pierre*=1.-.439*arche;
				if(p.y<.153)pierre*=.51;
				if(couche==9.)pierre*=1.53;
				teinte*=poix;
				metal*=poix;
				brillant*=poix;
				emission*=poix;
				emission+=pierre*tour;
			}
			emission+=braises_nef(p,e,TIME)*presence;
		}
	}
	// Jour diffus de l'oculus et de la corniche, avec le reflet large de l'anneau
	// au sol. Sa portée n'est pas liée à l'activation des petites lampes proches.
	if(arene_002) {
		vec2 local=monde.xz-vec2(1320.,4270.);
		float rayon=length(local);
		float y=monde.y-87.4;
		if(rayon<66.38 && couche!=7. && couche!=26.) {
			float au_bord=smoothstep(48.,61.,rayon);
			float front=max(0.,dot(n.xz,-local/max(.1,rayon)));
			vec3 indirect=vec3(.132,.195,.272)*(.42+.74*front+.24*abs(n.y));
			indirect+=vec3(.274,.166,.064)*au_bord*(.16+.84*smoothstep(2.,9.2,y));
			emission+=teinte*indirect;
			if(n.y>.79 && y<.21) {
				vec3 r=reflect(normalize(monde-CAMERA_POSITION_WORLD),n);
				float proj=length(local+r.xz*(12.2/max(.075,r.y)));
				float flou=.85+1.85*grain;
				float reflet=1.-smoothstep(.2,flou+.7,abs(proj-9.78));
				reflet+=.97*(1.-smoothstep(2.,4.5+flou,proj));
				float halo=1.-smoothstep(4.,25.,rayon);
				float filet=1.-smoothstep(0.,7.4,abs(rayon-32.51));
				emission+=vec3(.44,.84,.96)*reflet*(.041+.105*marbre);
				emission+=teinte*vec3(.75,.92,1.)*(.46*halo+.14*filet);
				rug=min(rug,.28+.16*marbre);
			}
			if(couche==9. || couche==23.) emission+=teinte*(.198+.106*marbre);
			if(couche==25.) emission+=teinte*vec3(.11,.18,.21);
		}
	}
	if(lieu<0 && distance(monde.xz,vec2(160.,3930.))<94.) {
		if(couche==7.) emission*=.358+2.42*soir;
		// Éclat des réverbères sur les outils et griffures du métal poli.
		if(couche==42. && distance(monde.xz,vec2(182.,3916.))<4.) {
			vec3 r=reflect(normalize(monde-CAMERA_POSITION_WORLD),n);
			vec3 feu=normalize(vec3(188.153,6.86,3909.608)-monde);
			float reflet=pow(clamp(dot(r,feu),0.,1.),13.);
			emission+=vec3(.923,.478,.189)*soir*(.086+.28*max(dot(n,feu),0.)+1.635*reflet);
			rug=.156+.148*grain;
			metal=.676;
		}
	}
	if(lieu==-3 && (couche==7. || couche==22.) && distance(monde.xz,vec2(3200.,1900.))<16.) {
		float coeur=.5+.5*sin(TIME*2.15);
		emission+=vec3(.039,.482,1.)*(.105+1.79*coeur*coeur);
	}
	vec3 perturbe=axe*relief.x+up*relief.y;
	perturbe-=n*dot(n,perturbe);
	NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*perturbe*(1.-smoothstep(19.,64.,d)));
	ALBEDO=teinte;
	AO=ao;
	AO_LIGHT_AFFECT=.68;
	ROUGHNESS=rug;
	METALLIC=metal;
	SPECULAR=brillant;
	EMISSION=emission;
}
