"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04897'
SCENE='E04897'
ROW={'origin': 'E04897', 'entrance_id': '104897', 'model': 'Cite2', 'sx': '0.941111114', 'sy': '1.015095115', 'sz': '1.105172447', 'shell_width': '15.660088932', 'shell_depth': '11.316965854', 'ground_storey_height': '4.091848407', 'upper_storey_height': '3.156945807', 'storeys': '2', 'door_width': '2.126911117', 'door_height': '2.783390805', 'door_local_x': '0.000000000', 'threshold_x': '2175.553157043', 'threshold_z': '2295.734366455', 'outward_x': '0.597904985', 'outward_z': '-0.801566983'}
PROFILE=['Foyer des guides aux tables', 'Foyer des guides aux tables', 'occupants partagent carte et formes', 'foyer_des_guides_aux_tables', 'carte', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:routeboard:breadboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
