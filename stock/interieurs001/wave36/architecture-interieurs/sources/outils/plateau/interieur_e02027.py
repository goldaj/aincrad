"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02027'
SCENE='E02027'
ROW={'origin': 'E02027', 'entrance_id': '102027', 'model': 'Cite9', 'sx': '0.972777800', 'sy': '1.065102935', 'sz': '0.951724157', 'shell_width': '16.187022594', 'shell_depth': '9.745655363', 'ground_storey_height': '3.980289667', 'upper_storey_height': '3.312470127', 'storeys': '3', 'door_width': '2.198477828', 'door_height': '2.920512247', 'door_local_x': '0.000000000', 'threshold_x': '4161.297394867', 'threshold_z': '1765.545163574', 'outward_x': '-0.376062545', 'outward_z': '0.926594281'}
PROFILE=['Salle des notes des gardiens', 'Salle des notes des gardiens', 'occupants partagent volumes et formes', 'salle_des_notes_des_gardiens', 'volumes', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:bell:ledgeropen']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
