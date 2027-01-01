"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00431'
SCENE='E00431'
ROW={'origin': 'E00431', 'entrance_id': '100431', 'model': 'Cite6', 'sx': '1.001666701', 'sy': '0.967539847', 'sz': '1.182758639', 'shell_width': '16.667733905', 'shell_depth': '12.111448468', 'ground_storey_height': '3.900153123', 'upper_storey_height': '3.009048924', 'storeys': '2', 'door_width': '2.263766744', 'door_height': '2.652994260', 'door_local_x': '0.000000000', 'threshold_x': '2060.787482605', 'threshold_z': '1376.936325989', 'outward_x': '-0.560205352', 'outward_z': '0.828353767'}
PROFILE=['Salle des essais de compas', 'Salle des essais de compas', 'occupants partagent formes et graphique', 'salle_des_essais_de_compas', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:measure:top']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
