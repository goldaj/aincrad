"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l1252'
SCENE='L1252'
ROW={'origin': 'L1252', 'entrance_id': '301252', 'model': 'Logette0', 'sx': '1.570508957', 'sy': '0.995999992', 'sz': '1.500576377', 'shell_width': '14.649707550', 'shell_depth': '9.459633480', 'ground_storey_height': '4.032803967', 'upper_storey_height': '3.297755973', 'storeys': '3', 'door_width': '2.899159534', 'door_height': '2.865491977', 'door_local_x': '0.000000000', 'threshold_x': '2548.727294922', 'threshold_z': '3740.099933928', 'outward_x': '-0.000000000', 'outward_z': '1.000000000'}
PROFILE=['Logette des galets en étui', 'Galets en étui', 'artisan de coffrets et petits galets décorés', 'galets_etui', 'pierres', 'boites', 'etuis', '6c5d42', 'b8ad6c', '4c6e64', 'e3dbb6', '6e5675', 'atelier']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
