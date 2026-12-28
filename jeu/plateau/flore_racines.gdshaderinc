// Le fût aux deux premières distances garde le même épaulement. Les racines
// se couchent sur les deux triangles du sol et s'enfoncent au passage des roues.
// Les balcons suivent la pose de leur jardin, sans échantillonnage du bas pays.
uniform sampler2D regions : filter_linear,repeat_disable;
uniform bool suspendu=false;

// Les huit arbres du coude sud et le bois placé devant la grotte prolongent
// le peuplement de la carte au-delà de son aplat bleu. Garder la trouée du seuil.
float frange_flore(vec2 pos) {
	vec2 sud=(pos-vec2(-162.,376.))/vec2(67.,102.);
	vec2 grotte=(pos-vec2(-446.,-1285.))/vec2(63.,43.);
	return 1.-smoothstep(.342,1.08,min(dot(sud,sud),dot(grotte,grotte)));
}

// Seuls les bouquets changent de représentation à tour de rôle. Les deux
// maillages ont reçu le même code. Conserver l'horizon et le plein détail.
float relais_bouquet(float seuil,float code) {
	if (suspendu || code> -1.5 || seuil>=limite-1.21) return seuil;
	// La compression des UV du moteur n’emploie pas la même échelle
	// sur les deux maillages. Relire le numéro de groupe à l’entier.
	float groupe=round((-2.-code)*256.);
	return max(plein_detail,seuil+(groupe-127.5)*(2.4/256.));
}

vec3 collet_flore(vec3 sommet,float role,vec3 pied,vec2 rel,float e,out float or_futaie) {
	or_futaie=.0;
	bool levee=role>=4.5;
	if (suspendu) return levee?vec3(.0):sommet;
	vec4 foret=milieux_flore(pied.xz);
	or_futaie=foret.x;
	vec2 pos=pied.xz+rel;
	float decalage=pied_flore(pos)-pied.y;
	if (role<1.5) {
		// Dégager l'axe du fût à hauteur du premier coude.
		sommet.y+=(1.-smoothstep(.0,.158,sommet.y))*decalage/e;
	} else {
		vec4 lieu=textureLod(regions,(pos+vec2(2240.,5280.))/10240.,0.);
		float voie=max(lieu.r,lieu.g);
		if (levee) {
			float bois=max(lieu.b,.761*frange_flore(pied.xz));
			float libre=smoothstep(.287,.664,bois)*(1.-smoothstep(.042,.237,max(voie,lieu.a)));
			float reprise=choix_flore(pied.zx+.882*role);
			// Les touffes naissent par groupes, avec quelques pieds entièrement nus.
			float vigueur=smoothstep(.112,.263,reprise)*libre;
			float allonge=mix(.727,1.131,reprise);
			sommet.y=mix(-.037,sommet.y*allonge,vigueur);
		} else {
			// Le chemin des racines conserve ses ressauts bas. Dans le bois
			// de la tour, la mousse dorée s'arrête sur l'accotement.
			float vieux=foret.z*(1.-lieu.g);
			float passage=smoothstep(.082,.613,voie);
			float vers_pointe=smoothstep(.11,.285,length(sommet.xz));
			decalage-=passage*vers_pointe*mix(.063+.126*e,.065,vieux);
		}
		sommet.y+=decalage/e;
	}
	return sommet;
}

vec3 pied_moyen(vec3 ton,vec3 bois,float y_collet,float doree,float germe) {
	float pied=1.-smoothstep(.0,1.539+3.912*doree,y_collet);
	float veine=dot(bois,vec3(.47,1.81,.53));
	float mousse=(.091+.184*germe+.369*doree)*pied;
	vec3 tapis=mix(vec3(.107,.246,.059),vec3(.332,.266,.047),doree);
	vec3 ecorce=mix(ton,tapis*(.317+1.69*veine),mousse);
	return ecorce*(.71+.347*smoothstep(-.05,.47,y_collet));
}

vec3 teinte_levee(float age,float ornee,float variation) {
	vec3 ombre=mix(vec3(.529,.829,.764),vec3(.791,1.08,.67),variation);
	return mix(ombre,vec3(1.37,1.087,.51),.83*ornee)*(.75+.395*smoothstep(.0,.93,age));
}
