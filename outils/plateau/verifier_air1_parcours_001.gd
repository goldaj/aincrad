extends SceneTree
## Banc PC du premier plateau. Charge le jeu r├®el avec -- --jouer --lieu=palais,douves.
## Les franchissements se font au sol avec la commande E et la carte du jeu.
## Aucune commande du bureau n'est lue ni ├®mise par le banc.
const PlansInterieurs:=preload("res://interface/carte_interieurs_001.gd")
const CadrageFacade:=preload("cadrage_facade_001.gd")
const Itineraires := {
	"e00016":[[0.08,-5.95,0.0],[0.08,-9.745,0.0],[3.54,-9.745,1.6083498866],[4.30,-9.745,1.6083498866],[4.30,-8.355,1.6083498866],[3.54,-8.355,1.6083498866],[0.88,-8.355,3.394294205],[0.08,-8.355,3.394294205],[0.08,-5.95,3.394294205],[0.08,-9.745,3.394294205],[3.54,-9.745,4.7772476638],[4.30,-9.745,4.7772476638],[4.30,-8.355,4.7772476638],[3.54,-8.355,4.7772476638],[0.88,-8.355,6.333070305],[0.08,-8.355,6.333070305],[0.08,-5.95,6.333070305]],
	"reliure":[[-0.029,-3.381],[-4.628,-3.388],[-4.696,-1.902],[-4.913,-3.767],[-5.192,-6.199],
		[-4.932,-3.427],[-0.179,-3.392],[2.454,-2.962],[6.991,-3.141],[3.507,-3.092],
		[0.047,-3.317],[-0.156,-6.561],[7.264,-6.561,3.439],[6.786,-4.032,3.439],[4.506,-3.172,3.439],
		[2.486,-3.682,3.439],[1.261,-4.821,3.439],[-1.385,-4.852,3.439],[-1.547,-3.529,3.439],[-4.809,-3.531,3.439],
		[-4.634,-5.483,3.439]],
	"lueurs":[[-0.88,-3.367],[-0.885,-5.71],[-0.888,-7.41],[-4.292,-7.445],[-4.243,-9.026],
		[-3.436,-10.751],[-1.222,-10.798],[-3.015,-10.771],[-4.211,-9.025],[2.392,-9.018,3.109],
		[2.013,-10.578,3.109],[0.118,-10.501,3.109],[2.106,-10.605,3.109],[2.184,-7.612,3.109],[1.776,-6.998,3.109],
		[1.651,-2.729,3.109],[-0.631,-2.642,3.109],[-1.683,-2.631,3.109],[-2.288,-2.608,3.109],[-3.021,-3.124,3.109],
		[-3.562,-3.521,3.109],[-3.416,-7.382,3.109],[-0.759,-7.37,3.109]],
	"beffroi":[[0,-3.18],[-7.68,-3.18],[-5.8,-3.25],[-2.2,-3.25],[-0.59,-4.12],
		[-0.53,-8.32],[-8.52,-8.32,3.868],[-8.46,-5.27,3.868],[-8.45,-1.62,3.868],[-8.445,-5.981,3.868],
		[-7.541,-6.5,3.868],[-5.565,-6.496,3.868],[-5.565,-2.61,3.868],[-5.565,-6.446,3.868],[-0.661,-6.888,3.868],
		[-0.631,-2.046,3.868],[-0.531,-0.85,3.868]],
	"pavillon":[[0,-3.397,0],[-0.027,-5.636,0],[2.813,-5.578,0],[8.553,-5.329,0],[11.913,-6.273,0],
		[12.878,-10.841,0],[8.06,-11.556,0],[2.118,-11.586,0],[-0.057,-12.12,0],[0.059,-13.95,0],
		[3.44,-14.042,0],[3.501,-12.04,0],[13.872,-12.049,0],[19.871,-12.104,0],[24.216,-11.683,0],
		[33.911,-11.719,0],[34.608,-6.748,0],[29.466,-6.403,0],[25.48,-6.453,0],[22.788,-5.192,0],
		[19.758,-3.805,0],[15.034,-4.286,0],[13.775,-2.104,0],[15.8,-1.542,0],[20.816,-1.542,0],
		[22.146,-4.368,0],[25.575,-3.902,0],[33.835,-3.902,3.5705],[33.84,-1.832,3.5705],[24.646,-1.832,7.141],
		[14.73,-2.175,7.141],[-0.502,-1.896,7.141],[0.043,-3.831,7.141],[-0.007,-13.995,7.141],[28.053,-13.668,7.141],
		[36.653,-13.916,7.141],[36.497,-5.488,7.141],[37.313,-2.047,7.141]],
	"infusions":[[-1.353,-0.918],[-1.361,-2.425],[4.288,-2.425,3.068],[4.284,-0.921,3.068],[-1.368,-0.921,6.136],
		[-2.771,-2.612,6.136],[-4.186,-4.303,6.136],[-6.124,-1.7,6.136],[-8.924,-1.925,6.136],[-9.262,-5.553,6.136],
		[-6.299,-5.699,6.136],[-3.245,-5.415,6.136],[-1.764,-5.806,6.136],[-1.106,-7.875,6.136],[-0.682,-10.479,6.136],
		[-0.562,-13.061,6.136],[-0.457,-10.409,6.136],[2.39,-10.643,6.136],[3.172,-8.752,6.136],[2.683,-5.199,6.136],
		[-0.226,-4.832,6.136],[-1.889,-9.402,6.136],[-4.72,-9.857,6.136],[-6.358,-13.415,6.136],[-7.985,-13.099,6.136],
		[-8.094,-9.652,6.136],[-11.384,-10.287,6.136],[-13.184,-10.378,6.136],[-15.934,-10.096,6.136],[-16.211,-6.96,6.136],
		[-16.07,-4.917,6.136],[-12.72,-4.877,6.136],[-12.423,-2.862,6.136],[-12.584,-5.296,6.136],[-10.965,-5.79,6.136],
		[-10.931,-8.905,6.136],[-10.806,-13.035,6.136],[-11.712,-14.406,6.136],[-17.364,-14.406,3.068],[-17.368,-12.902,3.068],
		[-11.719,-12.902,0],[-11.727,-14.409,0],[-13.08,-14.423,0]],
	"enseignes":[[-1.353,-0.918],[-1.361,-2.425],[4.288,-2.425,3.068],[4.284,-0.921,3.068],[-1.368,-0.921,6.136],
		[-2.816,-1.321,6.136],[-3.507,-3.55,6.136],[-3.652,-7.133,6.136],[-1.55,-7.537,6.136],[1.628,-7.425,6.136],
		[2.736,-4.691,6.136],[2.347,-11.547,6.136],[-1.929,-12.172,6.136],[-5.306,-13.002,6.136],[-8.264,-11.98,6.136],
		[-9.76,-10.008,6.136],[-7.204,-9.543,6.136],[-7.401,-5.62,6.136],[-8.322,-3.841,6.136],[-12.136,-3.114,6.136],
		[-13.251,-4.12,6.136],[-13.923,-9.803,6.136],[-13.791,-12.677,6.136],[-17.761,-12.378,6.136],[-16.63,-7.779,6.136],
		[-20.367,-7.218,6.136],[-22.507,-5.019,6.136],[-22.659,-6.652,6.136],[-19.296,-7.728,6.136],[-16.614,-8.56,6.136],
		[-16.558,-12.813,6.136],[-17.554,-14.253,6.136],[-18.712,-14.406,6.136],[-24.364,-14.406,3.068],[-24.368,-12.902,3.068],
		[-18.719,-12.902,0],[-18.727,-14.409,0],[-20.08,-14.423,0]],
	"epices":[[0,-2.613],[0.696,-3.444],[3.541,-3.347],[5.647,-2.614],[6.727,-3.32],
		[7.114,-5.27],[5.911,-6.359],[5.102,-5.926],[3.406,-5.956],[0.021,-5.989],
		[-4.763,-5.951],[-5.885,-4.41],[-6.211,-2.464],[-2.253,-2.434],[-2.17,-3.496],
		[-5.634,-3.389],[-5.976,-5.854],[-7.981,-5.889],[-8.248,-7.359],[3.597,-7.394,4.739],
		[4.897,-5.867,4.739],[7.013,-5.732,4.739],[7.351,-3.914,4.739],[6.558,-2.072,4.739],[4.827,-3.294,4.739],
		[4.579,-4.427,4.739],[4.682,-3.034,4.739],[1.669,-2.913,4.739],[-1.586,-2.727,4.739],[-4.042,-2.968,4.739],
		[-6.984,-3.168,4.739],[-7.379,-5.69,4.739],[-6.739,-5.889,4.739],[-7.188,-3.651,4.739],[-6.472,-2.165,4.739],
		[-5.056,-2.688,4.739],[-2.091,-3.376,4.739],[-1.876,-6.076,4.739],[2.087,-6.083,4.739],[4.497,-5.736,4.739]],
	"cuivres":[[0,-4.513],[-1.126,-5.194],[-4.461,-4.922],[-5.662,-3.727],[-5.588,-6.382],
		[-5.647,-8.792],[-4.167,-8.201],[-0.456,-8.052],[3.745,-8.166],[4.512,-7.822],
		[4.419,-5.443],[5.387,-4.974],[6.508,-3.574],[5.569,-2.945],[1.078,-3.678],
		[2.227,-5.253],[4.257,-5.193],[4.248,-7.797],[5.294,-8.526],[5.32,-9.825],
		[-4.582,-9.74,3.971],[-6.439,-9.881,3.971],[-7.491,-8.315,3.971],[-7.489,-4.539,3.971],[-6.347,-3.629,3.971],
		[-4.349,-4.147,3.971],[-3.614,-4.553,3.971],[-1.015,-4.267,3.971],[2.613,-4.083,3.971],[4.519,-4.293,3.971],
		[6.341,-4.722,3.971],[6.562,-8.319,3.971],[4.227,-8.344,3.971],[0.369,-7.642,3.971],[-1.157,-6.827,3.971],
		[-1.243,-3.912,3.971],[-6.42,-3.824,3.971],[-7.79,-3.383,3.971],[-7.816,-1.647,3.971],[1.669,-1.655,7.269],
		[1.427,-3.592,7.269],[0.394,-4.051,7.269],[2.588,-4.719,7.269],[5.067,-4.524,7.269],[7.356,-4.108,7.269],
		[5.317,-3.043,7.269],[1.447,-3.557,7.269],[-1.441,-3.812,7.269],[-4.156,-4.205,7.269],[-7.431,-4.394,7.269],
		[-8.697,-4.554,7.269],[-8.927,-7.576,7.269],[-6.481,-7.512,7.269],[-4.796,-7.661,7.269],[-2.387,-7.587,7.269],
		[-2.376,-5.626,7.269]],
	"primeur":[[0,-3.509],[1.618,-4.76],[3.658,-5.381],[3.971,-7.413],[4.557,-9.489],
		[3.441,-8.389],[-1.137,-8.285],[-3.048,-7.654],[-4.035,-6.249],[-3.658,-3.147],
		[-0.487,-2.899],[-2.389,-4.969],[-2.762,-7.683],[-3.787,-8.936],[-5.884,-9.921],
		[-6.001,-11.484],[4.867,-11.416,4.222],[4.892,-8.723,4.222],[3.434,-8.138,4.222],[0.344,-8.31,4.222],
		[-0.117,-7.693,4.222],[-0.16,-5.412,4.222],[-2.832,-4.171,4.222],[-4.871,-3.338,4.222],[-3.612,-3.107,4.222],
		[1.221,-3.114,4.222],[3.519,-2.312,4.222],[4.076,-4.508,4.222],[2.583,-4.716,4.222],[2.223,-3.893,4.222]],
	"libraire":[[0,-3.263],[1.829,-3.4],[1.676,-5.355],[1.083,-5.911],[-0.194,-6.141],
		[-0.034,-5.758],[1.734,-5.784],[2.12,-4.271],[4.241,-3.599],[5.16,-5.826],
		[4.853,-3.76],[0.253,-3.347],[-2.47,-3.342],[-2.043,-4.673],[-4.321,-4.67],
		[-4.511,-5.514],[-5.756,-5.765],[-5.932,-9.438],[-4.521,-9.714],[-4.294,-8.712],
		[-2.007,-8.632],[0.496,-8.538],[2.956,-8.802],[4.278,-8.926],[5.092,-7.659],
		[5.913,-9.491],[6.654,-10.07],[-4.659,-10.021,4.445],[-5.126,-8.244,4.445],[-4.528,-6.761,4.445],
		[-4.478,-3.246,4.445],[-5.947,-2.681,4.445],[-3.958,-2.886,4.445],[-3.949,-1.149,4.445],[-0.662,-1.017,4.445],
		[4.287,-1.027,4.445],[4.372,-3.136,4.445],[4.477,-5.317,4.445],[6.871,-5.683,4.445],[5.38,-5.979,4.445],
		[4.018,-6.386,4.445],[3.934,-8.836,4.445],[1.53,-8.64,4.445],[-3.198,-8.678,4.445],[-4.39,-8.916,4.445]],
	"potier":[[0,-2.208],[2.034,-2.151],[4.723,-2.353],[5.501,-4.126],[5.041,-6.831],
		[3.287,-6.276],[2.192,-5.736],[2.233,-3.094],[1.68,-2.069],[-0.317,-2.148],
		[-4.868,-2.339],[-7.843,-2.64],[-7.844,-5.751],[-6.848,-6.001],[-3.473,-5.818],
		[-2.229,-4.08],[-2.121,-5.863],[-6.269,-6.004],[-7.013,-7.211],[3.171,-7.174,3.924],
		[5.923,-6.419,3.924],[6.727,-5.102,3.924],[6.802,-3.691,3.924],[5.793,-3.41,3.924],[3.529,-3.528,3.924],
		[0.873,-3.208,3.924],[-0.149,-4.304,3.924],[0.039,-3.365,3.924],[-0.442,-2.759,3.924],[-2.789,-2.803,3.924],
		[-4.113,-3.718,3.924],[-6.544,-3.54,3.924],[-4.957,-3.812,3.924],[-3.349,-4.879,3.924],[-3.117,-3.446,3.924],
		[-2.911,-2.09,3.924],[-0.572,-2.897,3.924],[5.588,-3.415,3.924],[7.386,-2.981,3.924],[7.106,-1.553,3.924],
		[-1.566,-1.476,7.089],[-2.437,-3.076,7.089],[-5.948,-2.774,7.089],[-7.806,-2.926,7.089],[-7.728,-5.508,7.089],
		[-5.744,-6.939,7.089],[-1.077,-6.78,7.089],[0.129,-3.544,7.089],[2.408,-3.556,7.089],[2.537,-2.783,7.089],
		[5.814,-3.225,7.089],[6.715,-4.928,7.089],[5.809,-6.158,7.089]],
	"drapier":[[0,-2.974],[-3.23,-3.119],[-6.211,-3.626],[-5.001,-5.514],[-3.422,-6.539],
		[-3.194,-3.953],[-2.747,-2.81],[3.417,-2.529],[6.774,-3.03],[6.826,-4.544],
		[4.675,-4.146],[3.529,-5.819],[3.32,-5.884],[5.562,-6.144],[5.639,-8.029],
		[-4.602,-8.045,3.845],[-6.442,-6.659,3.845],[-6.861,-3.441,3.845],[-6.506,-1.308,3.845],[-4.235,-1.438,3.845],
		[-1.445,-1.565,3.845],[-1.43,-5.725,3.845],[1.026,-6.433,3.845],[4.263,-6.564,3.845],[6.707,-6.394,3.845],
		[6.861,-3.458,3.845],[6.451,-2.146,3.845],[3.647,-2.318,3.845],[3.229,-3.219,3.845],[2.011,-2.84,3.845]],
	"boulanger":[[0,-4.67],[4.669,-3.583],[8.375,-3.711],[9.253,-4.245],[9.341,-8.163],
		[4.079,-8.171],[0,-8.12],[-4.67,-7.969],[-5.131,-4.301],[-6.121,-5.58],
		[-6.926,-7.5],[-7.892,-8.111],[-7.901,-9.897],[2.718,-9.92,4.21],[2.754,-7.626,4.21],
		[0.68,-4.047,4.21],[-4.521,-4.076,4.21],[-6.974,-3.731,4.21],[-4.797,-4.102,4.21],[2.211,-4.081,4.21],
		[4.647,-6.514,4.21],[7.839,-6.415,4.21],[8.704,-5.229,4.21],[8.343,-2.083,4.21],[7.481,-1.908,4.21],
		[-1.85,-1.927,7.711],[-2.2,-4.321,7.711],[-4.145,-4.167,7.711],[-4.119,-7.831,7.711],[-1.129,-8.048,7.711],
		[-0.321,-3.968,7.711],[3.882,-3.906,7.711],[4.239,-7.673,7.711],[6.281,-8.151,7.711]],
	"horloger":[[0,-2.262],[-2.488,-2.739],[-2.511,-5.918],[-3.444,-4.58],[-7.88,-4.212],
		[-4.291,-4.065],[-2.383,-3.924],[-2.292,-2.38],[2.569,-2.346],[5.171,-3.721],
		[8.892,-3.766],[4.312,-3.998],[4.235,-7.316],[6.318,-7.481],[6.053,-9.814],
		[-4.447,-9.801,4.04],[-5.829,-7.22,4.04],[-7.116,-5.563,4.04],[-6.337,-3.189,4.04],[-6.104,-7.616,4.04],
		[-4.978,-8.026,4.04],[-2.827,-8.163,4.04],[4.907,-8.148,4.04],[5.321,-6.711,4.04],[5.418,-3.774,4.04],
		[6.631,-2.276,4.04]],
	"occasion":[[0,-7.794],[0,-13.523],[0,-8.32],[-8.574,-8.479],[-15.922,-8.601],
		[-15.887,-12.289],[-12.21,-12.326],[-12.165,-4.031],[-9.217,-3.987],[-5.884,-4.066],
		[-5.557,-7.968],[0.148,-8.156],[6.083,-8.167],[6.092,-3.377],[11.711,-3.144],
		[12.839,-3.305],[12.689,-8.404],[18.829,-8.854],[18.907,-9.443],[20.54,-9.608],
		[20.456,-13.455],[9.612,-13.445,3.87],[8.014,-11.637,3.87],[7.993,-8.682,3.87],[15.035,-8.783,3.87],
		[12.16,-8.564,3.87],[12.149,-3.424,3.87],[8.037,-3.325,3.87],[5.314,-2.628,3.87],[4.899,-2.192,3.87],
		[3.714,-2.037,3.87],[-5.442,-1.862,3.87],[-6.292,-4.568,3.87],[-6.248,-10.947,3.87],[-12.776,-11.74,3.87],
		[-13.942,-7.449,3.87],[-14.28,-5.806,3.87],[-12.844,-4.374,3.87],[-10.568,-3.206,3.87],[-8.138,-3.442,3.87],
		[-7.949,-6.211,3.87]],
	"armurerie":[[0,-5.074],[0,-3.747],[8.93,-3.729],[9.055,-7.445],[9.377,-12.179],
		[5.324,-12.294],[5.275,-8.347],[0.11,-8.299],[-5.677,-8.285],[-5.743,-4.143],
		[-10.745,-4.125],[-11.767,-4.257],[-11.891,-10.851],[-13.513,-10.946],[-13.518,-12.316],
		[-3.224,-12.313,3.94],[-3.201,-10.518,3.94],[-5.615,-10.523,3.94],[-5.748,-3.021,3.94],[-5.821,-10.528,3.94],
		[-3.37,-10.554,3.94],[0.03,-11.742,3.94],[7.544,-11.705,3.94],[6.167,-8.592,3.94],[6.224,-5.276,3.94],
		[5.889,-3.531,3.94],[12.592,-3.654,3.94],[12.697,-7.952,3.94],[10.732,-9.419,3.94],[7.036,-9.27,3.94]],
	"auberge":[[0,-6.623],[0.091,-14.996],[0.08,-7.265],[10.136,-7.265],[10.11,-11.858],
		[16.719,-11.897],[16.719,-16.882],[16.669,-11.932],[10.112,-11.937],[10.156,-7.238],
		[-13.447,-7.21],[-13.447,-14.929],[-21.422,-14.907],[-21.46,-17.658],[-9.367,-17.658,4.21],
		[-8.542,-10.536,4.21],[-13.623,-10.542,4.21],[-8.551,-10.542,4.21],[-8.551,-3.537,4.21],[-14.248,-3.537,4.21],
		[-8.471,-3.537,4.21],[0.011,-3.529,4.21],[8.574,-3.541,4.21],[14.493,-3.546,4.21],[8.561,-3.539,4.21],
		[8.571,-10.544,4.21],[13.615,-10.541,4.21],[8.566,-10.544,4.21],[8.576,-15.682,4.21],[20.513,-15.688,4.21],
		[20.537,-17.666,4.21],[9.19,-17.658,7.32],[8.58,-10.542,7.32],[14.347,-10.537,7.32],[8.554,-10.51,7.32],
		[8.602,-3.536,7.32],[14.424,-3.536,7.32],[8.578,-3.532,7.32],[-8.562,-3.531,7.32],[-15.426,-3.535,7.32],
		[-8.563,-3.54,7.32],[-8.567,-10.53,7.32],[-14.757,-10.539,7.32],[-8.572,-10.54,7.32],[-8.556,-17.968,7.32],
		[-15.074,-18.611,7.32]],
	"ecurie":[[0,-5.48],[-4.192,-5.499],[-4.263,-3.289],[-4.162,-6.617],[-2.612,-6.76],
		[0.01,-6.691],[0.862,-7.276],[0.852,-5.542],[4.161,-5.524],[4.152,-1.848],
		[4.121,-6.334],[7.451,-6.483],[7.524,-8.178],[8.342,-6.421],[8.303,-1.053]],
	"grange":[[0.006,-3.288],[3.847,-3.273],[4.777,-5.578],[5.914,-5.596],[4.161,-5.504],
		[3.83,-3.318],[-4.303,-3.341],[-4.789,-3.792],[-4.975,-3.73],[-5.054,-6.639],[-5.644,-6.644],
		[-4.721,-6.659],[2.125,-6.653,2.963],[2.047,-3.474,2.963],[4.834,-3.525,2.963],[4.745,-5.808,2.963],
		[2.132,-5.637,2.963],[1.842,-2.974,2.963]],
	"ferme":[[0,-4.566],[3.57,-4.566],[3.56,-3.324],[8.6,-3.324],[8.599,-10.217],
		[3.418,-10.219],[0,-10.22],[0,-5.953],[-9.787,-5.952],[-9.916,-2.811],
		[-9.934,-11.843],[-0.378,-11.843,3.588],[-0.013,-8.858,3.588],[-6.998,-8.896,3.588],[-0.013,-8.863,3.588],
		[0,-4.373,3.588],[6.423,-4.363,3.588],[6.42,-11.718,3.588],[6.42,-4.378,3.588],[8.872,-4.298,3.588],
		[0,-4.321,3.588],[-6.917,-4.354,3.588],[-8.542,-5.361,3.588],[-10.913,-5.371,3.588],[-9.281,-3.318,3.588],
		[-10.311,-3.223,3.588],[-8.544,-3.401,3.588],[-8.448,-1.123,3.588]],
	"palais":[[0,-20.56],[0,-16.52],[17.314,-16.52],[17.314,-34.7],[0,-34.7]],
	"eglise":[[0,-20.8],[8.611,-20.8],[0,-20.8],[0,-39.62],[0,-43.641,.332],
		[3,-43.069,.332],[3,-47.647,.332],[0,-47.647,.332],[-2.973,-47.647,.332],[-2.973,-42.012,.332],[0,-42.012,.332],
		[0,-34.415],[-15.553,-34.415],[-15.58,-23.116],[-19.037,-23.116],
		[-19.037,-11.758,4.686],[-12.364,-11.758,4.686],[-12.364,-31.25,4.686],
		[-16.908,-31.25,4.686],[-12.364,-31.25,4.686],[-12.364,-20.456,4.686],
		[-16.891,-20.456,4.686],[-12.364,-20.456,4.686],[-12.364,-4.978,4.686],
		[-16.792,-4.978,4.686],[-12.364,-4.978,4.686],[-12.364,-11.754,4.686],
		[-19.037,-11.754,4.686],[-19.037,-23.154],[-16.461,-23.154],
		[-16.452,-10.141],[-14.998,-9.843],[-14.998,-3.106]],
	"douves":[[0,-13,-3.4],[32,-13,-3.4],[32,-21,-3.4],[32,-46,-12.92],[32,-81,-12.92],
		[32,-98,-17.34],[32,-120.8,-17.34],[66.4,-120.8,-17.34],[66.4,-142.17,-17.34],
		[66.4,-105.9,-17.34],[66.4,-120.8,-17.34],[94.39,-120.8,-17.34],
		[94.39,-123.05,-17.34],[98.41,-123.05,-17.34],[98.41,-120.8,-17.34]],
}
var jeu:Node3D
var p:Node3D
var j:CharacterBody3D
var m:Control
var n:=0
var echecs:=0
var args:Dictionary={}
var vu:=""
var images:=false
var sortie:=""

