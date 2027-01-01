"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03821'
SCENE='E03821'
ROW={'origin': 'E03821', 'entrance_id': '103821', 'model': 'Cite9', 'sx': '1.017222203', 'sy': '0.969565690', 'sz': '1.100862015', 'shell_width': '16.926577464', 'shell_depth': '11.272827030', 'ground_storey_height': '3.623266982', 'upper_storey_height': '3.015349295', 'storeys': '3', 'door_width': '2.298922180', 'door_height': '2.658549121', 'door_local_x': '0.000000000', 'threshold_x': '3978.453714905', 'threshold_z': '2122.278191528', 'outward_x': '-0.235311754', 'outward_z': '0.971919944'}
PROFILE=['Salle des concours de toupie des jardins suspendus', 'Salle des concours de toupie des jardins suspendus', 'occupants partagent jetons et herbier', 'salle_des_concours_de_toupie_des_jardins_suspendus', 'jetons', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:top:gardenlabel']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
