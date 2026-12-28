shader_type spatial;
render_mode diffuse_burley, specular_schlick_ggx;
#include "res://rendu/matiere.gdshaderinc"
#include "res://rendu/air.gdshaderinc"
#include "res://rendu/vent.gdshaderinc"
uniform float vent=1.;
uniform sampler2D bruit : filter_linear_mipmap,repeat_enable;
uniform float plein_detail = 0.;
uniform float pied_lac;
uniform float pied_ravin;
varying vec3 monde;
varying flat float couche;

void vertex() {
	monde=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;
	couche=round(UV2.x);
	if (couche==46. && UV2.y>=24. && UV2.y<24.5) {
		// Feuillage du genévrier, attaches fixes dans les fourches.
		vec2 biais=oscillation(monde,UV2.y-24.,vent,TIME);
		VERTEX.xz+=biais;
		monde.xz+=biais;
	}
}

// Deux tailles de grain distinctes. Les joints de sédimentation restent en
// place au changement de plaque et hors de la zone de relief rapproché.
void fragment() {
	vec3 n=normalize(mat3(INV_VIEW_MATRIX)*NORMAL);
	vec3 oeil=CAMERA_POSITION_WORLD-monde;
	float loin=length(oeil);
	float distance_detail=max(.0,loin-plein_detail);
	vec3 pierre=COLOR.rgb;
	vec3 uvw=monde*.632;
	vec2 repere=monde.xz+monde.y*vec2(.31,-.724);
	float dessin=texture(bruit,repere*.132).r;
	float tache=texture(bruit,repere*.462).r;
	float sol=texture(bruit,monde.xz*.043).r;
	EMISSION=vec3(.0);
	float lichen=smoothstep(.706,1.103,.45*dessin+.63*tache+.21*sol+.319*max(.0,n.y));
	float strate=monde.y+.064*monde.x-.112*monde.z+.362*dessin+.064*tache;
	float faille=texture(bruit,vec2(.097*dot(monde.xz,vec2(.68,.732)),strate*.991)).r;
	float erosion=smoothstep(.513,.949,faille);
	float humide=.0;
	float ao=1.;
	float brillant=.236;
	float rugueux=.816;
	bool roc=couche==28.;
	bool ombre=couche==8.;
	// À l'ouest, le grès est déjà débité et chanfreiné, sans parement.
	bool lauze=couche==20. && monde.x<.0;
	bool calcaire=couche==20. && monde.x>4842. && monde.z< -1641. && monde.z> -2110.;
	bool metal=couche==9. || couche==23.;
	bool plante=couche==46. || couche==47. || couche==5. || couche==29.;
	if (roc || ombre) {
		// De fines traces d'eau épousent la pente sans modifier l'aplomb.
		humide=smoothstep(.644,.87,texture(bruit,monde.xz*.97+monde.y*.079).r*.86+.32*dessin);
		humide*=1.-smoothstep(.15,.83,abs(n.y));
		humide*=.62+.38*float(ombre);
		bool versant=monde.x< -1042. && distance(monde.xz,vec2(-1238.,2508.))<172.;
		if (versant) {
			// Rēzeru. Ardoise et grès ferrugineux mis à nu jusqu'à la brèche.
			lichen=.0;
			humide=.0;
			float strate_seche=monde.y*2.661-monde.x*.426+monde.z*.26+.371*dessin;
			float oxyde=smoothstep(.86,1.,sin(strate_seche*3.13+.137*tache));
			pierre*=mix(vec3(1.),vec3(1.295,.927,.638),oxyde*.83);
		}
		if (roc && abs(UV2.y-22.)<.5) {
			// Le pendage court le long de la lèvre. Les plaques rompues n'ont
			// ni axe de projection propre, ni changement de grain à leur pied.
			vec2 qs=monde.xz*mat2(vec2(.838,.545),vec2(-.545,.838));
			float pli=monde.y+.186*qs.x-.237*qs.y+.323*dessin+.049*tache;
			float ruban=sin(pli*3.431+1.794*sol+.22*tache);
			float grain=texture(bruit,vec2(.132*qs.x+.072*qs.y,.428*pli)).r;
			float craie=smoothstep(.763,.976,ruban)*smoothstep(.372,.894,grain);
			float veine=smoothstep(.827,.976,-ruban)*smoothstep(.405,.79,grain+.24*tache);
			float joint=abs(sin(.693*qs.x+.339*qs.y+.457*monde.y+.796*dessin));
			float crevasse=(1.-smoothstep(.009,.058,joint))*smoothstep(.387,.946,grain+.219*dessin);
			pierre*=mix(vec3(.804,.87,.976),vec3(1.217,1.112,.946),grain);
			pierre*=1.-.49*veine-.684*crevasse;
			pierre=mix(pierre,vec3(.692,.556,.357),craie*.421);
			float tiges=smoothstep(.479,.878,.557*sol+.317*dessin+.219*tache+.169*n.y);
			lichen*=.196+.754*tiges;
			pierre*=1.+.291*smoothstep(.819,.971,tiges);
			erosion*=.694;
			humide*=.628;
			brillant+=.167*craie;
		}
		if (roc && abs(UV2.y-21.)<.5) {
			// Les aiguilles portent un filet ocre dans le lit gris-bleu.
			// Continuité entre les fragments. Liseré en retrait dans les mousses.
			float banc=monde.y+.516*monde.x-.227*monde.z+.212*dessin+.067*tache;
			float ruban=banc*3.415+.348*sin(banc*1.152)+1.618*sol;
			float poudre=smoothstep(.231,.655,tache+.371*dessin-.182);
			float fil=smoothstep(.914,.992,sin(ruban))*poudre;
			float oxyde=smoothstep(.445,.951,sin(ruban+.396))*poudre;
			float paillette=smoothstep(.933,.999,sin(2.131*ruban+.447*tache))*poudre;
			lichen*=.462+.389*max(.0,n.y);
			erosion*=.47;
			humide*=.279;
			pierre*=mix(vec3(1.),vec3(1.639,1.091,.724),oxyde);
			pierre=mix(pierre,vec3(.746,.564,.298)*(.664+.431*dessin),fil*.719);
			pierre*=1.+.267*paillette;
			brillant+=.32*paillette+.169*fil;
			rugueux-=.263*paillette+.237*fil;
		}
		if (roc && UV2.y>15.5 && UV2.y<17.5) {
			// Rives des deux sauts. La limite humide suit la nappe locale,
			// y compris sur les petits blocs entre les gerbes.
			bool lave=UV2.y>16.5;
			float niveau=lave ? pied_ravin : pied_lac;
			float trace=monde.y-niveau-.123*(tache-.461)-.166*(dessin-.476);
			float bain=1.-smoothstep(.082,.356,trace);
			humide=max(humide,.905*bain);
			if (lave) {
				float fer=smoothstep(.457,.724,.69*tache+.44*sol+.14*faille-.13);
				pierre*=mix(vec3(.862,.914,.934),vec3(1.46,.913,.597),fer);
				lichen*=.422*(1.-bain);
				pierre*=.76+.224*smoothstep(-.123,.337,sin(dot(monde.xz,vec2(4.53,7.36))+7.58*sol+.317*monde.y));
			} else {
				float veine=monde.y*11.74+.379*monde.x-.227*monde.z+1.733*dessin+.29*tache;
				float sec=smoothstep(.681,.916,sin(veine))*smoothstep(.17,.61,tache);
				pierre*=mix(vec3(1.06,1.023,.861),vec3(1.172,.923,.713),sec);
				lichen*=.534*(1.-bain);
				erosion*=.593;
			}
			float ecume=smoothstep(.36,.88,texture(bruit,repere*1.78+vec2(.082,-.095)*TIME).r);
			EMISSION=vec3(.083,.153,.162)*ecume*bain*(1.-.661*soir);
		}
		vec3 facies=vec3(.832,.925,1.051)*(.68+.69*dessin+.364*tache);
		pierre*=facies*mix(1.,.51,erosion)*mix(1.,.724,humide);
		rugueux-=.523*humide;
		brillant+=.542*humide;
		if (ombre) {
			lichen=.0;
			brillant=.012;
			rugueux=.987;
			pierre*=.766;
		}
	} else if (metal) {
		rugueux=.466+.23*tache;
		brillant=.794;
		METALLIC=.37;
		lichen=.0;
	} else if (plante) {
		lichen=.0;
		if (couche==5. && abs(UV2.y-25.)<.5) {
			vec2 ec=UV*vec2(.773,.454);
			vec3 fibre=texture(pigments,vec3(ec,1.)).rgb;
			pierre*=mix(vec3(.859),vec3(3.783,3.416,3.032)*fibre,.843);
			vec2 grain=texture(normales,vec3(ec,1.)).xy*2.-1.;
			NORMAL=normalize(NORMAL+.257*vec3(grain.x,grain.y,.0));
			EMISSION=pierre*.127*(1.-.813*soir);
		}
		if (couche==46. && UV2.y>=24. && UV2.y<24.5) {
			// Couronne basse au bord de la roche. Les pousses tournées vers
			// le haut se détachent aussi sous la lumière diffuse de la voûte.
			NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*vec3(.0,.429,.0));
			float pointe=smoothstep(24.,24.05,UV2.y);
			pierre*=mix(vec3(.763,.877,.972),vec3(1.088,1.036,.93),pointe);
			EMISSION=pierre*(.197+.128*pointe)*(1.-.721*soir);
			rugueux=.724;
		}
		if (couche==46. || couche==47.) {
			BACKLIGHT=pierre*.282;
			// Donner aux pétales un peu de lumière jusque sous le surplomb.
			if (couche==47.) EMISSION=pierre*.285*(1.-.64*soir);
		}
	} else {
		uvw*=lauze ? .89 : (calcaire ? .776 : 2.26);
		if (calcaire) {
			// Les claveaux sont taillés chacun dans une pierre unique.
			float lit=monde.y*21.62+monde.x*1.72-monde.z*.58+1.671*dessin+.76*tache;
			float eclat=smoothstep(.864,.993,sin(lit))*smoothstep(.238,.632,tache);
			float trace=smoothstep(.48,.831,.78*sol+.42*dessin);
			pierre*=mix(vec3(1.13,1.067,.956),vec3(.764,.831,.911),trace);
			pierre*=1.+.14*eclat;
			lichen*=.214+.852*max(.0,n.y);
		}
		if (lauze) pierre*=vec3(1.09,1.05,.987);
		pierre*=(.73+.36*dessin+.187*tache);
		lichen*=.52;
	}
	vec3 sphaigne=vec3(.174,.238,.063)*(.76+.57*sol);
	pierre=mix(pierre,sphaigne,lichen*.813);
	vec3 dx=dFdx(uvw);
	vec3 dy=dFdy(uvw);
	if (!plante && !metal && distance_detail<102.) {
		float part=1.-smoothstep(21.,102.,distance_detail);
		vec3 poids=n*n;
		poids*=poids*poids;
		poids/=max(.001,poids.x+poids.y+poids.z);
		float source=(roc || ombre) ? 7.+step(.55,lichen) : ((lauze || calcaire) ? 7. : 9.);
		vec3 st=uvw;
		if (qualite>1 && distance_detail<6.) {
			float relief=.014*(1.-smoothstep(1.45,6.,distance_detail));
			vec3 dir=oeil/max(.01,loin);
			if (poids.y>.45) st.zx=creuser(source,st.zx,dx.zx,dy.zx,dir.zx,relief);
			else if (poids.z>.45) st.xy=creuser(source,st.xy,dx.xy,dy.xy,dir.xy,relief);
			else st.yz=creuser(source,st.yz,dx.yz,dy.yz,dir.yz,relief);
		}
		Surface a=scan(source,st.yz,dx.yz,dy.yz);
		Surface b=scan(source,st.zx,dx.zx,dy.zx);
		Surface c=scan(source,st.xy,dx.xy,dy.xy);
		vec3 motif=poids.x*a.albedo+poids.y*b.albedo+poids.z*c.albedo;
		float occlusion=dot(poids,vec3(a.cavite,b.cavite,c.cavite));
		vec3 accent=poids.x*vec3(0.,a.pente)+poids.y*vec3(b.pente.y,0.,b.pente.x)+poids.z*vec3(c.pente,0.);
		accent-=n*dot(n,accent);
		pierre*=mix(vec3(1.),.416+2.71*motif,part*(calcaire ? .561 : .837));
		NORMAL=normalize(NORMAL+mat3(VIEW_MATRIX)*accent*(part*(lauze ? .543 : (calcaire ? .412 : .957))));
		ao=mix(1.,.531+.469*occlusion,part);
	}
	// La lumière chute dans l'épaisseur des deux porches, y compris sur
	// les pans rocheux qui empiètent sur le fond de la niche.
	if (monde.x< -250. && monde.z< -1336. && monde.z> -1724.) {
		bool haut=monde.z< -1518.;
		vec3 seuil=haut ? vec3(-283.,21.8,-1701.) : vec3(-441.,3.45,-1360.);
		vec3 p=monde-seuil;
		float entree=haut ? p.z : -p.z;
		float bord=length(vec2(p.x*.219,max(.0,p.y-1.42)*(haut?.362:.241)));
		float creux=(1.-smoothstep(.72,1.36,bord))*smoothstep(-2.6,4.2,entree);
		if ((roc || ombre) && distance_detail<36. && bord<2.1) {
			// Les filets naissent dans des fentes fixes, les seuls éclats
			// mobiles descendent sur les parties verticales déjà mouillées.
			vec2 joint=vec2(dot(p.xz,vec2(1.307,.782))+.083*tache,.101*p.y+.037*p.x);
			float trace=smoothstep(.633,.831,texture(bruit,joint).r+.091*dessin);
			float eau=trace*(1.-smoothstep(.12,.42,abs(n.y)))*(1.-smoothstep(8.,36.,distance_detail));
			float goutte=texture(bruit,vec2(joint.x,1.56*p.y+TIME*.492)).r;
			float reflet=eau*smoothstep(.689,.926,goutte);
			pierre=mix(pierre,pierre*vec3(.39,.55,.72),eau);
			rugueux=mix(rugueux,.198,eau);
			brillant=mix(brillant,.726,eau);
			EMISSION=vec3(.076,.124,.144)*reflet*(1.-creux);
		}
		if(couche==29.) {
			float sporanges=texture(bruit,monde.xy*6.28).r;
			pierre*=.467+.691*sporanges+.433*dessin;
			EMISSION=vec3(.016,.023,.005)*sporanges;
		}
		if(couche==46.) {
			float bordure=texture(bruit,monde.xy*1.912).r;
			pierre*=.763+.514*bordure;
			EMISSION+=pierre*vec3(.109,.181,.122)*(.692+.32*bordure);
		}
		// La face tournée vers le jour garde de minces reflets froids,
		// même sur la pierre profonde. Les creux restent dans la pénombre.
		if (couche==5.) {
			// Écorce sur la grosse racine, dans le sens de la fibre.
			vec2 ec=UV*vec2(.781,.476);
			vec3 ecorce=texture(pigments,vec3(ec,1.)).rgb;
			pierre*=mix(vec3(.71,.76,.827),vec3(3.783,3.416,3.032)*ecorce,.788);
			pierre+=vec3(.039,.022,.008)*(.53+.81*tache);
			vec2 grain=texture(normales,vec3(ec,1.)).xy*2.-1.;
			NORMAL=normalize(NORMAL+.318*vec3(grain.x,grain.y,.0));
		}
		if (roc || ombre) {
			float front=1.-smoothstep(6.6,15.2,abs(p.x));
			float poli=1.-smoothstep(.056,.714,p.y);
			float vive=smoothstep(.719,.967,tache+.26*dessin);
			if (haut) {
				float fil=sin(p.y*9.39-p.x*.721+1.336*tache+.27*p.z);
				float depot=smoothstep(.537,.963,fil)*vive;
				pierre*=mix(vec3(1.043,1.015,.951),vec3(1.382,1.293,1.117),depot*front);
			}
			if (roc && UV2.y>17.5 && UV2.y<18.5) {
				float ruban=.84+.232*sin(p.y*37.24+tache*3.48+dot(p.xz,vec2(4.79,2.38)));
				float bout=smoothstep(18.084,18.321,UV2.y);
				pierre*=vec3(1.07,1.019,.961)*ruban*(.39+.646*bout);
				brillant=.931;
				rugueux=.267+.142*dessin;
			}
			float bouche=smoothstep(-5.41,-1.15,entree)*front;
			float dessous=smoothstep(1.94,5.81,entree);
			EMISSION+=pierre*bouche*(vec3(.035,.075,.113)+vec3(.052,.085,.136)*vive)
				*(1.-.577*dessous)*(1.-.65*soir);
			float reflet_froid=smoothstep(.193,.783,dessin)*smoothstep(1.37,4.7,entree);
			EMISSION+=pierre*vec3(.069,.184,.259)*reflet_froid*front;
			brillant+=poli*.319;
			rugueux-=.192*poli;
		}
		ao*=1.-.646*creux;
		brillant*=1.-.694*creux;
	}
	// Dans les vestiges le jour passe par la brèche de l'arc haut.
	// L'occultation du rempart concerne la face donnant sur la volée.
	if (monde.x>4942. && monde.z< -1788. && monde.z> -2031.) {
		bool haut=monde.z< -1913.;
		vec3 seuil=haut ? vec3(4960.41959,22.4,-2003.16021) : vec3(5126.88031,8.51,-1811.0886);
		vec3 p=monde-seuil;
		vec2 u=haut ? vec2(-.8525245,-.5226872) : vec2(.7775727,.628793);
		float biais=dot(u,p.xz);
		float z=dot(vec2(-u.y,u.x),p.xz);
		float jour=smoothstep(-6.43,-5.24,z)*(1.-smoothstep(-3.87,haut ? -.25 : 1.94,z));
		float creux=jour*(1.-smoothstep(3.21,5.51,abs(biais)))*(1.-smoothstep(2.98,7.26,p.y));
		ao*=1.-(haut ? .411 : .618)*creux;
		if (calcaire && UV2.y>17.5 && UV2.y<19.5) {
			// Nez usé au passage, joint plus foncé au pied de la contremarche.
			float giron=UV2.y>18.5 ? (haut ? .553 : .701) : 1.21;
			float rang=fract((z-.51)/giron);
			float nez=1.-smoothstep(.022,.098,giron*rang);
			float joint=1.-smoothstep(.024,.158,giron*(1.-rang));
			float poli=1.-smoothstep(.67,2.77,abs(biais)+.531*dessin);
			float grain=smoothstep(.09,.86,tache);
			float marche=smoothstep(.27,.93,n.y);
			pierre*=mix(.67,1.,marche)*(1.-.39*joint+.337*nez+.061*poli);
			rugueux-=.361*poli*grain*marche;
			brillant+=.21*nez*marche;
		}
		pierre=mix(pierre,pierre*vec3(.69,.832,.986),creux);
		if (metal) {
			float patine=smoothstep(.454,.842,.671*tache+.44*dessin);
			pierre=mix(pierre,pierre*vec3(.443,.804,.829),patine);
			rugueux-=.161*(1.-patine);
		}
	}
	ALBEDO=pierre*ao*mix(vec3(1.),vec3(1.074,.96,.891),soir);
	SPECULAR=brillant;
	ROUGHNESS=rugueux;
	AO=ao;
	FOG=air_du_plateau(monde,CAMERA_POSITION_WORLD);
}
