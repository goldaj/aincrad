"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e02179'
SCENE='E02179'
ROW={'origin': 'E02179', 'entrance_id': '102179', 'model': 'Cite3', 'sx': '0.703333326', 'sy': '1.128108144', 'sz': '1.160344862', 'shell_width': '11.703466548', 'shell_depth': '11.881931384', 'ground_storey_height': '4.051036344', 'upper_storey_height': '3.508416327', 'storeys': '3', 'door_width': '1.589533317', 'door_height': '3.093272530', 'door_local_x': '0.000000000', 'threshold_x': '3009.944624863', 'threshold_z': '1793.669226074', 'outward_x': '0.143838068', 'outward_z': '0.989601238'}
PROFILE=['Salle des trames de lin', 'Salle des trames de lin', 'apprentis étudient tissage et petits cadres', 'trames_lin', 'textile', 'effets', 'cordes', '574b41', '988776', '8a815f', 'e5dcc9', '463b33', 'steppedbench:weavepanel:shuttle']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
