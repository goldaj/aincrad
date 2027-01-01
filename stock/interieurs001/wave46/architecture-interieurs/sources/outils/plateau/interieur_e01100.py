"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01100'
SCENE='E01100'
ROW={'origin': 'E01100', 'entrance_id': '101100', 'model': 'Cite5', 'sx': '0.867222229', 'sy': '0.955028474', 'sz': '1.051724145', 'shell_width': '14.430577896', 'shell_depth': '10.769655241', 'ground_storey_height': '3.568941409', 'upper_storey_height': '2.970138555', 'storeys': '3', 'door_width': '1.959922238', 'door_height': '2.618688077', 'door_local_x': '0.000000000', 'threshold_x': '2657.905259705', 'threshold_z': '1562.165913391', 'outward_x': '0.489382450', 'outward_z': '0.872069273'}
PROFILE=['Atelier des ornements de fioles', 'Atelier des ornements de fioles', 'occupants partagent formes et graphique', 'atelier_des_ornements_de_fioles', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:bottle:pigmenttray']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
