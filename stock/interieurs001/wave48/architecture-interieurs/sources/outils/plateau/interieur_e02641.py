"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02641'
SCENE='E02641'
ROW={'origin': 'E02641', 'entrance_id': '102641', 'model': 'Cite3', 'sx': '1.401666711', 'sy': '0.985443950', 'sz': '0.985344859', 'shell_width': '23.323734071', 'shell_depth': '10.089931353', 'ground_storey_height': '3.538729223', 'upper_storey_height': '3.064730684', 'storeys': '3', 'door_width': '3.167766767', 'door_height': '2.702087310', 'door_local_x': '0.000000000', 'threshold_x': '2262.681530151', 'threshold_z': '1870.385643005', 'outward_x': '0.521605375', 'outward_z': '-0.853186868'}
PROFILE=['Salon des lecteurs de botanique', 'Salon des lecteurs de botanique', 'occupants partagent lettres et herbier', 'salon_des_lecteurs_de_botanique', 'lettres', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:bookrest:herbariumopen']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
