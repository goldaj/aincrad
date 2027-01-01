"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03999'
SCENE='E03999'
ROW={'origin': 'E03999', 'entrance_id': '103999', 'model': 'Cite3', 'sx': '0.934444433', 'sy': '1.075412393', 'sz': '1.081896581', 'shell_width': '15.549155364', 'shell_depth': '11.078620992', 'ground_storey_height': '3.861805902', 'upper_storey_height': '3.344532541', 'storeys': '3', 'door_width': '2.111844418', 'door_height': '2.948780781', 'door_local_x': '0.000000000', 'threshold_x': '3784.771249390', 'threshold_z': '2144.774826660', 'outward_x': '0.316145825', 'outward_z': '-0.948710608'}
PROFILE=['Atelier de mesure des racines en pots', 'Atelier de mesure des racines en pots', 'occupants partagent herbier et formes', 'atelier_de_mesure_des_racines_en_pots', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:planter:scale']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
