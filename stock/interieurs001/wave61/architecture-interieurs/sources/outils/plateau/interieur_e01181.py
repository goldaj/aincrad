"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01181'
SCENE='E01181'
ROW={'origin': 'E01181', 'entrance_id': '101181', 'model': 'Cite0', 'sx': '0.754444451', 'sy': '0.965247691', 'sz': '1.165517257', 'shell_width': '12.553955669', 'shell_depth': '11.934896716', 'ground_storey_height': '3.695933408', 'upper_storey_height': '3.001920318', 'storeys': '2', 'door_width': '1.705044460', 'door_height': '2.646709168', 'door_local_x': '0.000000000', 'threshold_x': '2997.632506409', 'threshold_z': '1575.212061462', 'outward_x': '0.533319257', 'outward_z': '-0.845914044'}
PROFILE=['Bureau des parcours des cours de repas', 'Bureau des parcours des cours de repas', 'occupants partagent carte et lettres', 'bureau_des_parcours_des_cours_de_repas', 'carte', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:routeboard:breadboard']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
