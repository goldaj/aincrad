"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03304'
SCENE='E03304'
ROW={'origin': 'E03304', 'entrance_id': '103304', 'model': 'Cite9', 'sx': '1.346111143', 'sy': '1.071997166', 'sz': '1.045689640', 'shell_width': '22.399289418', 'shell_depth': '10.707861909', 'ground_storey_height': '4.006053408', 'upper_storey_height': '3.333911185', 'storeys': '3', 'door_width': '3.042211183', 'door_height': '2.939416228', 'door_local_x': '0.000000000', 'threshold_x': '3178.258673401', 'threshold_z': '1995.955483704', 'outward_x': '0.584391273', 'outward_z': '-0.811472020'}
PROFILE=['Maison des rubans et galons domestiques', 'Maison des rubans et galons domestiques', 'occupants partagent textile et cordes', 'rubans_et_galons_domestiques', 'textile', 'effets', 'cordes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:shuttle:weavepanel']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
