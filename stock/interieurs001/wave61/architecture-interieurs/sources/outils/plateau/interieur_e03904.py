"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03904'
SCENE='E03904'
ROW={'origin': 'E03904', 'entrance_id': '103904', 'model': 'Cite4', 'sx': '1.010000012', 'sy': '1.068913579', 'sz': '1.062068953', 'shell_width': '16.806400205', 'shell_depth': '10.875586083', 'ground_storey_height': '4.092870094', 'upper_storey_height': '3.324321231', 'storeys': '2', 'door_width': '2.282600028', 'door_height': '2.930961034', 'door_local_x': '0.000000000', 'threshold_x': '1182.291467743', 'threshold_z': '2125.924408264', 'outward_x': '0.344151343', 'outward_z': '-0.938914188'}
PROFILE=['Maison des gardes de tissus de halte de jardin', 'Maison des gardes de tissus de halte de jardin', 'occupants partagent formes et herbier', 'maison_des_gardes_de_tissus_de_halte_de_jardin', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:loom:planter']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
