"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04964'
SCENE='E04964'
ROW={'origin': 'E04964', 'entrance_id': '104964', 'model': 'Cite1', 'sx': '1.104999981', 'sy': '1.088305831', 'sz': '0.882758614', 'shell_width': '18.387199679', 'shell_depth': '9.039448203', 'ground_storey_height': '4.066998890', 'upper_storey_height': '3.384631134', 'storeys': '3', 'door_width': '2.497299956', 'door_height': '2.984134588', 'door_local_x': '0.000000000', 'threshold_x': '1495.221396637', 'threshold_z': '2313.748437195', 'outward_x': '-0.435545360', 'outward_z': '0.900166784'}
PROFILE=['Atelier des objets de table', 'Atelier des objets de table', 'occupants partagent formes et graphique', 'atelier_des_objets_de_table', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:breadboard:scale']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
