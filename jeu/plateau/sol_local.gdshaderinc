// Finitions des sols réservées au matériau du relief. Les dérivées sont
// prises avant les branchements pour garder le même mip sur les bordures.
float graine_bloc(vec2 p) {
	vec3 v=fract(p.xyx*vec3(.11369,.13787,.10993));
	v+=dot(v,v.yzx+19.19);
	return fract((v.x+v.y)*v.z);
}

// Au débouché du district est, deux rangs de pierres en retrait ferment
// la rue. Le joint s'ensable, la grève reste libre jusque dans l'eau.
void fin_de_rue(vec2 p,vec2 dx,vec2 dy,vec2 veine,float grain,float pluie,float chemin,
		float profondeur,vec3 lumiere,inout vec3 fond,inout vec2 relief,inout float rugueux) {
	vec2 d=p-vec2(4209.4,3580.73);
	vec2 axe=vec2(.694,-.72);
	vec2 rive=vec2(-.72,-.694);
	float u=dot(d,axe);
	float v=dot(d,rive);
	float recul=.272+.126*sin(.723*u)+.069*cos(1.913*u)+.134*veine.x;
	float t=v-recul;
	if (abs(u-1.)>19. || t<-.41 || t>5.) return;
	float portee=(1.-smoothstep(11.,19.,abs(u-1.)))*(1.-smoothstep(29.,56.,profondeur));
	float entree=1.-smoothstep(6.6,9.43,abs(u-1.8));
	vec2 lit=vec2(u/.823,(t-.53)/.464)+.079*veine;
	lit.x+=.487*mod(floor(lit.y),2.);
	float tirage=graine_bloc(floor(lit));
	vec2 centre=fract(lit)-.5;
	vec2 coin=abs(centre);
	float face=max(coin.x,coin.y)+.27*max(.0,coin.x+coin.y-.68)+.057*grain;
	float joint=smoothstep(.417,.486,face);
	float biseau=smoothstep(.377,.461,face)*(1.-joint);
	float roche=smoothstep(.027,.292,tirage+.12*grain);
	float bord=(1.-smoothstep(.817,1.08,abs(lit.y-1.)))*roche*entree*portee;
	Surface dalle=scan(7.,p*.743,dx*.743,dy*.743);
	vec3 bloc=mix(vec3(.171,.158,.138),dalle.albedo,.68)*(.86+.478*tirage);
	fond=mix(fond,bloc*lumiere*(1.-joint*.727),bord);
	vec2 pente=coin.x>coin.y ? axe*sign(centre.x) : rive*sign(centre.y);
	relief=mix(relief,dalle.pente*.77+pente*biseau*.48,bord);
	// Les petits galets suivent des langues concaves. L'eau lèche les bords
	// de ces langues et laisse les dalles les plus hautes presque sèches.
	float plage=smoothstep(-.36,.137,t)*(1.-smoothstep(.52,1.39,t-.632*pluie));
	float gravier=portee*plage*(1.-.84*bord)*(1.-.32*chemin);
	Surface eclat=scan(10.,p*1.082,dx*1.082,dy*1.082);
	fond=mix(fond,eclat.albedo*vec3(.764,.752,.669)*lumiere,gravier*.828);
	relief=mix(relief,eclat.pente,gravier*.76);
	rugueux=mix(rugueux,.716,gravier);
}

