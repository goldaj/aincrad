"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e01796'
SCENE='E01796'
ROW={'origin': 'E01796', 'entrance_id': '101796', 'model': 'Cite5', 'sx': '0.876111082', 'sy': '1.115530252', 'sz': '1.067241377', 'shell_width': '14.578488401', 'shell_depth': '10.928551697', 'ground_storey_height': '4.168736553', 'upper_storey_height': '3.469299085', 'storeys': '3', 'door_width': '1.980011045', 'door_height': '3.058783952', 'door_local_x': '0.000000000', 'threshold_x': '1447.659588013', 'threshold_z': '1705.977164001', 'outward_x': '0.680720859', 'outward_z': '-0.732542908'}
PROFILE=['Foyer des correspondants de voyage', 'Correspondants de voyage', 'messagers bénévoles et familles', 'lettres_pochettes', 'lettres', 'bancs', 'courrier', '6b5043', 'bca07c', '65708b', 'e7d9c0', '8f6653', 'axes']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
