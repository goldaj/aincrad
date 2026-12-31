"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0209'
SCENE='L0209'
ROW={'origin': 'L0209', 'entrance_id': '300209', 'model': 'Logette2', 'sx': '1.298996816', 'sy': '1.061599970', 'sz': '1.291664876', 'shell_width': '12.117042297', 'shell_depth': '8.142655377', 'ground_storey_height': '4.298418278', 'upper_storey_height': '3.514957500', 'storeys': '3', 'door_width': '2.397948122', 'door_height': '3.054223113', 'door_local_x': '3.906083425', 'threshold_x': '2192.415146205', 'threshold_z': '3840.021444873', 'outward_x': '-0.562805275', 'outward_z': '0.826589512'}
PROFILE=['Logette des petits outils textiles', 'Logette des petits outils textiles', 'artisan de matériel de broderie', 'fine_textile_tools', 'textile', 'effets', 'cordes', '735741', 'b18b5f', '6f728a', 'e5dcc9', '59422f', 'framed:comb:embroidery']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
