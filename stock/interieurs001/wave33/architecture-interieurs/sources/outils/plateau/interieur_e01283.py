"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01283'
SCENE='E01283'
ROW={'origin': 'E01283', 'entrance_id': '101283', 'model': 'Cite8', 'sx': '0.735555532', 'sy': '1.051818609', 'sz': '0.941379282', 'shell_width': '12.239644054', 'shell_depth': '9.639723844', 'ground_storey_height': '4.027413455', 'upper_storey_height': '3.271155875', 'storeys': '2', 'door_width': '1.662355502', 'door_height': '2.884086627', 'door_local_x': '0.000000000', 'threshold_x': '3683.006704025', 'threshold_z': '1599.997887268', 'outward_x': '0.140382844', 'outward_z': '-0.990097297'}
PROFILE=['Maison des écritoires du soir', 'Maison des écritoires du soir', 'occupants partagent lettres et volumes', 'maison_des_écritoires_du_soir', 'lettres', 'effets', 'volumes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:candlestand:writingcase']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