// La roche qui ressort des terres sèche en plaques sur les épaules.
// Deux textures, trois lames de schiste et du sable plus chaud sous les roues.
void rezeru(vec2 p,vec2 dx,vec2 dy,vec2 veine,float grain,float pluie,float plage,
		float profondeur,float dalle,float chemin,float verticale,float niveau,vec3 lumiere,
		inout vec3 fond,inout vec2 relief,inout float rugueux,inout float cavite) {
	float pays=pente_rezeru(p);
	if (pays<=.0) return;
	vec2 s=p-vec2(-1280.,2537.);
	mat2 cap=mat2(vec2(-.8309407,-.556361),vec2(.556361,-.8309407));
	vec2 q=cap*s;
	float pli=q.y-.33;
	float axe_village=1.-smoothstep(.76,2.273,abs(pli)+.288*veine.x+.316*pluie);
	float rive=smoothstep(8.,12.,q.x)*(1.-smoothstep(.78,1.04,length((q-vec2(32.,.4))/vec2(27.,17.))));
	float venelle=(1.-smoothstep(1.42,2.14,abs(pli)))*smoothstep(9.,11.,-q.x)*(1.-smoothstep(47.,51.,-q.x));
	float seuil=smoothstep(-114.,-108.,q.x+.71*pluie+.536*veine.x);
	float voie=(1.-smoothstep(1.89,2.66,abs(pli)+.35*veine.y+.19*grain))*seuil*(1.-smoothstep(-52.,-48.,q.x));
	// Le parvis se brise au-dessus de la gorge. Le dallage en plan
	// s'arrête sur le rebord et la roche reprend sur le dévers.
	float assise=smoothstep(.804,.966,verticale+.055*veine.x+.018*grain);
	float faille=(1.-smoothstep(8.33,12.41,abs(q.x)))*(1.-smoothstep(14.4,18.3,-q.y));
	faille*=1.-smoothstep(17.7,23.91,q.y);
	float pied=faille*(1.-smoothstep(-6.43,-4.961,niveau+.182*veine.x+.073*pluie));
	float pave=max(max(rive,venelle),max(voie,dalle*seuil))*assise*(1.-pied);
	float graviers=smoothstep(.342,.785,plage+1.23*veine.y-.51*pluie+.282*grain);
	float schiste=smoothstep(.417,.852,plage-.83*veine.x+.626*veine.y+.216*pluie);
	float filon=sin(q.x*.497+q.y*1.781+8.1*veine.y+1.041*pluie);
	float argile=.745+.331*plage+.204*veine.x+.261*grain+.421*pluie;
	vec3 pierre=mix(vec3(.203,.165,.141),vec3(.128,.121,.135),schiste);
	pierre=mix(pierre,vec3(.266,.232,.185),graviers*.79);
	pierre*=argile+(.162*filon-.02)*schiste;
	float au_pont=1.-smoothstep(3.43,11.1,length(q*vec2(1.,.51)));
	pierre*=1.-au_pont*.385;
	// Un joint de schiste suit l'altitude des affleurements. Au fond,
	// le sable se dépose dans une rigole qui glisse entre les deux rives.
	float flanc=faille*(1.-assise);
	float couche=niveau*4.76+.218*q.y-.295*q.x+.91*veine.x+.387*pluie;
	float joint_roche=smoothstep(.563,.953,sin(couche)+.276*grain);
	vec3 gris=vec3(.084,.078,.081)*(.823+.249*grain+.193*sin(.73*couche)+.364*plage);
	pierre=mix(pierre,mix(gris,pierre*.896,.181+.529*graviers)*(1.-joint_roche*.341),flanc);
	float rigole=abs(q.x-1.11-.719*sin(.42*q.y)-.339*grain-.467*veine.x);
	float sable=pied*assise*(1.-smoothstep(.392,1.719,rigole));
	pierre=mix(pierre,pierre*vec3(1.43,1.27,1.047),sable*.734);
	float pres=1.-smoothstep(25.,102.,profondeur);
	float clair=1.-smoothstep(8.,41.,profondeur);
	float trace=axe_village*(1.-seuil)*chemin*assise;
	vec2 pente=vec2(0.);
	float occlusion=1.;
	if (pres>.0) {
		Surface roche=scan(7.,p*.428+veine*.11,dx*.428,dy*.428);
		Surface pierres=scan(10.,p*1.087+veine*.105,dx*1.087,dy*1.087);
		float cailloux=(.21+.786*graviers)*pres;
		Surface facies=transition(roche,pierres,cailloux);
		pierre*=mix(vec3(1.),.416+2.613*facies.albedo,pres*.937);
		pente=facies.pente*(.846+.241*graviers);
		occlusion=mix(1.,facies.cavite,.718*pres);
	}
	vec3 sol=mix(pierre*lumiere,fond,.521*trace+.077);
	pente=mix(pente,relief,.6*trace);
	if (pave>.0) {
		// Joints décalés entre lits. Des bords incisés et un cœur plus
		// clair sur le passage poli, quelques dalles rongées près de la rive.
		float chemin_etroit=1.-smoothstep(-69.,-52.,q.x);
		float pas=mix(.927,1.514,chemin_etroit);
		vec2 ligne=q+.146*veine+.059*vec2(pluie,grain);
		ligne.x*=pas;
		float lit=graine_bloc(vec2(floor(ligne.x),61.3));
		ligne.y=ligne.y*(.716+.322*lit)+.5*mod(floor(ligne.x),2.)+.395*lit;
		vec2 centre=fract(ligne)-.5;
		vec2 d=abs(centre);
		float coin=max(d.x,d.y)+.21*max(.0,d.x+d.y-.774);
		float bloc=graine_bloc(floor(ligne));
		float ecart=coin+.089*grain+.044*pluie;
		float poli=axe_village*(.717+.175*veine.y)+.067;
		float bavure=.036*poli+.053*bloc;
		float bord=smoothstep(.396,.461,ecart-.36*bavure);
		float joint=smoothstep(.434,.514,ecart-.42*bavure);
		float cassure=smoothstep(.67,.94,bloc+.23*veine.y-.216*poli);
		float lacune=cassure*smoothstep(.314,.563,coin+.183*pluie+.124*grain);
		float pierre_nue=(1.-lacune)*(1.-.868*joint);
		vec3 pierre_taille=mix(vec3(.161,.151,.142),vec3(.315,.288,.253),.571*bloc+.429*lit);
		pierre_taille*=.926+.177*plage+.163*grain+.136*pluie+.084*poli;
		if (pres>.0) {
			vec2 uv=(p+.72*vec2(bloc,lit))*.735;
			Surface lauze=scan(7.,uv,dx*.735,dy*.735);
			vec2 biseau=(d.x>d.y ? vec2(sign(centre.x),0.) : vec2(.0,sign(centre.y)));
			biseau=transpose(cap)*biseau;
			float face=.587*(1.-.52*poli);
			vec2 saillie=biseau*vec2(1.,-1.)*(bord*(1.-joint)*.84);
			pente=mix(pente,lauze.pente*face+saillie,clair*pierre_nue*pave);
			occlusion=mix(occlusion,(.749+.251*lauze.cavite)*(1.-.49*joint),pres*pave);
			pierre_taille*=mix(vec3(1.),.489+2.289*lauze.albedo,pres*.92);
		}
		vec3 terre=sol*(.627+.245*lacune);
		vec3 dallage=mix(terre,pierre_taille*lumiere,pierre_nue*(1.-.197*bord));
		vec3 uni=vec3(.219,.198,.176)*lumiere*(.932+.163*plage+.088*pluie);
		sol=mix(sol,mix(uni,dallage,pres),pave);
	}
	relief=mix(relief,pente,pays);
	cavite=mix(cavite,occlusion,pays);
	rugueux=mix(rugueux,.873-.212*pave*axe_village,pays);
	fond=mix(fond,sol,pays);
}


