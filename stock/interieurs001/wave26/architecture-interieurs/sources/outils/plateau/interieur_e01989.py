"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01989'
SCENE='E01989'
ROW={'origin': 'E01989', 'entrance_id': '101989', 'model': 'Cite5', 'sx': '1.032777759', 'sy': '1.015748978', 'sz': '0.877586213', 'shell_width': '17.185421911', 'shell_depth': '8.986482819', 'ground_storey_height': '3.795853930', 'upper_storey_height': '3.158979321', 'storeys': '3', 'door_width': '2.334077735', 'door_height': '2.785183697', 'door_local_x': '0.000000000', 'threshold_x': '1491.089378357', 'threshold_z': '1756.860049438', 'outward_x': '-0.643322260', 'outward_z': '0.765595500'}
PROFILE=['Salle des études de graines et feuilles', 'Salle des études de graines et feuilles', 'occupants partagent herbier et formes', 'études_de_graines_et_feuilles', 'herbier', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:herbariumopen:seedbox']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