func _initialize() -> void:
	call_deferred("_lancer")

func controle(ok:bool,nom:String) -> bool:
	n+=1
	if not ok:
		echecs+=1
		printerr("├ëcart ",vu," ┬À ",nom," ",j.position-p.salle.position if p.salle else j.position)
	return ok

func attendre(tours:=15) -> void:
	for i in tours: await physics_frame

func _lancer() -> void:
	for a in OS.get_cmdline_user_args(): args[a.get_slice("=",0)]=a.get_slice("=",1)
	images=DisplayServer.get_name()!="headless"
	sortie=args.get("--sortie","")
	if images and (not sortie.is_absolute_path() or DirAccess.make_dir_recursive_absolute(sortie)!=OK):
		printerr("Choisir un r├®pertoire de sortie absolu hors du jeu")
		quit(2)
		return
	jeu=load("res://horunka.tscn").instantiate()
	jeu.anomalies=jeu.Anomalies.new()
	OS.add_logger(jeu.anomalies)
	root.add_child(jeu)
	# Activer l'injection des axes apr├¿s l'initialisation normale pour isoler ce sc├®nario.
	jeu.test=true
	jeu.commande_test=Vector3.ZERO
	j=jeu.joueur
	p=jeu.passages
	m=jeu.interface
	if images:
		jeu.profil.provisoire=true
		jeu.profil.qualite(2)
		jeu.profil.donnees.soir=clampf(float(args.get("--soir","0")),0.,1.)
		jeu.profil.appliquer(root,false,true)
		jeu.village.regler(jeu.profil.donnees)
		p.regler()
		print("Profil ",jeu.Preferences.NOMS[jeu.profil.donnees.qualite]," ┬À soir ",jeu.profil.donnees.soir)
	if not jeu.demarre: jeu._jouer()
	await attendre()
	var filtres:String=args.get("--lieu","tout")
	var liste:Array=p.interieurs.cles if filtres=="tout" else Array(filtres.split(","))
	for cle:String in liste:
		vu=cle
		if not controle(p.interieurs.lieux.has(cle),"absent du catalogue"): continue
		var d:Dictionary=p.interieurs.plan_du_lieu(cle)
		if not controle(not d.is_empty(),"plan complet "+cle): continue
		if args.has("--paquets-interieurs"):
			controle(not ResourceLoader.exists("res://art/interieurs_001/"+cle+".glb"),"banque optionnelle absente avant la marche")
			print("PAQUET_ETAT avant ",OS.get_static_memory_usage())
		await etudier(cle,d)
		if args.has("--paquets-interieurs") and not args.has("--paquet-invalide"):
			controle(p.interieurs.paquets.montes.get(cle,false) and p.banques.is_empty() and not p.actif(),"paquet r├®ellement mont├®, salle et banques lib├®r├®es")
			print("PAQUET_ETAT apr├¿s ",OS.get_static_memory_usage())
		if not p.actif(): await autres_portes(d)
		print("Seuil ",cle," ┬À ",n," contr├┤les cumul├®s, ",echecs," ├®carts, ",snappedf(j.distance,.01)," m ├á pied")
	jeu.commande_test=Vector3.ZERO
	var bilan:Dictionary=jeu.anomalies.bilan()
	controle(bilan.scripts==0 and bilan.shaders==0,"moteur "+str(bilan))
	print("Acc├¿s 001    ",n," contr├┤les, ",echecs," ├®carts")
	jeu._fermer(1 if echecs else 0)

