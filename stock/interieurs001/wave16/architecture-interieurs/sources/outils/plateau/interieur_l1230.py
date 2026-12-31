"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l1230'
SCENE='L1230'
ROW={'origin': 'L1230', 'entrance_id': '301230', 'model': 'Logette1', 'sx': '1.551152587', 'sy': '1.043499947', 'sz': '1.533481717', 'shell_width': '14.469151331', 'shell_depth': '9.667068745', 'ground_storey_height': '4.225131284', 'upper_storey_height': '3.455028323', 'storeys': '2', 'door_width': '2.863427675', 'door_height': '3.002149346', 'door_local_x': '-4.664315829', 'threshold_x': '2724.380087150', 'threshold_z': '3677.435783407', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette de la couture du soir', 'Logette de la couture du soir', 'famille répare objets textiles', 'evening_repair', 'textile', 'effets', 'cordes', '574b41', '988776', '627e78', 'e3dac6', '463b33', 'chestdesk:embroidery:sewingbox']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
