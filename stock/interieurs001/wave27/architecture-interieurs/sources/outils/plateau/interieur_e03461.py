"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03461'
SCENE='E03461'
ROW={'origin': 'E03461', 'entrance_id': '103461', 'model': 'Cite10', 'sx': '1.223333373', 'sy': '1.034765363', 'sz': '1.021551714', 'shell_width': '20.356267327', 'shell_depth': '10.460689550', 'ground_storey_height': '4.171139177', 'upper_storey_height': '3.218120278', 'storeys': '2', 'door_width': '2.764733423', 'door_height': '2.837326625', 'door_local_x': '0.000000000', 'threshold_x': '4714.719697876', 'threshold_z': '2030.146089783', 'outward_x': '-0.478078771', 'outward_z': '-0.878316964'}
PROFILE=['Atelier des jardins en pots de la maison', 'Atelier des jardins en pots de la maison', 'occupants partagent herbier et formes', 'jardins_en_pots_de_la_maison', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:planter:herbariumopen']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