func capture(nom:String) -> void:
	if not images: return
	for i in int(args.get("--stabilisation","12")): await process_frame
	await RenderingServer.frame_post_draw
	var fichier:=sortie.path_join("2-"+vu+"-"+nom+".png")
	controle(root.get_texture().get_image().save_png(fichier)==OK,"capture "+nom)

# Les vues de recette ne doivent jamais porter les titres de lieu du HUD.
# Attendre leur disparition naturelle, sans d├®placer le joueur ni effacer le HUD.
func capture_marche(nom:String) -> void:
	if not images: return
	# Le titre de station est recalcul├® toutes les .39 s dans horunka.gd.
	# Une minuterie d├®j├á nulle au moment d'arr├¬ter la marche ne suffit donc pas :
	# exiger .75 s de calme cons├®cutif couvre la localisation et le redessin (.066 s).
	var minimum:=ceili(Engine.physics_ticks_per_second*.75)
	var delai:=Engine.physics_ticks_per_second*10
	var calme:=0
	while delai>0 and calme<minimum:
		await physics_frame
		calme=calme+1 if m.hud.temps<=0. and m.hud.depuis<=0. else 0
		delai-=1
	controle(calme>=minimum,"extinction stable des avis avant "+nom)
	await capture(nom)
	controle(m.hud.temps<=0. and m.hud.depuis<=0.,"titre et avis absents au rendu "+nom)

