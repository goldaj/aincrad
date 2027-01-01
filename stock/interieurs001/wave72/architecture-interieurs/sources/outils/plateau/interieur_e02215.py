"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02215'
SCENE='E02215'
ROW={'origin': 'E02215', 'entrance_id': '102215', 'model': 'Cite0', 'sx': '0.795555577', 'sy': '1.049209952', 'sz': '1.000000019', 'shell_width': '13.238044794', 'shell_depth': '10.240000193', 'ground_storey_height': '4.017424908', 'upper_storey_height': '3.263042952', 'storeys': '2', 'door_width': '1.797955603', 'door_height': '2.876933689', 'door_local_x': '0.000000000', 'threshold_x': '3837.733477631', 'threshold_z': '1798.516098022', 'outward_x': '-0.444635171', 'outward_z': '0.895711764'}
PROFILE=['Salle des repas des reliefs de pierre', 'Salle des repas des reliefs de pierre', 'occupants partagent effets et formes', 'salle_des_repas_des_reliefs_de_pierre', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:breadboard:tilemodel']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
