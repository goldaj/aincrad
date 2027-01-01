"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00218'
SCENE='E00218'
ROW={'origin': 'E00218', 'entrance_id': '100218', 'model': 'Cite6', 'sx': '1.279999981', 'sy': '0.982037246', 'sz': '0.864655182', 'shell_width': '21.299199677', 'shell_depth': '8.854069062', 'ground_storey_height': '3.958592140', 'upper_storey_height': '3.054135836', 'storeys': '2', 'door_width': '2.892799956', 'door_height': '2.692746129', 'door_local_x': '0.000000000', 'threshold_x': '2510.140915375', 'threshold_z': '1302.610995178', 'outward_x': '-0.523837245', 'outward_z': '0.851818373'}
PROFILE=['Salle des chroniqueurs du quartier', 'Salle des chroniqueurs du quartier', 'habitants rédigent des registres non canoniques', 'chroniqueurs_quartier', 'volumes', 'effets', 'lettres', '735741', 'b18b5f', '6d795e', 'e9dfcf', '59422f', 'chestdesk:ledgeropen:writingcase']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
