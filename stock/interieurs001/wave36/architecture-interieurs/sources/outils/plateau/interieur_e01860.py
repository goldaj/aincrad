"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01860'
SCENE='E01860'
ROW={'origin': 'E01860', 'entrance_id': '101860', 'model': 'Cite0', 'sx': '0.903333351', 'sy': '1.037415385', 'sz': '1.053448308', 'shell_width': '15.031466957', 'shell_depth': '10.787310669', 'ground_storey_height': '3.972263510', 'upper_storey_height': '3.226361848', 'storeys': '2', 'door_width': '2.041533373', 'door_height': '2.844592986', 'door_local_x': '0.000000000', 'threshold_x': '4455.258273315', 'threshold_z': '1718.554226379', 'outward_x': '0.372339926', 'outward_z': '-0.928096428'}
PROFILE=['Maison des carnets de recettes', 'Maison des carnets de recettes', 'occupants partagent tasses et volumes', 'maison_des_carnets_de_recettes', 'tasses', 'effets', 'volumes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:breadboard:quillstand']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
