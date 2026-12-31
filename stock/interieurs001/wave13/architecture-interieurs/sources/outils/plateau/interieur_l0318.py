"""Original non-canonical reserved interior wave13; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v7 import construire as build,lancer
CLE='l0318'
SCENE='L0318'
ROW={'origin': 'L0318', 'entrance_id': '300318', 'model': 'Logette0', 'sx': '1.272061933', 'sy': '1.091099977', 'sz': '1.265880273', 'shell_width': '11.865793711', 'shell_depth': '7.980109239', 'ground_storey_height': '4.417863809', 'upper_storey_height': '3.612632025', 'storeys': '3', 'door_width': '2.348226328', 'door_height': '3.139094635', 'door_local_x': '0.000000000', 'threshold_x': '2422.063223848', 'threshold_z': '3021.538190512', 'outward_x': '0.364551717', 'outward_z': '-0.931183143'}
PROFILE=['Logette des visiteurs de passage', 'Logette des visiteurs de passage', 'coin de prêt de petits objets du foyer', 'borrowed_items', 'boites', 'effets', 'formes', '4f4232', 'ab9863', '4f6079', 'e8e3bc', '6d5675', 'vie']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
