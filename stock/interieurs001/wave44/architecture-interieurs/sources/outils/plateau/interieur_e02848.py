"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02848'
SCENE='E02848'
ROW={'origin': 'E02848', 'entrance_id': '102848', 'model': 'Cite9', 'sx': '1.118333381', 'sy': '0.961896062', 'sz': '1.264655221', 'shell_width': '18.609067452', 'shell_depth': '12.950069459', 'ground_storey_height': '3.594605583', 'upper_storey_height': '2.991496753', 'storeys': '3', 'door_width': '2.527433440', 'door_height': '2.637519002', 'door_local_x': '0.000000000', 'threshold_x': '1122.098040066', 'threshold_z': '1904.355130005', 'outward_x': '-0.008028428', 'outward_z': '-0.999967772'}
PROFILE=['Salle des dessins de chapiteaux', 'Salle des dessins de chapiteaux', 'occupants partagent formes et graphique', 'salle_des_dessins_de_chapiteaux', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:moulding:top']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
