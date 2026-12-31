"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0182'
SCENE='L0182'
ROW={'origin': 'L0182', 'entrance_id': '300182', 'model': 'Logette1', 'sx': '1.298360319', 'sy': '1.023699999', 'sz': '1.302335150', 'shell_width': '12.111105054', 'shell_depth': '8.209920784', 'ground_storey_height': '4.144961295', 'upper_storey_height': '3.389470696', 'storeys': '2', 'door_width': '2.396773149', 'door_height': '2.945184897', 'door_local_x': '-3.904169479', 'threshold_x': '3245.531635208', 'threshold_z': '2494.595209831', 'outward_x': '-0.596084772', 'outward_z': '0.802921506'}
PROFILE=['Cabinet des lectures illustrées', 'Cabinet des lectures illustrées', 'lecteur de récits illustrés', 'picture_reading', 'volumes', 'réserve', 'graphique', '415c66', '6486b2', '77504f', 'acc7e3', '6c7554', 'vie']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
