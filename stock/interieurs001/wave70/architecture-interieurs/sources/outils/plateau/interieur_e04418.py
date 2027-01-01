"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04418'
SCENE='E04418'
ROW={'origin': 'E04418', 'entrance_id': '104418', 'model': 'Cite8', 'sx': '1.296111133', 'sy': '1.063284755', 'sz': '1.252586161', 'shell_width': '21.567289248', 'shell_depth': '12.826482291', 'ground_storey_height': '4.071317326', 'upper_storey_height': '3.306815587', 'storeys': '2', 'door_width': '2.929211160', 'door_height': '2.915526798', 'door_local_x': '0.000000000', 'threshold_x': '1841.256757965', 'threshold_z': '2215.534393311', 'outward_x': '-0.315483420', 'outward_z': '-0.948931089'}
PROFILE=['Cabinet des outils de peignage du jardin', 'Cabinet des outils de peignage du jardin', 'occupants partagent herbier et formes', 'cabinet_des_outils_de_peignage_du_jardin', 'herbier', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:comb:rake']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
