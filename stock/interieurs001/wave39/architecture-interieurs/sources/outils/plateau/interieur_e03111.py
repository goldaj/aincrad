"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03111'
SCENE='E03111'
ROW={'origin': 'E03111', 'entrance_id': '103111', 'model': 'Cite7', 'sx': '0.829444462', 'sy': '0.976858318', 'sz': '0.937931027', 'shell_width': '13.801955846', 'shell_depth': '9.604413716', 'ground_storey_height': '3.507898219', 'upper_storey_height': '3.038029369', 'storeys': '3', 'door_width': '1.874544484', 'door_height': '2.678545508', 'door_local_x': '0.000000000', 'threshold_x': '2343.041319122', 'threshold_z': '1958.766745300', 'outward_x': '0.522944909', 'outward_z': '-0.852366483'}
PROFILE=['Salle des cartes de brouillard', 'Salle des cartes de brouillard', 'occupants partagent carte et lettres', 'salle_des_cartes_de_brouillard', 'carte', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:routeboard:writingcase']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
