"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01662'
SCENE='E01662'
ROW={'origin': 'E01662', 'entrance_id': '101662', 'model': 'Cite2', 'sx': '1.268888889', 'sy': '1.015061736', 'sz': '1.130172374', 'shell_width': '21.114311109', 'shell_depth': '11.572965112', 'ground_storey_height': '4.091713858', 'upper_storey_height': '3.156841999', 'storeys': '2', 'door_width': '2.867688889', 'door_height': '2.783299280', 'door_local_x': '0.000000000', 'threshold_x': '4405.549032135', 'threshold_z': '1690.742102661', 'outward_x': '-0.349226315', 'outward_z': '0.937038410'}
PROFILE=['Foyer des assembleurs de cadres', 'Foyer des assembleurs de cadres', 'occupants partagent formes et graphique', 'foyer_des_assembleurs_de_cadres', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:moulding:comb']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
