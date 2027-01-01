"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03954'
SCENE='E03954'
ROW={'origin': 'E03954', 'entrance_id': '103954', 'model': 'Cite10', 'sx': '0.887777785', 'sy': '1.024257183', 'sz': '0.916379283', 'shell_width': '14.772622340', 'shell_depth': '9.383723855', 'ground_storey_height': '4.128780705', 'upper_storey_height': '3.185439839', 'storeys': '2', 'door_width': '2.006377794', 'door_height': '2.808513196', 'door_local_x': '0.000000000', 'threshold_x': '4433.465484619', 'threshold_z': '2137.109311218', 'outward_x': '0.384778658', 'outward_z': '-0.923008876'}
PROFILE=['Cercle des lettres de promenade', 'Cercle des lettres de promenade', 'occupants partagent lettres et carte', 'cercle_des_lettres_de_promenade', 'lettres', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:writingcase:bridge']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