func touche(code:Key,unicode:=0) -> void:
	var e:=InputEventKey.new()
	e.keycode=code
	e.unicode=unicode
	e.pressed=true
	root.push_input(e)
	var relache:=e.duplicate() as InputEventKey
	relache.pressed=false
	root.push_input(relache)

# Option --clavier : ├®v├®nements r├®els de la fen├¬tre, pas un signal text_submitted simul├®.
func tester_clavier(cle:String,d:Dictionary) -> void:
	jeu.commande_forcee=true
	var recherche:=m.panneau.get_node_or_null("RechercheInterieur") as LineEdit
	if not controle(recherche!=null,"champ de recherche clavier"):
		jeu.commande_forcee=false
		return
	recherche.grab_focus()
	await process_frame
	touche(KEY_M,109)
	await process_frame
	controle(jeu.attente and m.page=="plan" and recherche.text=="m","M saisi sans fermer le plan")
	touche(KEY_TAB,9)
	await process_frame
	controle(jeu.attente and m.souterrain==cle and root.gui_get_focus_owner()!=recherche,"Tab quitte le champ sans changer de lieu")
	recherche.grab_focus()
	recherche.text=d.nom
	touche(KEY_ENTER,13)
	await process_frame
	controle(jeu.attente and m.souterrain==cle and m.reperes.has(int(d.id)),"Entr├®e trouve le nom sur la carte")
	# Apr├¿s la recherche, la commande globale M redevient disponible.
	touche(KEY_M,109)
	await process_frame
	controle(not jeu.attente,"M hors champ ferme le plan")
	touche(KEY_M,109)
	await process_frame
	m.choisir_passage(cle)
	await process_frame
	recherche=m.panneau.get_node_or_null("RechercheInterieur") as LineEdit
	if controle(recherche!=null,"champ retrouv├® apr├¿s M"):
		recherche.grab_focus()
		touche(KEY_ESCAPE)
		await process_frame
		controle(not jeu.attente,"├ëchap ferme m├¬me si le champ est actif")
	jeu.commande_forcee=false
	jeu._menu("plan")
	m.choisir_passage(cle)
	await process_frame

