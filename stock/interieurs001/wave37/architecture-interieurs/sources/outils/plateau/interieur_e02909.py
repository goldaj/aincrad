"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02909'
SCENE='E02909'
ROW={'origin': 'E02909', 'entrance_id': '102909', 'model': 'Cite4', 'sx': '0.931111087', 'sy': '1.028197527', 'sz': '1.124137925', 'shell_width': '15.493688480', 'shell_depth': '11.511172354', 'ground_storey_height': '3.936968331', 'upper_storey_height': '3.197694309', 'storeys': '2', 'door_width': '2.104311056', 'door_height': '2.819317619', 'door_local_x': '0.000000000', 'threshold_x': '2068.915747986', 'threshold_z': '1927.548958130', 'outward_x': '-0.271776404', 'outward_z': '0.962360424'}
PROFILE=['Atelier des collations de veillée', 'Atelier des collations de veillée', 'occupants partagent tasses et formes', 'atelier_des_collations_de_veillée', 'tasses', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:breadboard:scale']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
