"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03253'
SCENE='E03253'
ROW={'origin': 'E03253', 'entrance_id': '103253', 'model': 'Cite3', 'sx': '1.376111072', 'sy': '0.940658987', 'sz': '1.017241431', 'shell_width': '22.898488242', 'shell_depth': '10.416552252', 'ground_storey_height': '3.377906421', 'upper_storey_height': '2.925449448', 'storeys': '3', 'door_width': '3.110011023', 'door_height': '2.579286941', 'door_local_x': '0.000000000', 'threshold_x': '1029.847748413', 'threshold_z': '1996.321939087', 'outward_x': '-0.079155060', 'outward_z': '0.996862316'}
PROFILE=['Salle des repas des fabricants de coffrets', 'Salle des repas des fabricants de coffrets', 'occupants partagent effets et formes', 'salle_des_repas_des_fabricants_de_coffrets', 'effets', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:breadboard:sewingbox']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