func face(angle:float,inclinaison:=0.) -> void:
	j.cap=angle
	j.tangage=inclinaison
	j.camera.rotation=Vector3(inclinaison,angle,0.)

func marcher(chemin:Array) -> bool:
	var a:Vector3=p.salle.position
	for cible:Array in chemin:
		var b:=Vector3(cible[0],float(cible[2]) if cible.size()>2 else .0,cible[1])+a
		var delta:Vector3=b-j.position
		delta.y=0.
		var delai:=ceili((delta.length()/4.12+1.25)*Engine.physics_ticks_per_second)
		var precedent:Vector3=j.position
		var calage:=0
		while delta.length()>.116 and delai>0:
			face(atan2(-delta.x,-delta.z))
			jeu.commande_test=Vector3.FORWARD*minf(1.,delta.length()*2.9)
			await physics_frame
			delta=b-j.position
			delta.y=0.
			delai-=1
			calage=calage+1 if j.position.distance_to(precedent)<.0025 else 0
			precedent=j.position
			if calage>18: break
		jeu.commande_test=Vector3.ZERO
		await attendre(7)
		if not controle(j.position.distance_to(b)<.245 and j.is_on_floor(),"marche vers "+str(cible)): return false
	return true

func franchir(id:int,dedans:bool) -> bool:
	if not controle(j.is_on_floor() and p.trouver()==id and not p._indication(id).is_empty(),"E au seuil "+str(id)): return false
	p.demander()
	if not controle(p.bascule==id,"d├®but du fondu"): return false
	await attendre(ceili(Engine.physics_ticks_per_second*.89))
	return controle(p.actif()==dedans and p.fondu<=0. and p.bascule==-1,"fin du fondu")

