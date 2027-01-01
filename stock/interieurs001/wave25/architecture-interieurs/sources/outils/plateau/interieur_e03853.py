"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03853'
SCENE='E03853'
ROW={'origin': 'E03853', 'entrance_id': '103853', 'model': 'Cite8', 'sx': '0.795555567', 'sy': '1.061257839', 'sz': '0.856896541', 'shell_width': '13.238044635', 'shell_depth': '8.774620579', 'ground_storey_height': '4.063556266', 'upper_storey_height': '3.300511880', 'storeys': '2', 'door_width': '1.797955581', 'door_height': '2.909968995', 'door_local_x': '0.000000000', 'threshold_x': '3237.673751678', 'threshold_z': '2118.063839722', 'outward_x': '0.251562638', 'outward_z': '-0.967841020'}
PROFILE=['Maison des jardiniers de fenêtres', 'Maison des jardiniers de fenêtres', 'occupants partagent herbier et formes', 'jardiniers_de_fenêtres', 'herbier', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:planter:seedbox']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
