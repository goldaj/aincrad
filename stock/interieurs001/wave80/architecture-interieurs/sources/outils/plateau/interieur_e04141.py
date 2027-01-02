"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04141'
SCENE='E04141'
ROW={'origin': 'E04141', 'entrance_id': '104141', 'model': 'Cite11', 'sx': '0.698888902', 'sy': '1.117559791', 'sz': '1.240517253', 'shell_width': '11.629511324', 'shell_depth': '12.702896669', 'ground_storey_height': '4.013157208', 'upper_storey_height': '3.475610949', 'storeys': '3', 'door_width': '1.579488918', 'door_height': '3.064348946', 'door_local_x': '0.000000000', 'threshold_x': '3464.465443115', 'threshold_z': '2178.456869507', 'outward_x': '-0.657243709', 'outward_z': '0.753678119'}
PROFILE=['Salle de lecture des échantillons de graines', 'Salle de lecture des échantillons de graines', 'occupants partagent lettres et herbier', 'salle_de_lecture_des_échantillons_de_graines', 'lettres', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:bookrest:seedbox']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