func liberations() -> void:
	controle(not p.actif() and p.salle==null and p.banques.is_empty() and p.lumieres.is_empty(),"lib├®ration")
	controle(j.collision_mask==7 and j.camera.environment==null and j.mobile.environment==null,"retour de lÔÇÖ├®clairage et des appuis")
	controle(jeu.village.is_processing() and jeu.village.visible and j.is_on_floor(),"retour sur le plateau")

func photos(cle:String,d:Dictionary) -> void:
	var ici:Vector3=j.position
	var initial:float=j.camera.fov
	var cible:String=args.get("--cadre","")
	j.basculer()
	var molette:=InputEventMouseButton.new()
	molette.pressed=true
	molette.alt_pressed=true
	molette.button_index=MOUSE_BUTTON_WHEEL_UP
	controle(p.interieurs.zoom(p,molette) and absf(j.mobile.fov-initial+1.)<.01,"zoom en vol")
	for nom:String in d.vues:
		if cible!="tout" and not nom in cible.split(","): continue
		var pose:Array=d.vues[nom]
		var point:Vector3=Vector3(pose[0],pose[1],pose[2])+p.salle.position
		var visee:Vector3=Vector3(pose[3],pose[4],pose[5])+p.salle.position
		j.mobile.global_position=point
		j.mobile.look_at(visee)
		j.mobile.fov=pose[6]
		j.cap=j.mobile.rotation.y
		j.tangage=j.mobile.rotation.x
		if pose.size()>9: j.mobile.rotate_object_local(Vector3.BACK,deg_to_rad(pose[9]))
		await attendre(4)
		controle(j.libre and j.mobile.global_position.distance_to(point)<.002,"position de la cam├®ra "+nom)
		controle(absf(j.mobile.fov-pose[6])<.001 and (-j.mobile.global_basis.z).dot(point.direction_to(visee))>.99999,"vis├®e "+nom)
		if images:
			m.hide()
			await capture(nom)
			m.show()
	j.basculer()
	await attendre(5)
	controle(j.position.distance_to(ici)<.037 and not j.libre and absf(j.mobile.fov-initial)<.001,"restitution "+cle)

