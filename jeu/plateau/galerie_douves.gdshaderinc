// AJ12. Lumière indirecte dans les douves. Toutes les cotes suivent le repère
// de la salle, y compris les rayons qui atteignent une surface hors écran.

// La salle est vide. Seuls le socle, le soubassement et le seuil coupent le jour.
vec3 opaline(vec3 q, vec3 r, float mat, float bruit_fin) {
	vec3 b=vec3(volume.y,0.,0.);
	float distance_bloc=ecart_boite((q-b).xz,bloc.zx*.5);
	float rive=min(min(q.x,volume.x-q.x),volume.x*.5-abs(q.z));
	float entree=1.-smoothstep(-2.2,-.18,regard_local.x-baie.x);
	vec3 ivoire=vec3(.959,1.027,.699);
	if(mat<.5) {
		// Réflexion de l'encadrement. Le cône du reflet s'élargit
		// avec le trajet jusqu'à la paroi, sans remettre le sol à blanc.
		float t=max(q.x-.193,.0)/max(.0001,-r.x);
		float u=abs(q.z+t*r.z);
		float h=r.y*t;
		float dispersion=min(.37,.042+.107*t);
		float cadre=1.-smoothstep(volume.z*.547-dispersion,volume.z*.572+dispersion,u);
		float vitre=1.-smoothstep(.47,volume.w*1.86,h);
		float porte=step(.0,-r.x)*cadre*vitre;
		float ceinture=exp(-max(.0,rive)*1.31);
		ivoire*=.899-.459*ceinture-.208*exp(-abs(q.x)*1.172);
		ivoire*=1.-.094*exp(-abs(q.z)*.479)*exp(-abs(q.x)*.472);
		ivoire*=1.-.695*exp(-abs(distance_bloc)*8.74);
		float flou=.14+.36*smoothstep(.023,.51,distance_bloc);
		float noir=ombre_table(q,normalize(r+vec3(bruit_fin-.5,0.,0.)*.019),flou);
		ivoire*=1.-noir*.715*exp(-3.87*max(.0,distance_bloc));
		ivoire=mix(ivoire,vec3(.074,.086,.093),porte*.932);
		ivoire+=.033*(bruit_fin-.5);
	} else {
		float joue=smoothstep(volume.x*.4,volume.x*.4999,abs(q.z));
		float pied=exp(-abs(q.y)*1.283);
		float angle=exp(-abs(rive)*1.35);
		float mur_fond=1.-smoothstep(.143,.339,q.x);
		float etendue=exp(-abs(q.z)*.437);
		float horizontal=1.-smoothstep(.61,4.1,q.y);
		float jour=mix(.636,.986,.38+.62*etendue);
		ivoire*=.961-.223*angle-.062*pied;
		ivoire=mix(ivoire,vec3(1.,.992,.834)*(.944-.112*horizontal),.38+.512*joue);
		ivoire=mix(ivoire,vec3(.867,.941,.627)*jour,mur_fond*(.69+.267*horizontal));
	}
	return mix(ivoire,vec3(3.21,3.144,2.965),entree);
}

