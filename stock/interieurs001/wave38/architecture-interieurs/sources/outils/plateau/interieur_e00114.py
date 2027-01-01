"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00114'
SCENE='E00114'
ROW={'origin': 'E00114', 'entrance_id': '100114', 'model': 'Cite5', 'sx': '1.103333326', 'sy': '1.056483507', 'sz': '0.826724133', 'shell_width': '18.359466549', 'shell_depth': '8.465655117', 'ground_storey_height': '3.948078866', 'upper_storey_height': '3.285663707', 'storeys': '3', 'door_width': '2.493533317', 'door_height': '2.896877777', 'door_local_x': '0.000000000', 'threshold_x': '2451.401391754', 'threshold_z': '1252.367070923', 'outward_x': '0.550772150', 'outward_z': '-0.834655641'}
PROFILE=['Atelier des gardiens de foyers', 'Atelier des gardiens de foyers', 'occupants partagent formes et lettres', 'atelier_des_gardiens_de_foyers', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:duster:candlestand']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
