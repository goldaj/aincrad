"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00474'
SCENE='E00474'
ROW={'origin': 'E00474', 'entrance_id': '100474', 'model': 'Cite5', 'sx': '0.993333354', 'sy': '1.054067016', 'sz': '1.197413802', 'shell_width': '16.529067014', 'shell_depth': '12.261517336', 'ground_storey_height': '3.939048437', 'upper_storey_height': '3.278148419', 'storeys': '3', 'door_width': '2.244933381', 'door_height': '2.890251757', 'door_local_x': '0.000000000', 'threshold_x': '2030.702864075', 'threshold_z': '1390.565561523', 'outward_x': '0.121176380', 'outward_z': '0.992630991'}
PROFILE=['Cabinet des flacons à recettes écrites', 'Cabinet des flacons à recettes écrites', 'occupants partagent lettres et formes', 'cabinet_des_flacons_à_recettes_écrites', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bottle:writingcase']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
