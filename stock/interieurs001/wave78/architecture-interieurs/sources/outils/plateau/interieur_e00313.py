"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00313'
SCENE='E00313'
ROW={'origin': 'E00313', 'entrance_id': '100313', 'model': 'Cite1', 'sx': '0.989999989', 'sy': '0.961155117', 'sz': '0.977586212', 'shell_width': '16.473599817', 'shell_depth': '10.010482814', 'ground_storey_height': '3.591836671', 'upper_storey_height': '2.989192412', 'storeys': '3', 'door_width': '2.237399975', 'door_height': '2.635487330', 'door_local_x': '0.000000000', 'threshold_x': '2210.497628174', 'threshold_z': '1328.953176270', 'outward_x': '0.562949199', 'outward_z': '-0.826491500'}
PROFILE=['Atelier des flacons pour bains de rubans bleus', 'Atelier des flacons pour bains de rubans bleus', 'occupants partagent formes et effets', 'atelier_des_flacons_pour_bains_de_rubans_bleus', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:bottle:weavepanel']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
