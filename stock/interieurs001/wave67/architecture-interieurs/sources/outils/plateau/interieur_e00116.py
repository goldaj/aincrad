"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00116'
SCENE='E00116'
ROW={'origin': 'E00116', 'entrance_id': '100116', 'model': 'Cite3', 'sx': '1.249999944', 'sy': '1.131882071', 'sz': '1.251724179', 'shell_width': '20.799999069', 'shell_depth': '12.817655594', 'ground_storey_height': '4.064588519', 'upper_storey_height': '3.520153242', 'storeys': '3', 'door_width': '2.824999874', 'door_height': '3.103620640', 'door_local_x': '0.000000000', 'threshold_x': '3164.172932892', 'threshold_z': '1250.262468872', 'outward_x': '0.326558128', 'outward_z': '-0.945177121'}
PROFILE=['Bureau des inventaires de clochettes de marché', 'Bureau des inventaires de clochettes de marché', 'occupants partagent lettres et formes', 'bureau_des_inventaires_de_clochettes_de_marché', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:bell:scale']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
