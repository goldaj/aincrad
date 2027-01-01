"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04068'
SCENE='E04068'
ROW={'origin': 'E04068', 'entrance_id': '104068', 'model': 'Cite1', 'sx': '0.920000014', 'sy': '1.040073037', 'sz': '1.009482764', 'shell_width': '15.308800237', 'shell_depth': '10.337103505', 'ground_storey_height': '3.886752940', 'upper_storey_height': '3.234627146', 'storeys': '3', 'door_width': '2.079200032', 'door_height': '2.851880268', 'door_local_x': '0.000000000', 'threshold_x': '2452.181612854', 'threshold_z': '2165.719320679', 'outward_x': '-0.549168682', 'outward_z': '0.835711528'}
PROFILE=['Atelier des cadres de tapisserie', 'Atelier des cadres de tapisserie', 'occupants partagent formes et graphique', 'atelier_des_cadres_de_tapisserie', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:weavepanel:modelarch']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
