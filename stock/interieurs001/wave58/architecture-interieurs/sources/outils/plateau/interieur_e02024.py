"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02024'
SCENE='E02024'
ROW={'origin': 'E02024', 'entrance_id': '102024', 'model': 'Cite8', 'sx': '0.697777775', 'sy': '0.980683744', 'sz': '1.128448254', 'shell_width': '11.611022175', 'shell_depth': '11.555310124', 'ground_storey_height': '3.755038056', 'upper_storey_height': '3.049926444', 'storeys': '2', 'door_width': '1.576977771', 'door_height': '2.689034826', 'door_local_x': '0.000000000', 'threshold_x': '3647.707026367', 'threshold_z': '1765.186830444', 'outward_x': '-0.357064079', 'outward_z': '0.934079891'}
PROFILE=['Maison des conservateurs de fioles de cuisine', 'Maison des conservateurs de fioles de cuisine', 'occupants partagent formes et lettres', 'maison_des_conservateurs_de_fioles_de_cuisine', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:bottle:breadboard']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
