"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04380'
SCENE='E04380'
ROW={'origin': 'E04380', 'entrance_id': '104380', 'model': 'Cite1', 'sx': '0.815555560', 'sy': '1.038090944', 'sz': '1.071551729', 'shell_width': '13.570844518', 'shell_depth': '10.972689702', 'ground_storey_height': '3.879345859', 'upper_storey_height': '3.228462837', 'storeys': '3', 'door_width': '1.843155566', 'door_height': '2.846445369', 'door_local_x': '0.000000000', 'threshold_x': '4891.478903809', 'threshold_z': '2210.563463440', 'outward_x': '-0.694658366', 'outward_z': '-0.719339805'}
PROFILE=['Atelier des lettres botaniques', 'Atelier des lettres botaniques', 'occupants partagent lettres et herbier', 'atelier_des_lettres_botaniques', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:quillstand:herbariumopen']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
