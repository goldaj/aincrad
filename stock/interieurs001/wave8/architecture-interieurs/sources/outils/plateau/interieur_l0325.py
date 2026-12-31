"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0325'
SCENE='L0325'
ROW={'origin': 'L0325', 'entrance_id': '300325', 'model': 'Logette1', 'sx': '1.234384394', 'sy': '1.106299996', 'sz': '1.301298736', 'shell_width': '11.514337625', 'shell_depth': '8.203387233', 'ground_storey_height': '4.479408685', 'upper_storey_height': '3.662959288', 'storeys': '2', 'door_width': '2.278673591', 'door_height': '3.182825090', 'door_local_x': '-3.711793872', 'threshold_x': '3372.211802561', 'threshold_z': '4448.832053136', 'outward_x': '0.165908299', 'outward_z': '0.986141185'}
PROFILE=['Logette des carafes de poche', 'Carafes de poche', 'potier de petits contenants d’ornement', 'carafes_poche', 'pots', 'étagères', 'tasses', '42546a', '6c87b8', '906273', 'b6c0e3', '5f7557', 'atelier']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