// Pavés de la promenade sud, puis bassin ouvert près de la place.
// Les largeurs sont en mètres. Utiliser les dérivées continues du relief
// même pour les joints proches de la coupure de la coordonnée angulaire.
float filet(float d,float largeur,float pixel) {
	float k=max(.001,pixel);
	return (1.-smoothstep(largeur-k,largeur+k,abs(d)))*min(1.,largeur*1.418/k);
}

float chant(vec2 q,float r) {
	// Le centre est sous le piédroit du banc.
	if (abs(q.x)<.00001) return sign(q.y)*1.570796327;
	return r>.001 ? atan(q.y,q.x) : .0;
}

void couronne_de_pierre(vec2 q,bool banc,vec2 dx,vec2 dy,vec2 veine,float pluie,float grain,
		vec3 lumiere,inout vec3 fond,inout vec2 relief,inout float rugueux,inout float cavite) {
	float r=length(q);
	float exterieur=banc ? 3.481 : 7.749;
	float pixel=clamp(.541*(length(dx)+length(dy)),.0016,.471);
	float bord_incruste=exterieur+.011*pluie+.027*grain;
	float poids=1.-smoothstep(bord_incruste-pixel,bord_incruste+pixel,r);
	if (poids<.002) return;
	float proche=1.-smoothstep(.062,.319,pixel);
	float a=chant(q,r);
	// Les claveaux de la margelle ont des largeurs stables autour de
	// six mètres. Sur la placette les joints se raréfient vers le centre.
	float s=banc ? r*1.866 : (r-5.167)*2.439;
	float rang=floor(s);
	float n=banc ? 8.*(1.+floor((rang+1.)*.5)) : 56.;
	float phase=(a/6.28318530718+.5)*n+.5*mod(rang,2.);
	float grain_dalle=graine_bloc(vec2(mod(floor(phase),n),rang+18.));
	vec2 voisin=fract(vec2(s,phase))-.5;
	float largeur_arc=6.28318530718*max(r,.25)/n;
	vec2 joint=(.5-abs(voisin))*vec2(banc ? .536 : .41,largeur_arc);
	float taille=min(joint.x,joint.y)+.018*grain+.008*pluie;
	float ombre=filet(taille,.007+grain_dalle*.005,pixel)*proche;
	float arete=filet(taille-.02,.013,pixel)*proche;
	float patine_locale=.18*pluie+.136*grain+.209*veine.x;
	float matiere=.825+.344*grain_dalle+patine_locale;
	vec3 pierre=mix(vec3(.413,.346,.247),vec3(.584,.493,.364),grain_dalle);
	vec3 ardoise=vec3(.082,.179,.213);
	vec3 laiton=vec3(.583,.329,.099);
	float email=.0;
	float ornement=.0;
	if (banc) {
		// Feuilles disposées en étoile devant les trois pieds. L'inclusion
		// se taille dans les blocs et laisse visibles les joints et l'usure.
		float feuille=abs(sin(a*4.));
		float courbe=r-(.641+1.246*pow(max(.0,1.-feuille),.813));
		float etoile=(1.-smoothstep(-pixel,pixel,courbe))*smoothstep(.182,.34,r);
		float bordure=filet(r-2.968,.217,pixel);
		float ruban=filet(r-2.968-.098*cos(24.*a),.047,pixel);
		email=max(etoile*.941,bordure);
		ornement=max(max(filet(courbe+.09,.023,pixel),ruban),max(
				filet(r-2.326,.034,pixel),filet(r-3.317,.034,pixel)));
		float oxydation=smoothstep(.15,.472,grain_dalle*.283+.163-.159*pluie);
		ardoise=mix(ardoise,vec3(.219,.314,.248),oxydation);
	} else {
		// Trois cordons discrets dans la mosaïque des assises. Garder la
		// périphérie claire et la marque de l'humidité contre le bassin.
		email=max(filet(r-5.716,.072,pixel),filet(r-7.373,.093,pixel));
		ornement=filet(r-7.197,.025,pixel);
		float penombre=1.-smoothstep(5.36,5.691,r+.057*grain);
		float frais=1.-smoothstep(5.475,6.42,r+.513*pluie+.281*veine.y);
		pierre=mix(pierre,vec3(.419,.406,.311),.271+.171*grain_dalle);
		matiere*=1.-.529*penombre-.143*frais;
		rugueux=mix(rugueux,.513,frais*.73);
		cavite*=1.-.447*penombre;
	}
	pierre=mix(pierre,ardoise,email*(.952-.328*pluie));
	pierre=mix(pierre,laiton,ornement*.914);
	float raccord=1.-smoothstep(0.,.119,exterieur-r);
	cavite*=1.-.313*ombre*poids;
	vec2 rayon=q/max(r,.17);
	vec2 pente=(joint.x<joint.y ? rayon*sign(voisin.x) : vec2(-rayon.y,rayon.x)*sign(voisin.y));
	pente*=vec2(1.,-1.)*arete*.449;
	if (proche>.006) {
		vec2 uv=(q+vec2(grain_dalle,.278*rang))*.831;
		Surface calcaire=scan(7.,uv,dx*.831,dy*.831);
		pierre*=mix(vec3(1.),.654+calcaire.albedo*1.635,.796*proche);
		pente+=calcaire.pente*proche*(.372-.211*email);
	}
	relief=mix(relief,pente,poids);
	rugueux=mix(rugueux,.814-.372*email-.117*ornement,poids*(banc ? 1. : .682));
	pierre*=matiere*lumiere*(1.-.631*ombre+.091*arete-.11*raccord);
	fond=mix(fond,pierre,poids);
}

