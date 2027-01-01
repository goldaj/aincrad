"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01475'
SCENE='E01475'
ROW={'origin': 'E01475', 'entrance_id': '101475', 'model': 'Cite6', 'sx': '0.971666680', 'sy': '1.033807516', 'sz': '1.191379299', 'shell_width': '16.168533563', 'shell_depth': '12.199724023', 'ground_storey_height': '4.167278097', 'upper_storey_height': '3.215141375', 'storeys': '2', 'door_width': '2.195966698', 'door_height': '2.834700209', 'door_local_x': '0.000000000', 'threshold_x': '3896.619418030', 'threshold_z': '1643.089863892', 'outward_x': '0.570426871', 'outward_z': '-0.821348395'}
PROFILE=["Maison des sonneurs de réunions d'artisans", "Maison des sonneurs de réunions d'artisans", 'occupants partagent formes et lettres', "maison_des_sonneurs_de_réunions_d'artisans", 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:bell:ledgeropen']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
