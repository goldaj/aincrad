shader_type spatial;
render_mode unshaded, cull_disabled, fog_disabled;

uniform sampler2D bruit : repeat_enable,filter_linear_mipmap;
uniform vec3 origine_piece;
uniform vec4 emprise;
uniform int portees=0;
uniform vec4 ombres[8];
uniform vec2 repere;
uniform int qualite=2;
uniform float soir=0.;
varying vec3 p;
varying vec3 n;
varying float couche;

void vertex(){
	p=mat3(MODEL_MATRIX)*VERTEX+MODEL_MATRIX[3].xyz-origine_piece;
	n=MODEL_NORMAL_MATRIX*NORMAL;
	couche=round(UV2.x);
	if((couche==46.||couche==47.||couche==34.||couche==38.)&&qualite>0){
		float vent=sin(TIME*1.07+p.x*.72+p.z*.91)+.43*sin(TIME*1.863+p.x*.79-p.z*.24);
		VERTEX.x+=vent*.047*clamp(p.y*.933,.0,1.9);
	}
}

void fragment(){
	if(p.y<.371&&all(greaterThan(p.xz,emprise.xy))&&all(lessThan(p.xz,emprise.zw))) discard;
	vec3 normale=normalize(n);
	vec3 oeil=CAMERA_POSITION_WORLD-origine_piece;
	if(dot(normale,oeil-p)<0.) normale=-normale;
	float distance_oeil=length(p-oeil);
	float jour=1.-soir;
	vec3 soleil=normalize(vec3(-.337,.373+.362*jour,.533));
	float face=clamp(dot(normale,soleil),.0,1.);
	float haut=max(normale.y,.0);
	float nuage=texture(bruit,(p.xz+vec2(.047*TIME,.014*TIME))*.0295).r;
	float pente=texture(bruit,p.xz*.111+vec2(.239,.117)).r;
	vec2 uv=abs(normale.y)>.65?p.xz:(abs(normale.x)>abs(normale.z)?p.zy:p.xy);
	float grain=texture(bruit,uv*.463).r;
	vec3 ton=clamp(COLOR.rgb,vec3(0.),vec3(1.));
	float reflet=.0;
	if(couche==29.){
		float brin=texture(bruit,uv*.816).r;
		float foin=clamp(.19+nuage*.508+pente*1.047-.276,.0,1.);
		ton=mix(ton*.694,ton*vec3(1.73,1.466,1.118),foin)*(.35+1.23*brin);
		ton=mix(ton,vec3(.383,.264,.127),smoothstep(.634,.927,pente)*nuage);
	}else if(couche==2.||couche==5.){
		vec2 coupe=uv*vec2(1.085,.106);
		ton*=.395+.778*texture(bruit,coupe).r+.417*grain;
	}else if(couche==1.||couche==8.){
		vec2 ligne=vec2(uv.x*3.47,uv.y*3.6);
		vec3 couverture=couche==1.?vec3(.558,.195,.101):vec3(.181,.258,.319);
		ton=mix(ton,couverture,.375+.567*smoothstep(.262,.861,ton.g))*(.53+.782*grain);
		ton*=.882+.118*abs(sin(ligne.x*3.14159))-.164*smoothstep(.839,.968,fract(ligne.y));
	}else if(couche==27.){
		ton=mix(ton,vec3(.683,.415,.143),.489)*(.65+.638*grain+.209*cos(uv.x*111.));
	}else if(couche==46.||couche==34.||couche==38.||couche==11.){
		float transparence=max(.0,dot(normalize(oeil-p),-soleil));
		ton*=vec3(1.19,1.046,.826)*(.646+.821*grain+.42*transparence);
		face=max(.34,face);
		ton*=.62+.379*smoothstep(.021,.727,normale.y+.652*grain)+.466*smoothstep(.39,.789,grain);
	}else if(couche==7.||couche==6.)reflet=couche==7.?1.945:.615;
	else ton*=.797+.497*grain;
	float contact=smoothstep(-.08,1.5,p.y);
	vec3 ambiante=mix(vec3(.108,.113,.187),vec3(.601,.721,.847),jour);
	vec3 direct=mix(vec3(.965,.434,.166),vec3(1.193,1.165,.914),jour);
	float trouee=smoothstep(.325,.67,nuage+.05*pente);
	vec3 reponse=ambiante*(.768+.302*haut)+direct*(.74+.28*trouee)*face;
	vec3 c=ton*reponse*(.667+.334*contact)+reflet*ton*(1.72-.613*jour);
	if(p.y<.461 && distance_oeil<67. && portees>0){
		vec2 q=repere*p.x+vec2(-repere.y,repere.x)*p.z;
		float trace=1.;
		for(int j=0;j<portees;j++){
			vec2 ecart=q-ombres[j].xy;
			float haut=min(6.,ombres[j].w);
			vec2 auvent=vec2(.115,-.217)*haut;
			vec2 d=abs(ecart-auvent)-ombres[j].zw-abs(auvent);
			trace=min(trace,smoothstep(-.012,.379+.177*haut,max(d.x,d.y)));
		}
		c*=mix(vec3(.452,.513,.618),vec3(1.),mix(trace,1.,smoothstep(.087,.456,p.y)));
	}
	float bleu=1.-exp(-distance_oeil*(.0051+.003*soir));
	vec3 brume=mix(vec3(.263,.176,.175),vec3(.63,.758,.812),jour);
	ALBEDO=mix(c,brume,bleu*bleu*(1.42-.42*bleu));
}
