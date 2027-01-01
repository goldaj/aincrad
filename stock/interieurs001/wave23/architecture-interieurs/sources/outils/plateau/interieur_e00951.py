"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00951'
SCENE='E00951'
ROW={'origin': 'E00951', 'entrance_id': '100951', 'model': 'Cite10', 'sx': '1.084444435', 'sy': '0.963676631', 'sz': '0.836206885', 'shell_width': '18.045155396', 'shell_depth': '8.562758498', 'ground_storey_height': '3.884580501', 'upper_storey_height': '2.997034324', 'storeys': '2', 'door_width': '2.450844423', 'door_height': '2.642401323', 'door_local_x': '0.000000000', 'threshold_x': '2428.603445435', 'threshold_z': '1518.503286133', 'outward_x': '0.512342654', 'outward_z': '-0.858781116'}
PROFILE=['Salle des échantillons de toile', 'Salle des échantillons de toile', 'apprentis préparent tissus et carnets de motifs', 'echantillons_toile', 'textile', 'effets', 'volumes', '735741', 'b18b5f', '627e78', 'e9dfcf', '59422f', 'pairedplinth:weavepanel:ledgeropen']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
