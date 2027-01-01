"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03292'
SCENE='E03292'
ROW={'origin': 'E03292', 'entrance_id': '103292', 'model': 'Cite7', 'sx': '1.222777731', 'sy': '1.060475469', 'sz': '0.887068949', 'shell_width': '20.347021436', 'shell_depth': '9.083586034', 'ground_storey_height': '3.808167408', 'upper_storey_height': '3.298078707', 'storeys': '3', 'door_width': '2.763477671', 'door_height': '2.907823735', 'door_local_x': '0.000000000', 'threshold_x': '1997.440819855', 'threshold_z': '2002.354007568', 'outward_x': '0.510993082', 'outward_z': '0.859584824'}
PROFILE=['Salle des dessins de pavés', 'Salle des dessins de pavés', 'occupants partagent graphique et carte', 'salle_des_dessins_de_pavés', 'graphique', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:slate:routeboard']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
