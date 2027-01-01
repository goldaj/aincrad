shader_type spatial;
render_mode cull_disabled, diffuse_burley, specular_schlick_ggx;
#include "res://rendu/air.gdshaderinc"

// chutes_blender.Chute. UV2.y distingue la table (0), le rideau (1),
// les rouleaux d'écume (2) et les gouttes (3). La couture avec la rivière
// est fixe. Toutes les eaux partagent le bruit et la brume du plateau.
uniform sampler2D bruit : repeat_enable, filter_linear_mipmap;
varying vec3 monde;
varying flat float mouvement;

void vertex() {
    mouvement = round(UV2.y);
    float t = TIME;
    if (mouvement == 3.) {
        float age = fract(t*1.48 + UV.x);
        VERTEX.y += 3.62*age*(1.-age) - .81;
    } else if (mouvement == 2.) {
        VERTEX.y += .034*sin(t*4.92 + VERTEX.x*1.72 + VERTEX.z*2.35);
    }
    monde = (MODEL_MATRIX*vec4(VERTEX, 1.)).xyz;
}

void fragment() {
    bool chute = mouvement == 1.;
    bool mousse = mouvement >= 2.;
    // En chute, V est le temps depuis la lèvre. Deux fluides de vitesse
    // voisine se déphasent. Les stries accélèrent sur la parabole du jet.
    vec2 p = chute ? vec2(UV.x*.071, (UV.y-TIME)*.136)
                   : (mousse ? monde.xz*.052 : UV*vec2(.036,.054));
    if (!chute) p.y -= TIME*(mousse ? .084 : .063);
    float a = texture(bruit,p*.43).r;
    float b = texture(bruit,p+vec2(.043*a-.021, .034*TIME)).r;
    float c = texture(bruit,p*2.74+vec2(.13*b,.031*a-.047*TIME)).r;
    float fil = texture(bruit,p*vec2(4.36,1.97)+vec2(.064*a,.082*TIME)).r;
    float d = dot(vec3(a,b,c),vec3(.27,.44,.29));
    vec3 n = normalize(NORMAL);
    vec3 pli = mat3(VIEW_MATRIX)*vec3(b-.5, (fil-.5)*.8, c-.5);
    n = normalize(n + pli*(chute ? .59 : .32));
    float ras = pow(clamp(1.-abs(dot(n,VIEW)),0.,1.),3.);
    vec3 jade = vec3(.034,.252,.283);
    vec3 lait = mix(vec3(.77,.98,.982),vec3(.998,.843,.634),soir*.53);
    vec3 couleur = COLOR.rgb;
    if (chute) {
        float eclat = smoothstep(.47,.745, .58*d+.42*fil);
        couleur = mix(jade,couleur*1.36,smoothstep(.22,.62,d));
        couleur = mix(couleur,lait,.65*eclat+.18*ras);
    } else if (mousse) {
        couleur = mix(lait, couleur, .23+.35*d);
    } else {
        couleur *= .71+.61*d;
        couleur = mix(couleur,lait,.24*ras+.31*smoothstep(.51,.68,c*.7+fil*.3));
    }
    float brille = pow(clamp(dot(normalize(mat3(VIEW_MATRIX)*soleil+VIEW),n),.0,1.),66.);
    NORMAL = n;
    ALBEDO = couleur;
    EMISSION = couleur*mix(mousse?.34:.24,.116,soir)+lait*brille*.37;
    ROUGHNESS = mousse ? .57 : (chute ? .37 : .22);
    SPECULAR = .49;
    FOG = air_du_plateau(monde,CAMERA_POSITION_WORLD);
}
