"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00952'
SCENE='E00952'
ROW={'origin': 'E00952', 'entrance_id': '100952', 'model': 'Cite1', 'sx': '0.782777777', 'sy': '1.102172732', 'sz': '1.044827567', 'shell_width': '13.025422217', 'shell_depth': '10.699034288', 'ground_storey_height': '4.118819501', 'upper_storey_height': '3.427757198', 'storeys': '3', 'door_width': '1.769077777', 'door_height': '3.022157632', 'door_local_x': '0.000000000', 'threshold_x': '4037.671924286', 'threshold_z': '1517.527650146', 'outward_x': '0.473319659', 'outward_z': '-0.880890742'}
PROFILE=['Maison des notes d entretien', 'Maison des notes d entretien', 'occupants partagent volumes et formes', 'maison_des_notes_d_entretien', 'volumes', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:duster:bookrest']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
