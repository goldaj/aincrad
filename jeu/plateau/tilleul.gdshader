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
		c*=.818+.287*petites_feuilles(p.xz*.617);
		c*=1.-.281*smoothstep(.69,.901,.46*trous+.364*patine+.174*sable);
	}
	vec3 ton;
	float terrain=step(p.y,.198);
	float tronc=length(p.xz-vec2(-10.8,-1.65));
	float pied=length(p.xz);
	float reflets=amas(vec3(p.x*.735,p.y+.031*TIME,p.z*.692));
	if(touche==10.){
		float cime=smoothstep(3.1,7.28,p.y);
		vec2 uv=(p.xy+vec2(-.493,.483)*p.z)*mix(2.84,.798,cime);
		float e=petites_feuilles(uv*5.64);
		float l=petites_feuilles(uv*12.98);
		float m=petites_feuilles(uv*22.38);
		float k=petites_feuilles(uv*1.87);
		float contre=smoothstep(-.774,.718,n.x*.74+n.y);
		float t=.115*k+.24*e+.361*l+.284*m;
		float nervure=smoothstep(.423,.788,.375*e+.279*l+.326*m);
		float eclat=smoothstep(.351,.835,contre*.31+.661*t);
		float soleil_cime=smoothstep(5.9,10.16,p.y+.827*t)*smoothstep(-15.77,-7.42,p.x+2.55*t);
		float ouverture=(.017+.767*soleil_cime)*cime;
		vec3 fond=mix(vec3(.018,.056,.014),vec3(.026,.046,.039),cime);
		ton=mix(fond,c*(.32+.31*eclat+.37*soleil_cime+.154*v),.98*t+.091);
		ton*=.469+.76*t+.312*e;
		ton+=vec3(.131,.199,.037)*nervure*(.48+.38*eclat+.24*v);
		ton+=vec3(.023,.026,.067)*cime*(.76-.391*soleil_cime);
		ton+=vec3(.352,.437,.223)*ouverture*(.357*e+.941*eclat+.287*nervure);
		ton*=.577+.411*smoothstep(.04,.44,p.y);
		float bas=1.-cime;
		ton*=mix(vec3(1.),vec3(.641,.902,1.08),bas);
		ton+=vec3(.037,.062,.047)*smoothstep(.481,.716,t)*bas;
		ton*=1.-.663*cime*(1.-smoothstep(-14.53,-6.47,p.x+.172*p.z+k));
		ton*=.46+.763*smoothstep(.249,.693,t);
		ton+=vec3(.129,.197,.082)*smoothstep(.506,.797,l*.55+e*.45)*smoothstep(.4,.99,contre);
	} else if(touche==43.){
		float fond=amas(vec3(p.x*.548,p.z*.548,p.y*.719));
		float clair=smoothstep(.116,.889,fond);
		float tache=smoothstep(.47,.714,reflets);
		float o=1.-smoothstep(1.06,5.996,tronc);
		float j=.314+.688*s;
		c*=.849+.371*grain;
		ton=c*vec3(.711,1.088,.734)*(.633+.44*clair)*j;
		ton*=1.-.621*o-.618*(1.-smoothstep(4.07,5.04,pied));
		ton+=vec3(.058,.096,.023)*tache*(.52+.58*j);
		ton+=vec3(.007,.036,.027)*(1.-s);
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
		if(touche==2.)ton*=.767+.39*grain;
		if(touche==3. || touche==20.){
			ton+=(1.-.914*couloir)*vec3(.052,.057,.032)*mur*smoothstep(.291,.82,grain);
			ton*=1.-.371*rehaut;
			ton+=vec3(.029,.053,.041)*rehaut*smoothstep(.422,.873,reflets);
			ton+=vec3(.018,.042,.037)*rehaut*smoothstep(.041,.981,n.y);
			ton+=vec3(.081,.074,.046)*rehaut*smoothstep(.593,.859,grain);
		}
		if(touche==25.){
			ton*=vec3(.796,1.034,1.107);
			ton+=vec3(.032,.067,.072)*(1.-.549*couloir)*smoothstep(.147,.794,reflets);
		}
		if(touche==9.)ton+=vec3(.192,.136,.075)*pow(max(0.,dot(n,a)),5.);
		if(touche==21.)ton*=vec3(1.27,.867,.894);
		if(p.y<.2){
			ton*=vec3(.739,.699,.504);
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
		if(touche==4.)doux=ton*vec3(1.374,1.372,1.296);
		if(touche==20.)doux=ton*vec3(1.354,1.34,1.196);
		if(touche==25.)doux=ton*vec3(1.17,.82,.706)+vec3(.061,.053,.055)*(.51+.84*smoothstep(2.159,2.074+.666,p.y));
		if(touche==9.)doux+=vec3(.024,.022,.005);
		if(touche==3.)doux=vec3(dot(doux,vec3(.198,.667,.135)))*vec3(1.068,1.066,.987);
		if(touche==25.)doux+=vec3(.013,.029,.053)*(1.-smoothstep(2.079,2.271,p.y));
		if(touche==9.)doux*=vec3(.491,.577,.583);
		if(touche==2.)doux+=vec3(.003,.002,.001)*smoothstep(.639,.911,l);
		doux*=.811+.163*e+.178*l;
		doux*=1.-.277*smoothstep(.67,.907,e*.74+l*.26);
		float travers=dot(p.xz-vec2(6.,-29.),vec2(-.149438,.988771));
		float dormant=pan(travers,-1.167,-.379,.016)*pan(p.y,1.776,2.658,.02);
		if (touche==20.)doux=mix(doux,vec3(.047,.051,.041)*(.867+.21*l),dormant);
		if (touche==2.)doux*=1.-.171*dormant;
		if (touche==2. && travers>.362){
			float nervure=petites_feuilles(vec2(travers*33.,p.y*.87));
			doux=mix(doux,doux*vec3(1.26,1.09,1.)*(.54+.69*nervure),.69);
		}
		doux+=vec3(.229,.161,.043)*(1.-smoothstep(1.356,1.369,p.y+(travers+2.441)*2.41));
		ton=mix(ton,doux,renfoncement);
	}
	if(pied<4.279 && p.y>.16){
		float face_coupe=.58+.42*dot(n,normalize(vec3(.41,.21,.76)));
		ton*=mix(vec3(.441,.493,.426),vec3(.971,1.079,1.039),face_coupe);
		ton+=vec3(.117,.109,.071)*pow(max(0.,dot(n,normalize(vec3(.868,.286,.479)))),7.);
		ton*=1.-.381*(1.-smoothstep(.017,.106,abs(p.y-.868)))*smoothstep(3.676,4.082,pied);
		ton*=1.-.277*(1.-smoothstep(1.393,2.046,pied))*pan(p.y,3.073,3.591,.147);
	}
	float dujour=smoothstep(28.,71.,d);
	vec3 brume=vec3(.581,.741,.752)+vec3(.092,.048,.0)*smoothstep(3.,16.,p.y);
	ton=mix(ton,brume,(1.-soir)*.139*dujour);
	float bassin=1.-smoothstep(1.44,6.,pied);
	float torche=1.-smoothstep(.743,8.52,length(p-vec3(.42,.979,9.12)));
	vec3 soir_loc=ton*vec3(.026,.019,.016)+vec3(.004,.003,.006);
	soir_loc+=ton*vec3(.226,.132,.068)*torche;
	soir_loc+=ton*vec3(.724,.684,.533)*bassin;
	if(touche==43.)soir_loc=ton*vec3(.332,.173,.108)*(.111+.754*torche);
	if(touche==10.)soir_loc=ton*vec3(.504,.493,.365)*(.364+.671*torche);
	ton=mix(ton,soir_loc,soir);
	ALBEDO=distance_rue(ton,monde,oeil);
}
