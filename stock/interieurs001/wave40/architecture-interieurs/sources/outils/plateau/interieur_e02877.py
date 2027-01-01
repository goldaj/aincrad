"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02877'
SCENE='E02877'
ROW={'origin': 'E02877', 'entrance_id': '102877', 'model': 'Cite10', 'sx': '0.727222199', 'sy': '1.006381869', 'sz': '1.229310323', 'shell_width': '12.100977399', 'shell_depth': '12.588137705', 'ground_storey_height': '4.056725315', 'upper_storey_height': '3.129847614', 'storeys': '2', 'door_width': '1.643522171', 'door_height': '2.759499086', 'door_local_x': '0.000000000', 'threshold_x': '3684.599782104', 'threshold_z': '1911.465522461', 'outward_x': '0.359019651', 'outward_z': '-0.933330001'}
PROFILE=['Maison des préparateurs de salles', 'Maison des préparateurs de salles', 'occupants partagent formes et lettres', 'maison_des_préparateurs_de_salles', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:duster:breadboard']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
