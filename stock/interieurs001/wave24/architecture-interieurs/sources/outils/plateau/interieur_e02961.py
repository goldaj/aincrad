"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02961'
SCENE='E02961'
ROW={'origin': 'E02961', 'entrance_id': '102961', 'model': 'Cite4', 'sx': '0.868333339', 'sy': '1.048692584', 'sz': '1.025862072', 'shell_width': '14.449066753', 'shell_depth': '10.504827621', 'ground_storey_height': '4.015443904', 'upper_storey_height': '3.261433936', 'storeys': '2', 'door_width': '1.962433345', 'door_height': '2.875515065', 'door_local_x': '0.000000000', 'threshold_x': '2284.614215088', 'threshold_z': '1937.112875671', 'outward_x': '-0.530363224', 'outward_z': '0.847770517'}
PROFILE=['Salle des tissus et carnets personnels', 'Salle des tissus et carnets personnels', 'couple classe trames et notes familiales', 'tissus_carnets', 'textile', 'effets', 'lettres', '574b41', '988776', '9a7567', 'e3dac6', '463b33', 'framed:weavepanel:ledgeropen']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
