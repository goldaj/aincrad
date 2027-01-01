"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00523'
SCENE='E00523'
ROW={'origin': 'E00523', 'entrance_id': '100523', 'model': 'Cite9', 'sx': '1.069444408', 'sy': '1.029982924', 'sz': '0.973275886', 'shell_width': '17.795554953', 'shell_depth': '9.966345070', 'ground_storey_height': '3.849046189', 'upper_storey_height': '3.203246895', 'storeys': '3', 'door_width': '2.416944363', 'door_height': '2.824213179', 'door_local_x': '0.000000000', 'threshold_x': '2076.016344795', 'threshold_z': '1406.546110229', 'outward_x': '0.121696119', 'outward_z': '0.992567406'}
PROFILE=['Salle des lectures de la cité', 'Salle des lectures de la cité', 'occupants partagent volumes et lettres', 'salle_des_lectures_de_la_cité', 'volumes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bookrest:writingcase']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
