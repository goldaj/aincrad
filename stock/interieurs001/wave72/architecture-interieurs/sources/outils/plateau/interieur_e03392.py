"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03392'
SCENE='E03392'
ROW={'origin': 'E03392', 'entrance_id': '103392', 'model': 'Cite0', 'sx': '1.301666706', 'sy': '1.063380122', 'sz': '0.826724153', 'shell_width': '21.659733989', 'shell_depth': '8.465655322', 'ground_storey_height': '4.071682488', 'upper_storey_height': '3.307112180', 'storeys': '2', 'door_width': '2.941766756', 'door_height': '2.915788295', 'door_local_x': '0.000000000', 'threshold_x': '2303.349446411', 'threshold_z': '2023.534505920', 'outward_x': '-0.262357605', 'outward_z': '0.964970718'}
PROFILE=['Cabinet des pots à peser de petits jardins', 'Cabinet des pots à peser de petits jardins', 'occupants partagent herbier et formes', 'cabinet_des_pots_à_peser_de_petits_jardins', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:planter:scale']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
