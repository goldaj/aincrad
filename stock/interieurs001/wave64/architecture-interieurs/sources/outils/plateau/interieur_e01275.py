"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01275'
SCENE='E01275'
ROW={'origin': 'E01275', 'entrance_id': '101275', 'model': 'Cite0', 'sx': '1.281666669', 'sy': '1.021155119', 'sz': '0.889655197', 'shell_width': '21.326933380', 'shell_depth': '9.110069214', 'ground_storey_height': '3.910002950', 'upper_storey_height': '3.175792420', 'storeys': '2', 'door_width': '2.896566673', 'door_height': '2.800007336', 'door_local_x': '0.000000000', 'threshold_x': '1584.324006195', 'threshold_z': '1607.561364746', 'outward_x': '0.523391175', 'outward_z': '0.852092529'}
PROFILE=['Maison des sonneurs des heures de halte de jardin', 'Maison des sonneurs des heures de halte de jardin', 'occupants partagent formes et herbier', 'maison_des_sonneurs_des_heures_de_halte_de_jardin', 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:bell:planter']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
