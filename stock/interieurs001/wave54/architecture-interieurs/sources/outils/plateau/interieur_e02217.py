"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02217'
SCENE='E02217'
ROW={'origin': 'E02217', 'entrance_id': '102217', 'model': 'Cite0', 'sx': '0.820555551', 'sy': '1.057587504', 'sz': '1.176724130', 'shell_width': '13.654044372', 'shell_depth': '12.049655092', 'ground_storey_height': '4.049502554', 'upper_storey_height': '3.289097139', 'storeys': '2', 'door_width': '1.854455546', 'door_height': '2.899904937', 'door_local_x': '0.000000000', 'threshold_x': '2305.569318542', 'threshold_z': '1789.492354126', 'outward_x': '0.545955748', 'outward_z': '-0.837814013'}
PROFILE=['Maison des collecteurs de feuilles médicinales', 'Maison des collecteurs de feuilles médicinales', 'occupants partagent herbier et graphique', 'maison_des_collecteurs_de_feuilles_médicinales', 'herbier', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:herbariumopen:slate']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
