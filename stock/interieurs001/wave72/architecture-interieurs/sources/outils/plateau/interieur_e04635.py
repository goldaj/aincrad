"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04635'
SCENE='E04635'
ROW={'origin': 'E04635', 'entrance_id': '104635', 'model': 'Cite0', 'sx': '1.140555600', 'sy': '0.961290598', 'sz': '0.845689654', 'shell_width': '18.978845182', 'shell_depth': '8.659862061', 'ground_storey_height': '3.680781699', 'upper_storey_height': '2.989613760', 'storeys': '2', 'door_width': '2.577655656', 'door_height': '2.635858819', 'door_local_x': '0.000000000', 'threshold_x': '1461.053260345', 'threshold_z': '2259.751128540', 'outward_x': '-0.424199400', 'outward_z': '0.905568810'}
PROFILE=['Bureau des poids pour petits tiroirs', 'Bureau des poids pour petits tiroirs', 'occupants partagent formes et effets', 'bureau_des_poids_pour_petits_tiroirs', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:scale:memorybox']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
