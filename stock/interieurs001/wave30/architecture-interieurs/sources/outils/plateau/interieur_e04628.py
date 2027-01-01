"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04628'
SCENE='E04628'
ROW={'origin': 'E04628', 'entrance_id': '104628', 'model': 'Cite4', 'sx': '0.832222250', 'sy': '0.945034027', 'sz': '0.923275844', 'shell_width': '13.848178244', 'shell_depth': '9.454344641', 'ground_storey_height': '3.618535290', 'upper_storey_height': '2.939055824', 'storeys': '2', 'door_width': '1.880822286', 'door_height': '2.591283302', 'door_local_x': '0.000000000', 'threshold_x': '2175.718952332', 'threshold_z': '2251.627595825', 'outward_x': '0.602651020', 'outward_z': '-0.798004855'}
PROFILE=['Maison des lettres et livres', 'Maison des lettres et livres', 'occupants partagent lettres et volumes', 'maison_des_lettres_et_livres', 'lettres', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:writingcase:bookrest']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
