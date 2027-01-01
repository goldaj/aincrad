"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02399'
SCENE='E02399'
ROW={'origin': 'E02399', 'entrance_id': '102399', 'model': 'Cite8', 'sx': '0.712777771', 'sy': '1.082740068', 'sz': '1.205172427', 'shell_width': '11.860622117', 'shell_depth': '12.340965651', 'ground_storey_height': '4.145811722', 'upper_storey_height': '3.367321613', 'storeys': '2', 'door_width': '1.610877763', 'door_height': '2.968873268', 'door_local_x': '0.000000000', 'threshold_x': '2651.599713135', 'threshold_z': '1823.391556396', 'outward_x': '-0.581839126', 'outward_z': '-0.813303899'}
PROFILE=['Cercle des jeux de clochettes', 'Cercle des jeux de clochettes', 'occupants partagent jetons et formes', 'cercle_des_jeux_de_clochettes', 'jetons', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:bell:gameboard']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
