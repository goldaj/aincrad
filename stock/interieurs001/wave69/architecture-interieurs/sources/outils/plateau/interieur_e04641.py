"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04641'
SCENE='E04641'
ROW={'origin': 'E04641', 'entrance_id': '104641', 'model': 'Cite3', 'sx': '1.236666654', 'sy': '1.050319791', 'sz': '0.966379298', 'shell_width': '20.578133117', 'shell_depth': '9.895724015', 'ground_storey_height': '3.771698369', 'upper_storey_height': '3.266494550', 'storeys': '3', 'door_width': '2.794866637', 'door_height': '2.879976866', 'door_local_x': '0.000000000', 'threshold_x': '1865.937810516', 'threshold_z': '2252.027709045', 'outward_x': '-0.271272477', 'outward_z': '-0.962502594'}
PROFILE=['Maison des pots de fleurs de salle à manger', 'Maison des pots de fleurs de salle à manger', 'occupants partagent herbier et effets', 'maison_des_pots_de_fleurs_de_salle_à_manger', 'herbier', 'effets', 'effets', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:planter:breadboard']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
