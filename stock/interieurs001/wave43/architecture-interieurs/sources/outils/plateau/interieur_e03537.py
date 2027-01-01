"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03537'
SCENE='E03537'
ROW={'origin': 'E03537', 'entrance_id': '103537', 'model': 'Cite9', 'sx': '1.195555516', 'sy': '0.982176900', 'sz': '0.889655165', 'shell_width': '19.894043793', 'shell_depth': '9.110068894', 'ground_storey_height': '3.670395075', 'upper_storey_height': '3.054570159', 'storeys': '3', 'door_width': '2.701955467', 'door_height': '2.693129060', 'door_local_x': '0.000000000', 'threshold_x': '792.023182526', 'threshold_z': '2047.574226685', 'outward_x': '-0.539358798', 'outward_z': '-0.842076058'}
PROFILE=['Maison des scribes du relais', 'Maison des scribes du relais', 'occupants partagent lettres et carte', 'maison_des_scribes_du_relais', 'lettres', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:quillstand:ledgeropen']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
