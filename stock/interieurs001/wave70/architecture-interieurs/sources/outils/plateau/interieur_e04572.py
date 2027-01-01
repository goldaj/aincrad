"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04572'
SCENE='E04572'
ROW={'origin': 'E04572', 'entrance_id': '104572', 'model': 'Cite0', 'sx': '1.349999979', 'sy': '1.037160397', 'sz': '1.262931030', 'shell_width': '22.463999658', 'shell_depth': '12.932413752', 'ground_storey_height': '3.971287158', 'upper_storey_height': '3.225568833', 'storeys': '2', 'door_width': '3.050999954', 'door_height': '2.843893807', 'door_local_x': '0.000000000', 'threshold_x': '4122.868503571', 'threshold_z': '2239.754703369', 'outward_x': '0.214735339', 'outward_z': '-0.976672276'}
PROFILE=['Salle de pesée des cloches et des flacons', 'Salle de pesée des cloches et des flacons', 'occupants partagent formes et effets', 'salle_de_pesée_des_cloches_et_des_flacons', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:scale:bell']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
