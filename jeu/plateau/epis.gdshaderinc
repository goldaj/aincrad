// Ombres dans le champ des graminées. Chaque pied prend une valeur
// commune à ses lames. La petite vague court à travers les grandes.
vec2 sillon_du_pre(vec2 v) {
	v-=vec2(-127.61,1836.13);
	return vec2(dot(v,vec2(.899,.437)),dot(v,vec2(-.437,.899)));
}

float vague_du_pre(vec2 s,float t) {
	float front=.51*sin(1.71*s.x+.83*s.y-.84*t)+.18*sin(s.x*5.35-1.727*s.y+t*.573);
	float h=sin(s.y*4.851+.839*s.x+1.47*front+.937*t)*.34;
	h+=sin(1.316*s.y-1.114*s.x-front-.537*t)*.287;
	h+=cos(6.71*s.y+2.831*s.x+front-t*.88)*.168;
	h+=sin(7.87*s.x+3.711*s.y+.389*t)*.098;
	return h;
}

vec3 or_du_pre(vec2 s,float vague,float hauteur,float force) {
	float longueur=clamp(s.y+vague*.581,.0,55.);
	float h=hauteur-.611;
	float chaleur=clamp(.139+longueur*.091-.433/(longueur+.081)+vague*.329+h*.337+force*.161,.0,1.);
	float midi=smoothstep(8.739,21.388,longueur+1.71*vague);
	vec3 couleur=mix(vec3(.015,.006,.009),vec3(.091,.024,.024),smoothstep(.0,.287,chaleur));
	couleur=mix(couleur,vec3(.559,.159,.116),smoothstep(.164,.548,chaleur));
	couleur=mix(couleur,vec3(.829,.336,.16),smoothstep(.462,.926,chaleur));
	couleur=mix(couleur,vec3(1.227,.981,.378),midi);
	couleur*=1.+(.737*h+.121*force+.164*vague)*(1.-midi*.719);
	float bord=smoothstep(.804,.99,hauteur)*smoothstep(.14,.665,force);
	couleur+=vec3(.421,.266,.104)*bord*(1.-midi);
	return couleur;
}
