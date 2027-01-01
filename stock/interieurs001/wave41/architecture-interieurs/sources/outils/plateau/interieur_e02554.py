"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02554'
SCENE='E02554'
ROW={'origin': 'E02554', 'entrance_id': '102554', 'model': 'Cite5', 'sx': '1.096111080', 'sy': '0.943752348', 'sz': '1.113793101', 'shell_width': '18.239288373', 'shell_depth': '11.405241357', 'ground_storey_height': '3.526802526', 'upper_storey_height': '2.935069804', 'storeys': '3', 'door_width': '2.477211041', 'door_height': '2.587768939', 'door_local_x': '0.000000000', 'threshold_x': '3096.751544495', 'threshold_z': '1861.689173889', 'outward_x': '-0.646789776', 'outward_z': '0.762668332'}
PROFILE=['Salle des essais de lampes', 'Salle des essais de lampes', 'occupants partagent formes et graphique', 'salle_des_essais_de_lampes', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:candlestand:scale']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
