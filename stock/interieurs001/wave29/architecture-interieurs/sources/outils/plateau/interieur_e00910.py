"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00910'
SCENE='E00910'
ROW={'origin': 'E00910', 'entrance_id': '100910', 'model': 'Cite8', 'sx': '0.985555578', 'sy': '1.012191772', 'sz': '1.181896518', 'shell_width': '16.399644811', 'shell_depth': '12.102620342', 'ground_storey_height': '3.875682297', 'upper_storey_height': '3.147916412', 'storeys': '2', 'door_width': '2.227355605', 'door_height': '2.775429840', 'door_local_x': '0.000000000', 'threshold_x': '2588.999081116', 'threshold_z': '1505.510144043', 'outward_x': '-0.438057369', 'outward_z': '-0.898947018'}
PROFILE=['Maison des jeux aux toupies de bois', 'Maison des jeux aux toupies de bois', 'occupants partagent jetons et pions', 'maison_des_jeux_aux_toupies_de_bois', 'jetons', 'effets', 'pions', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:top:gameboard']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
