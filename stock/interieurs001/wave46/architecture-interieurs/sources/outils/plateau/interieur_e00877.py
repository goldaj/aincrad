"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00877'
SCENE='E00877'
ROW={'origin': 'E00877', 'entrance_id': '100877', 'model': 'Cite1', 'sx': '0.703888890', 'sy': '1.016106248', 'sz': '0.841379318', 'shell_width': '11.712711136', 'shell_depth': '8.615724216', 'ground_storey_height': '3.797189048', 'upper_storey_height': '3.160090431', 'storeys': '3', 'door_width': '1.590788892', 'door_height': '2.786163332', 'door_local_x': '0.000000000', 'threshold_x': '2605.448645477', 'threshold_z': '1498.192791138', 'outward_x': '-0.480835735', 'outward_z': '-0.876810696'}
PROFILE=['Maison des copistes de recettes florales', 'Maison des copistes de recettes florales', 'occupants partagent lettres et herbier', 'maison_des_copistes_de_recettes_florales', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:writingcase:seedbox']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
