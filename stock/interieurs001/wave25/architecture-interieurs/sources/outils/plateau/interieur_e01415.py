"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01415'
SCENE='E01415'
ROW={'origin': 'E01415', 'entrance_id': '101415', 'model': 'Cite6', 'sx': '0.917222220', 'sy': '1.017362475', 'sz': '1.168103453', 'shell_width': '15.262577749', 'shell_depth': '11.961379355', 'ground_storey_height': '4.100988138', 'upper_storey_height': '3.163997298', 'storeys': '2', 'door_width': '2.072922218', 'door_height': '2.789607908', 'door_local_x': '0.000000000', 'threshold_x': '3640.249653168', 'threshold_z': '1630.136668091', 'outward_x': '0.362763360', 'outward_z': '-0.931881293'}
PROFILE=['Cercle des herbiers illustrés', 'Cercle des herbiers illustrés', 'occupants partagent herbier et graphique', 'herbiers_illustrés', 'herbier', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:herbariumopen:pigmenttray']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
