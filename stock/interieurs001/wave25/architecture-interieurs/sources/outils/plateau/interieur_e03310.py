"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03310'
SCENE='E03310'
ROW={'origin': 'E03310', 'entrance_id': '103310', 'model': 'Cite9', 'sx': '0.817777764', 'sy': '0.976067424', 'sz': '1.153448280', 'shell_width': '13.607821986', 'shell_depth': '11.811310386', 'ground_storey_height': '3.647563963', 'upper_storey_height': '3.035569688', 'storeys': '3', 'door_width': '1.848177746', 'door_height': '2.676376876', 'door_local_x': '0.000000000', 'threshold_x': '4488.004356537', 'threshold_z': '2006.615447388', 'outward_x': '-0.387032855', 'outward_z': '0.922065924'}
PROFILE=['Cercle des petits plats et recettes', 'Cercle des petits plats et recettes', 'occupants partagent tasses et volumes', 'petits_plats_et_recettes', 'tasses', 'effets', 'volumes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:breadboard:ledgeropen']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
