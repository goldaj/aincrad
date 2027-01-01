"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02996'
SCENE='E02996'
ROW={'origin': 'E02996', 'entrance_id': '102996', 'model': 'Cite2', 'sx': '1.305555577', 'sy': '1.006742835', 'sz': '1.016379297', 'shell_width': '21.724444807', 'shell_depth': '10.407724001', 'ground_storey_height': '4.058180368', 'upper_storey_height': '3.130970217', 'storeys': '2', 'door_width': '2.950555605', 'door_height': '2.760488854', 'door_local_x': '0.000000000', 'threshold_x': '2836.055770569', 'threshold_z': '1936.407240906', 'outward_x': '-0.627283669', 'outward_z': '-0.778790857'}
PROFILE=['Atelier des brosses à laine', 'Atelier des brosses à laine', 'occupants partagent formes et graphique', 'atelier_des_brosses_à_laine', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:comb:weavepanel']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
