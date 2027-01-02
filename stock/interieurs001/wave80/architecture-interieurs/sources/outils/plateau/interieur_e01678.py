"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01678'
SCENE='E01678'
ROW={'origin': 'E01678', 'entrance_id': '101678', 'model': 'Cite5', 'sx': '0.903333329', 'sy': '1.080707192', 'sz': '1.216379345', 'shell_width': '15.031466602', 'shell_depth': '12.455724496', 'ground_storey_height': '4.038602778', 'upper_storey_height': '3.360999368', 'storeys': '3', 'door_width': '2.041533325', 'door_height': '2.963299122', 'door_local_x': '0.000000000', 'threshold_x': '2977.986984558', 'threshold_z': '1682.686852417', 'outward_x': '0.465151065', 'outward_z': '-0.885231318'}
PROFILE=['Cabinet des lettres pour jeux de stratégie', 'Cabinet des lettres pour jeux de stratégie', 'occupants partagent lettres et jetons', 'cabinet_des_lettres_pour_jeux_de_stratégie', 'lettres', 'effets', 'jetons', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:writingcase:gameboard']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