func autres_portes(d:Dictionary) -> void:
	for lien:Dictionary in d.get("issues",[]):
		var id:=int(lien.id)
		p.interieurs.rejoindre(p,id)
		await attendre(26)
		controle(j.is_on_floor() and j.accessible(j.position),"recul ├á "+lien.rue)
		await capture("exterieur"+str(id))
		if not await franchir(id,true): return
		await capture("depuis"+str(id))
		var point:Vector3=p.interieurs.point_issue(lien)
		var axe:Vector3=p.interieurs.axe_interieur(lien)
		var but:Vector3=p.salle.position+point-axe*float(lien.accueil)
		controle(j.is_on_floor() and j.accessible(j.position) and j.position.distance_to(but)<.176,"arriv├®e depuis "+lien.rue)
		controle(p._indication(p.trouver()).is_empty(),"dos ├á la porte int├®rieure "+lien.rue)
		# La boutique relie r├®ellement les deux rues par l'all├®e sous l'horloge.
		if d.id==1009 and not args.has("--court"):
			var face_rue:=atan2(d.dehors[0],d.dehors[1])
			if not await marcher([[0.,-9.526],[0.,-2.249]]): return
			face(PI)
			if not await franchir(int(d.id),false): return
			liberations()
			var attendu:=Vector2(d.seuil[0],d.seuil[1])+Vector2(d.dehors[0],d.dehors[1])*float(d.recul)
			controle(Vector2(j.position.x,j.position.z).distance_to(attendu)<.185,"sortie c├┤t├® ├®tals")
			face(face_rue)
			if not await franchir(int(d.id),true): return
			if not await marcher([[0.,-9.526],[0.,-13.513]]): return
		face(atan2(-axe.x,-axe.z))
		await capture("interieur"+str(id))
		if not await franchir(id,false): return
		liberations()
		controle(j.accessible(j.position) and p._indication(p.trouver()).is_empty(),"retour vers "+lien.rue)
		var sortie_b:=Vector2(lien.seuil[0],lien.seuil[1])+Vector2(lien.dehors[0],lien.dehors[1])*float(lien.recul)
		controle(Vector2(j.position.x,j.position.z).distance_to(sortie_b)<.185,"ext├®rieur de "+lien.rue)
	for lien:Dictionary in d.get("traverses",[]):
		var id:=int(lien.id)
		p.interieurs.rejoindre(p,id)
		await attendre(26)
		controle(j.is_on_floor() and j.accessible(j.position),"d├®part de "+lien.rue)
		await capture("exterieur"+str(id))
		if not await franchir(id,false): return
		liberations()
		var ici:Vector2=Vector2(j.position.x,j.position.z)
		var face_b:Dictionary=p.interieurs.acces[int(lien.autre_cote)]
		var but:=Vector2(face_b.seuil[0],face_b.seuil[1])+Vector2(face_b.dehors[0],face_b.dehors[1])*float(face_b.recul)
		controle(j.accessible(j.position) and ici.distance_to(but)<.184,"autre c├┤t├® de "+lien.rue)
		controle(p._indication(p.trouver()).is_empty(),"sortie sans retour imm├®diat")
		await capture("apres"+str(id))

# Un trajet de toutes les vol├®es, du rez-de-chauss├®e au frein de la grande roue.
# Les angles de la ligne de foul├®e viennent du m├¬me trac├® que les solides Blender.
func parcours_helice(cle:String,d:Dictionary) -> Array:
	var trajet:Array=[[-.69,-2.36],[-.812,-4.427],[-3.118,-6.167]] if cle=="carillon" else [[.719,-2.493],[2.011,d.axe[-1][1]]]
	var dernier:Vector2
	var precedent:Vector2
	var h:=.0
	for i in d.volees.size():
		var v:Array=d.volees[i]
		var a:=Vector2(v[0],v[2])
		var b:=Vector2(v[3],v[5])
		var u:Vector2=a-.704*(b-a).normalized()
		if i==0 or a.distance_to(dernier)>.025:
			if i:
				var p1:=dernier+.662*(dernier-precedent).normalized()
				trajet.append([p1.x,p1.y,h])
				if d.has("coursive") and is_equal_approx(h,d.coursive[4]):
					var q:Array=d.coursive
					var axe:=[q[0]+q[2]*.631*sin(q[3]),q[1]+q[2]*.631*cos(q[3]),h]
					trajet.append(axe)
					for j in 33:
						var t:float=q[3]+j*(TAU/32.)
						trajet.append([q[0]+q[2]*sin(t),q[1]+q[2]*cos(t),h])
					trajet.append(axe)
					trajet.append([p1.x,p1.y,h])
			trajet.append([u.x,u.y,v[1]])
			trajet.append([a.x,a.y,v[1]])
		trajet.append([b.x,b.y,v[4]])
		dernier=b
		precedent=a
		h=v[4]
	var haut:=dernier+.676*(dernier-precedent).normalized()
	trajet.append([haut.x,haut.y,h])
	var sommet:=Vector3(d.machine[0],h,d.machine[1])
	trajet.append([sommet.x+1.746,sommet.z-.562,h])
	trajet.append([sommet.x+1.037,sommet.z-1.424,h])
	return trajet

func controle_vent(d:Dictionary) -> void:
	var bati:Node3D=jeu.village.plateau.bati
	var vent:float=bati.options.vent
	var relais:Node=p.salle.get_node("Entrainement")
	controle(relais.voisins.size()==3,"voiles des trois tours de la vall├®e")
	var angle:float=bati.phase
	bati.options.vent=1.
	await attendre(9)
	controle(not is_equal_approx(angle,bati.phase),"le vent entra├«ne les ailes")
	bati.options.vent=0.
	angle=bati.phase
	await attendre(8)
	var roue:float=p.surface.get_shader_parameter("phase_ailes")
	controle(is_equal_approx(angle,bati.phase),"arr├¬t des ailes sans vent")
	if d.has("moulin"): controle(is_equal_approx(roue,angle+bati.dephasage(d.moulin)),"transmission de la phase au rouet")
	bati.options.vent=vent