float fosse_sud(vec2 q) {
	float i=clamp(round((q.x-2544.)/21.),.0,5.);
	return length(q-vec2(2544.+21.*i,4498.));
}

void promenade_sud(vec2 p,vec2 dx,vec2 dy,vec2 veine,float pluie,float grain,
		vec3 lumiere,inout vec3 fond,inout vec2 relief,inout float rugueux,inout float cavite) {
	vec2 q=p-vec2(2584.,4510.);
	float arbre=fosse_sud(p);
	float pixel=clamp(.541*(length(dx)+length(dy)),.002,.491);
	if (arbre<4.94) {
		// La ceinture de pierre reste à plat, sous les appuis du marcheur.
		float terre=1.-smoothstep(2.78,3.187,arbre+.142*pluie);
		float couronne=filet(arbre-3.276,.18,pixel);
		vec3 racines=mix(vec3(.145,.097,.043),vec3(.212,.254,.082),
				smoothstep(.12,.83,.5+veine.x+.92*pluie+.517*grain));
		fond=mix(fond,racines*lumiere*(.726+.571*grain),terre*.862);
		fond=mix(fond,vec3(.431,.349,.233)*lumiere*(.912+.239*grain),couronne*.89);
	}
	if (length(q)<4.219) {
		couronne_de_pierre(q,true,dx,dy,veine,pluie,grain,lumiere,fond,relief,rugueux,cavite);
		vec2 ancrage=abs(q)-vec2(.238,.348);
		ancrage.x=min(ancrage.x,abs(abs(q.x)-1.908)-.238);
		float pied=1.-smoothstep(-.044,.327,max(ancrage.x,ancrage.y));
		fond*=1.-.617*pied;
		cavite*=1.-.53*pied;
	}
	vec2 ancien=abs(q+vec2(5.51,-.17))-vec2(1.776,.639);
	vec2 neuf=abs(q-vec2(6.12,.04))-vec2(2.173,.743);
	float jardiniere=1.-smoothstep(-.091,.434,min(max(ancien.x,ancien.y),max(neuf.x,neuf.y)));
	fond*=1.-.652*jardiniere;
	cavite*=1.-.415*jardiniere;
}
