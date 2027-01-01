"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00287'
SCENE='E00287'
ROW={'origin': 'E00287', 'entrance_id': '100287', 'model': 'Cite0', 'sx': '0.893333358', 'sy': '1.083410501', 'sz': '1.057758671', 'shell_width': '14.865067083', 'shell_depth': '10.831448792', 'ground_storey_height': '4.148378810', 'upper_storey_height': '3.369406660', 'storeys': '2', 'door_width': '2.018933390', 'door_height': '2.970711595', 'door_local_x': '0.000000000', 'threshold_x': '2656.594464569', 'threshold_z': '1328.913484497', 'outward_x': '-0.318628441', 'outward_z': '0.947879695'}
PROFILE=['Maison des lecteurs de récits comiques', 'Maison des lecteurs de récits comiques', 'occupants partagent volumes et jetons', 'lecteurs_de_récits_comiques', 'volumes', 'effets', 'jetons', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:bookrest:gameboard']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
