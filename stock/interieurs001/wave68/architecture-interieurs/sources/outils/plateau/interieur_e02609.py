"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02609'
SCENE='E02609'
ROW={'origin': 'E02609', 'entrance_id': '102609', 'model': 'Cite7', 'sx': '1.321666691', 'sy': '1.078817248', 'sz': '0.972413807', 'shell_width': '21.992533735', 'shell_depth': '9.957517382', 'ground_storey_height': '3.874032739', 'upper_storey_height': '3.355121642', 'storeys': '3', 'door_width': '2.986966721', 'door_height': '2.958116895', 'door_local_x': '0.000000000', 'threshold_x': '3145.825979614', 'threshold_z': '1863.801223450', 'outward_x': '0.631894023', 'outward_z': '-0.775054801'}
PROFILE=['Atelier des pesons de navettes', 'Atelier des pesons de navettes', 'occupants partagent formes et graphique', 'atelier_des_pesons_de_navettes', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:shuttle:scale']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
