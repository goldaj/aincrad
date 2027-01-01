"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03872'
SCENE='E03872'
ROW={'origin': 'E03872', 'entrance_id': '103872', 'model': 'Cite11', 'sx': '1.362777723', 'sy': '1.011390924', 'sz': '1.041379301', 'shell_width': '22.676621314', 'shell_depth': '10.663724042', 'ground_storey_height': '3.631904810', 'upper_storey_height': '3.145425775', 'storeys': '3', 'door_width': '3.079877654', 'door_height': '2.773233915', 'door_local_x': '0.000000000', 'threshold_x': '1845.181712952', 'threshold_z': '2121.242618408', 'outward_x': '-0.311008216', 'outward_z': '-0.950407223'}
PROFILE=['Maison des gardes de tissus de cuisine', 'Maison des gardes de tissus de cuisine', 'occupants partagent formes et lettres', 'maison_des_gardes_de_tissus_de_cuisine', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:loom:breadboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
