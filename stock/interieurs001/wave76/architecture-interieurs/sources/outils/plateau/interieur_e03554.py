"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03554'
SCENE='E03554'
ROW={'origin': 'E03554', 'entrance_id': '103554', 'model': 'Cite7', 'sx': '1.431111130', 'sy': '1.069089413', 'sz': '1.107758586', 'shell_width': '23.813689201', 'shell_depth': '11.343447916', 'ground_storey_height': '3.839100081', 'upper_storey_height': '3.324868073', 'storeys': '3', 'door_width': '3.234311154', 'door_height': '2.931443170', 'door_local_x': '0.000000000', 'threshold_x': '1539.068341522', 'threshold_z': '2060.975663452', 'outward_x': '-0.396987712', 'outward_z': '0.917823925'}
PROFILE=['Salle des repas des fabricants de coffrets de fil', 'Salle des repas des fabricants de coffrets de fil', 'occupants partagent effets et formes', 'salle_des_repas_des_fabricants_de_coffrets_de_fil', 'effets', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:breadboard:sewingbox']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