func etudier(cle:String,d:Dictionary) -> void:
	var id:=int(d.id)
	jeu._menu("plan")
	m.choisir_passage(cle)
	await process_frame
	if args.has("--clavier"): await tester_clavier(cle,d)
	if not controle(m.reperes.has(id),"bouton ext├®rieur"): return
	m.reperes[id].pressed.emit()
	await attendre(24)
	var dehors:=Vector3(d.dehors[0],0.,d.dehors[1])
	var direction:=atan2(dehors.x,dehors.z)
	var rue:=Vector2(j.position.x,j.position.z)
	var seuil:=Vector2(d.seuil[0],d.seuil[1])
	controle(absf(rue.distance_to(seuil)-d.recul)<.18,"recul ext├®rieur")
	controle(j.accessible(j.position),"espace devant le porche")
	controle(not p.actif() and p.banques.is_empty(),"pi├¿ce absente dans la rue")
	await capture("rue")
	var pose:Dictionary={}
	if id>=100001:
		var largeur:=5.
		for piece:Array in d.pieces:
			if piece.size()>=4: largeur=maxf(largeur,float(piece[2]))
		var exclus:Array[RID]=[j.get_rid()]
		pose=CadrageFacade.calculer(j.get_world_3d().direct_space_state,j.camera.global_position,dehors,float(d.recul),exclus,largeur)
		controle(pose.ok,"cadrage fa├ºade libre et d├®gagement de la rue")
		print("Fa├ºade ",cle," : recul libre ",snappedf(pose.recul,.001)," m ; FOV ",snappedf(pose.fov,.1),"┬░")
	if images and (pose.is_empty() or pose.ok):
		var fov_initial:float=j.mobile.fov
		j.basculer()
		if pose.is_empty():
			# Conserver les cadrages documentaires historiques.
			var ruelle:=cle in ["enseignes","infusions"]
			j.mobile.global_position+=dehors*(3.681 if ruelle else 8.15)+Vector3.UP*(.0 if ruelle else .43)
			j.mobile.rotation=Vector3(.256 if ruelle else .1,direction,0.)
		else:
			j.mobile.global_position=pose.position
			j.mobile.look_at(pose.cible)
			j.mobile.fov=pose.fov
		await capture("facade")
		j.basculer()
		j.mobile.fov=fov_initial
		await attendre()
	face(direction+PI)
	p.demander()
	controle(p.bascule<0,"dos ├á la porte")
	face(direction)
	if args.has("--paquet-invalide"):
		var position:Vector3=j.position
		controle(p.trouver()==id and not p._indication(id).is_empty(),"seuil visible malgr├® paquet absent ou invalide")
		p.demander()
		controle(p.bascule<0 and not p.actif() and p.fondu<=0.,"aucun fondu ni entr├®e si paquet invalide")
		controle(j.position.distance_to(position)<.001 and p.banques.is_empty() and jeu.village.visible and jeu.village.is_processing(),"rue et joueur conserv├®s")
		controle(String(args["--paquet-invalide"]) in p.interieurs.paquets.erreur and not p.interieurs.paquets.montes.has(cle),"raison du refus v├®rifi├®e avant tout montage")
		print("PAQUET_REFUS ",p.interieurs.paquets.erreur)
		return
	if not await franchir(id,true): return
	controle(p.entree==id and p.site==cle and p.niveau==0,"identit├® de la pi├¿ce")
	controle(not jeu.village.visible and not jeu.village.is_processing() and j.collision_mask==p.COUCHE,"isolation du secteur")
	controle(j.is_on_floor() and j.accessible(j.position),"arriv├®e")
	controle(p._indication(p.trouver()).is_empty(),"entr├®e sans rebond")
	if args.has("--sans-lanterne") and p.lanterne.visible: p.basculer_lanterne()
	await capture("arrivee")
	jeu._menu("plan")
	await process_frame
	controle(m.souterrain==cle and m.reperes.has(id) and m.carte.plan.id==id,"carte de lÔÇÖint├®rieur")
	await capture("plan")
	m.onglet_carte(1)
	m.onglet_carte(-1)
	controle(m.souterrain==cle and m.reperes.has(id),"changement dÔÇÖonglet")
	var cles:Array=p.interieurs.cles
	if cles.size()>4:
		var depart_page:=floori(cles.find(cle)/4.)
		PlansInterieurs.page(m,1)
		var attendu:=posmod(depart_page+1,ceili(cles.size()/4.))
		controle(m.souterrain==cles[4*attendu],"page suivante")
		PlansInterieurs.page(m,-1)
		controle(m.souterrain==cles[4*depart_page],"page pr├®c├®dente")
		PlansInterieurs.ouvrir(m,cle)
	jeu._jouer()
	await photos(cle,d)
	if not m.mini or not m.mini.ouverte: m.carte_en_jeu(false,false)
	m.mini.suivre(j.position,j.cap,null)
	controle(m.mini.site==cle and m.mini.galerie.plan.id==id,"mini-carte")
	var etat:bool=p.lanterne.visible
	p.basculer_lanterne()
	controle(p.lanterne.visible!=etat,"lanterne")
	p.basculer_lanterne()
	var depart:Vector3=j.position
	var trajet:Array=d.get("parcours",Itineraires.get(cle,[])).duplicate()
	if d.get("abords",{}).has("voiles"):
		await controle_vent(d)
		if d.has("moulin"): trajet=parcours_helice(cle,d)
	if not args.has("--court") and not trajet.is_empty():
		var succes:=await marcher(trajet)
		if succes:
			await capture_marche("fin_parcours")
			if cle in ["enseignes","infusions"]:
				# Tester les deux rues en continu, avec lib├®ration et reprise depuis le revers.
				var retour:Dictionary=d.issues[0]
				var axe:Vector3=p.interieurs.axe_interieur(retour)
				face(atan2(-axe.x,-axe.z))
				if not await franchir(int(retour.id),false): return
				liberations()
				var attendu:=Vector2(retour.seuil[0],retour.seuil[1])+Vector2(retour.dehors[0],retour.dehors[1])*float(retour.recul)
				controle(Vector2(j.position.x,j.position.z).distance_to(attendu)<.185,"revers de lÔÇÖarcade")
				face(atan2(retour.dehors[0],retour.dehors[1]))
				if not await franchir(int(retour.id),true): return
				controle(p._indication(p.trouver()).is_empty(),"retour vers lÔÇÖescalier")
			trajet.pop_back()
			trajet.reverse()
			trajet.append([0.,-float(d.get("accueil",2.29))])
			succes=await marcher(trajet)
		if not succes:
			j.placer(depart+Vector3.UP*.06,PI,0.,true)
			await attendre()
	face(PI)
	await capture_marche("sortie_interieure")
	if not await franchir(id,false):
		p.liberer()
		return
	liberations()
	face(direction)
	if not await franchir(id,true): return
	jeu._menu("plan")
	if not controle(m.reperes.has(id),"bouton retour"): return
	m.reperes[id].pressed.emit()
	await attendre(21)
	liberations()