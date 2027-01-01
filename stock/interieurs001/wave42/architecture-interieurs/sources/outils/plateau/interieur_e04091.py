"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04091'
SCENE='E04091'
ROW={'origin': 'E04091', 'entrance_id': '104091', 'model': 'Cite6', 'sx': '1.148333305', 'sy': '1.003096581', 'sz': '0.913793112', 'shell_width': '19.108266196', 'shell_depth': '9.357241466', 'ground_storey_height': '4.043482316', 'upper_storey_height': '3.119630365', 'storeys': '2', 'door_width': '2.595233269', 'door_height': '2.750490824', 'door_local_x': '0.000000000', 'threshold_x': '1116.552259607', 'threshold_z': '2170.478377686', 'outward_x': '0.011169875', 'outward_z': '0.999937615'}
PROFILE=['Salle des modèles de cheminées', 'Salle des modèles de cheminées', 'occupants partagent formes et carte', 'salle_des_modèles_de_cheminées', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:modelarch:bridge']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