void galerie_douves(vec3 p,vec3 n,vec2 st,float grain,float veine,float masse,inout vec3 c,inout vec3 e) {
	float cote=abs(p.x-32.);
	float distance_vue=length(regard_local-p);
	float remonte=1.-smoothstep(14.,42.5,distance_vue);
	vec3 chant=vec3(.009,.0093,.0154);
	float pied=clamp(smoothstep(-13.,-11.,p.y)+.08,0.,1.);
	float ruban=smoothstep(.26,.89,abs(n.x))*(1.-smoothstep(5.,9.,cote));
	if(p.x<41. && p.z< -23. && p.z> -43.16) {
		// Schiste sur chant. La bande polie sur chaque nez suit la
		// marche et non un marbrage de grande échelle projeté à travers elle.
		float haut=max(0.,p.y+3.4-(p.z+23.)*.47222222);
		float rase=exp(-haut*1.77);
		if(couche==20. && haut<.26 && cote<=4.603) {
			float giron=fract((-p.z-23.)/.36);
			float centre=exp(-cote*cote*.299);
			float passage=smoothstep(.46,.79,grain*.47+veine*.32+masse*.21);
			float poli=smoothstep(.816,.958,giron);
			float montant=smoothstep(.41,.78,n.y);
			float chant_haut=smoothstep(.037,.135,mod(-p.y-3.4+.174,.17));
			float surface=mix(.26+.38*(1.-chant_haut),.734+.31*giron,montant);
			e=vec3(.022,.023,.033)*(.681+.849*centre)*surface*(.749+.51*grain);
			e+=vec3(.053,.056,.073)*centre*(.056+.97*passage)*(.41+montant);
			e+=vec3(.028,.03,.042)*poli*(.12+.881*centre)*(.48+1.317*grain);
			e+=vec3(.009,.009,.014)*(1.-montant)*(.397+.6*centre);
			e*=.54+.46*veille;
			c*=.063;
		}
		if(couche==28.) e*=.394;
		if(couche==25.) {
			float frange=pow(abs(n.x),1.75);
			e*=.692;
			e+=vec3(.032,.032,.048)*frange*(.5+veine);
			c*=.33;
		}
		if(couche==28.||cote>4.603) {
			e+=vec3(.022,.023,.042)*(.18+.864*veine)*(.23+.766*rase);
			c*=.512;
		}
	}
	bool nef=p.z< -43.16 && p.x<41. && p.z> -86.16;
	if(nef) {
		if(couche==28.) {
			float sillon=texture(bruit,p.zy*vec2(.55,.213)+.095*veine).r;
			float entre=abs(mod(p.z+43.16+4.3,8.6)-4.3);
			float trou=smoothstep(.47,3.57,entre);
			float biseau=texture(bruit,vec2(p.z*.312,p.y*.134)+.058*sillon).r;
			e*=.195+.408*smoothstep(.28,.733,sillon);
			e+=vec3(.031,.029,.035)*trou*(.096+.669*veine)*pied;
			e+=vec3(.097,.087,.113)*(.24+.752*veine)*trou*smoothstep(-13.,-11.,p.y)*smoothstep(.298,.812,biseau*.769+grain*.208);
			c*=.7;
		}
		if(couche==25.) {
			float levre=pow(abs(n.x),1.86);
			e+=vec3(.021,.026,.046)*pied*ruban*grain;
			e*=.251+.612*levre;
			e+=vec3(.025,.026,.037)*levre*(.148+1.029*veine);
			float trace=floor((p.z+44.27)/8.6);
			float decale=.832+.168*cos(trace*4.85);
			e+=vec3(.062,.066,.081)*pow(abs(n.x),2.67)*decale*smoothstep(13.,22.,distance_vue);
			e+=vec3(.012,.012,.019)*smoothstep(.0,.88,abs(n.z))*(.2+.63*grain);
			c*=.698;
		}
		if(couche==20. && abs(p.y+12.92)<.159) {
			float trottoir=smoothstep(5.81,6.,cote)*(1.-smoothstep(6.187,7.3,cote));
			e+=vec3(.021,.024,.032)*trottoir;
			float axe=exp(-cote*cote*.182);
			float irise=smoothstep(.492,.793,.57*veine+.32*grain+.11*masse);
			float tesson=smoothstep(.012,.084,dot(c,vec3(.327,.576,.097)));
			float reflet=axe*exp(-abs(p.z+53.89)*.205)*(.21+.95*irise);
			e*=.51+.179*axe+.25*trottoir;
			e+=vec3(.116,.109,.131)*reflet*tesson;
			e+=vec3(.014,.014,.023)*(.21+.841*grain)*(.387+.576*tesson);
			c*=.652;
		}
		if(couche==20. && p.y< -12.6) e*=.406+.594*(1.-smoothstep(9.,24.,distance_vue));
		e=mix(chant,e,.017+.983*remonte);
		e+=vec3(.0063,.0061,.011)*smoothstep(6.75,21.,distance_vue);
		c*=remonte;
	}
	// L'adaptation au fond de la travée reste continue dans le second
	// escalier et au-delà, même en contre-plongée depuis la rampe.
	if(p.x<41. && p.z< -74. && p.z> -115.) {
		float fond=smoothstep(11.,33.,distance_vue)*smoothstep(74.,85.,-p.z)*smoothstep(-115.,-101.,p.z);
		e=mix(e,chant*1.106,fond);
		c*=1.-fond;
	}
	if(couche==24.) {
		float pres=smoothstep(.932,6.,distance_vue);
		e*=.285+.869*pres;
		if(p.x<45.) e*=.068+.614*smoothstep(.265,.88,-n.y);
	}
	vec3 relative=p-baie;
	if(couche==20. && abs(relative.x)<.31 && abs(relative.z)<.88 && relative.y>.005 && relative.y<2.394) {
		float dedans=smoothstep(.33,1.215,regard_local.x-baie.x);
		e=mix(e,vec3(.087,.091,.11)*(.781+.417*veine),dedans);
	}
	if(p.z< -95. && p.x>41. && (p.x<baie.x || (couche==28. && relative.x<.482))) {
		float lanterne=.51+.49*veille;
		if(couche==25.) {
			e+=vec3(.017,.017,.024)*lanterne*abs(n.z)*(.53+veine);
			e*=.319+.429*abs(n.z);
			e+=vec3(.046,.047,.061)*pow(abs(n.z),2.46)*(.084+.688*grain);
			e+=vec3(.024,.024,.034)*smoothstep(7.,19.,distance_vue)*(.145+.632*abs(n.z));
			c*=.569;
		}
		if(couche==20. && p.y> -9.1) {
			float haut=smoothstep(.22,.514,abs(n.x));
			e=e*(.351+.286*lanterne)+vec3(.022,.022,.035)*(.21+.792*grain)*haut;
		}
		if(couche==20. && p.y< -17.31) {
			float miroitement=(.53+grain)*exp(-abs(p.z-baie.z)*.665);
			float jour=exp(-abs(p.z-baie.z)*.315);
			float joint=smoothstep(.003,.051,dot(c,vec3(.283,.613,.104)));
			e+=vec3(.117,.109,.147)*(miroitement*.491+jour*.511)*smoothstep(2.,11.,baie.x-p.x)*lanterne*(.188+.812*joint);
		}
		if(couche==28.) {
			e*=.465;
			c*=.327;
		}
		if(couche==29. && p.x>baie.x-1.6){
			// Poussière et veines de pyrite sur les tranches tournées vers la baie.
			float incident=max(0.,-n.z*sign(relative.z));
			float liseret=pow(incident,2.184);
			float grain_fin=smoothstep(.408,.803,grain*.54+veine*.48);
			float front=relative.z<0.?.542:.283;
			float strie=cos(relative.y*44.+relative.z*5.+veine*4.);
			float roche_claire=pow(max(0.,dot(n,normalize(vec3(-.69,.64,-.21*sign(relative.z))))),3.12);
			e*=.214;
			e+=vec3(.286,.251,.207)*front*(.13+.786*grain_fin)*(.78+.213*strie)*(.14+1.23*roche_claire);
			e+=vec3(.34,.302,.227)*liseret*(.053+grain_fin*1.254);
		}
		float lointain=smoothstep(16.,38.,distance_vue);
		float fond=couche==28.?smoothstep(-1.83,-.49,relative.x)*smoothstep(11.,33.,distance_vue):0.;
		if(couche==28. && p.x>baie.x-.8) {
			float borde=smoothstep(.81,3.291,abs(relative.z));
			e+=vec3(.042,.038,.037)*(.248+.733*grain)*(.38+.65*borde)*smoothstep(.05,.94,-n.x);
			c*=.561;
		}
		if(couche!=24. && couche!=7.) {
			float retrait=max(fond,lointain*(.264+.178*smoothstep(.41,5.24,abs(relative.z))));
			e=mix(e,vec3(.021,.019,.027)*(.67+.538*veine),retrait*.951);
			c*=1.-retrait*.96;
		}
	}
	if(nef && p.y> -6.) {
		// Les quatre pans ont chacun leur développé. Le calepinage tourne
		// de 90 degrés à l'arête et se resserre dans la perspective des reins.
		float centre=abs(p.z+56.06);
		float proche=1.-smoothstep(11.,19.28,distance_vue);
		float cote_bleu=smoothstep(1.76,5.16,cote);
		float profondeur=smoothstep(-60.08,-56.14,p.z)*(1.-smoothstep(-54.18,-51.24,p.z));
		float retombe=exp(-abs(p.y+4.46)*.713);
		float feu=exp(-abs(p.z+57.38)*.783)*retombe*cote_bleu*proche;
		if(cote>4.25 && cote<6.7) {
			float nappe=exp(-abs(p.z+54.38)*1.591)*(.11+.869*veine);
			e+=vec3(.032,.037,.199)*nappe*proche;
		}
		float reflet=1.-smoothstep(-59.2,-55.4,p.z);
		if(couche==4. && p.y> -4.25 && cote<4.308) {
			vec2 joint=st*vec2(1.287,5.114);
			vec3 claveau=joints(joint,.5,.032);
			float trace=(1.-claveau.y)*(.596+.558*grain);
			float arete=abs(centre-cote);
			float fil=exp(-arete*4.82);
			float parement=(.476+.36*veine+.214*grain)*(.674+.661*claveau.z);
			float onde=(.18+.82*profondeur)*(.047+.953*proche)*(.646+.354*cote_bleu);
			float bande=exp(-abs(p.z+54.26)*.928)*proche;
			float clart=clamp(onde+.796*reflet*proche,.0,1.)*(1.-smoothstep(-54.84,-52.48,p.z));
			e=chant*.894;
			e+=vec3(.043,.034,.174)*clart*parement*(.751-.201*fil)*(.812+.214*veine);
			e+=vec3(.061,.061,.174)*(.057+.478*clart+.086*bande)*trace*(.326+.873*veine);
			e*=.874+.126*smoothstep(.0,.173,arete);
			c*=.183;
		}
		if(couche==20.) {
			// Le joint entre les claveaux reste visible dans les travées du fond.
			float cintre=1.-smoothstep(.191,.33,abs(mod(p.z+43.16+4.3,8.6)-4.3));
			float blanc=smoothstep(.032,.118,dot(c,vec3(.22,.62,.16)));
			e*=.398;
			float filon=1.-smoothstep(19.,48.1,distance_vue);
			float jour=(.32+.94*filon)*(.021+.979*smoothstep(10.5,20.6,distance_vue));
			e+=vec3(.072,.074,.094)*cintre*(.592+1.314*blanc)*jour;
			c*=.64;
		}
		e+=vec3(.151,.113,.573)*feu*(.099+.68*veine)*(.328+.81*reflet);
		e+=vec3(.27,.535,1.165)*feu*feu*smoothstep(-59.2,-55.2,p.z);
	}
}
