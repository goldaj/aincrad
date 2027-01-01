"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02300'
SCENE='E02300'
ROW={'origin': 'E02300', 'entrance_id': '102300', 'model': 'Cite0', 'sx': '0.951666675', 'sy': '1.017338037', 'sz': '0.999999992', 'shell_width': '15.835733470', 'shell_depth': '10.239999914', 'ground_storey_height': '3.895387346', 'upper_storey_height': '3.163921297', 'storeys': '2', 'door_width': '2.150766685', 'door_height': '2.789540899', 'door_local_x': '0.000000000', 'threshold_x': '4033.004994354', 'threshold_z': '1805.030130310', 'outward_x': '0.290034132', 'outward_z': '-0.957016302'}
PROFILE=['Atelier des mosaïques de treille', 'Atelier des mosaïques de treille', 'occupants partagent graphique et formes', 'atelier_des_mosaïques_de_treille', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:tilemodel:planter']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
