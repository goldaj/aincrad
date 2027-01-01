"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04759'
SCENE='E04759'
ROW={'origin': 'E04759', 'entrance_id': '104759', 'model': 'Cite7', 'sx': '1.124444442', 'sy': '1.056314707', 'sz': '1.019827604', 'shell_width': '18.710755518', 'shell_depth': '10.443034663', 'ground_storey_height': '3.793226112', 'upper_storey_height': '3.285138738', 'storeys': '3', 'door_width': '2.541244439', 'door_height': '2.896414926', 'door_local_x': '0.000000000', 'threshold_x': '3634.388319702', 'threshold_z': '2272.041823120', 'outward_x': '-0.517429713', 'outward_z': '-0.855725711'}
PROFILE=['Salle des moulures de panneaux de jardin de printemps', 'Salle des moulures de panneaux de jardin de printemps', 'occupants partagent formes et herbier', 'salle_des_moulures_de_panneaux_de_jardin_de_printemps', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:moulding:rake']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
