"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00396'
SCENE='E00396'
ROW={'origin': 'E00396', 'entrance_id': '100396', 'model': 'Cite4', 'sx': '0.858333318', 'sy': '1.007745624', 'sz': '1.245689620', 'shell_width': '14.282666409', 'shell_depth': '12.755861706', 'ground_storey_height': '3.858657993', 'upper_storey_height': '3.134088889', 'storeys': '2', 'door_width': '1.939833298', 'door_height': '2.763238500', 'door_local_x': '0.000000000', 'threshold_x': '1885.269062500', 'threshold_z': '1366.147902222', 'outward_x': '0.570570241', 'outward_z': '0.821248805'}
PROFILE=['Atelier des gardiens de fanaux', 'Atelier des gardiens de fanaux', 'occupants partagent formes et carte', 'atelier_des_gardiens_de_fanaux', 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:candlestand:bridge']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
