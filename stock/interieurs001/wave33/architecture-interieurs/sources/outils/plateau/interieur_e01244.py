"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01244'
SCENE='E01244'
ROW={'origin': 'E01244', 'entrance_id': '101244', 'model': 'Cite5', 'sx': '0.870555543', 'sy': '1.051804543', 'sz': '0.855172440', 'shell_width': '14.486044228', 'shell_depth': '8.756965782', 'ground_storey_height': '3.930593575', 'upper_storey_height': '3.271112127', 'storeys': '3', 'door_width': '1.967455526', 'door_height': '2.884048056', 'door_local_x': '0.000000000', 'threshold_x': '3367.772087708', 'threshold_z': '1591.919129639', 'outward_x': '0.548585115', 'outward_z': '-0.836094715'}
PROFILE=['Cercle des herbiers de cour', 'Cercle des herbiers de cour', 'occupants partagent herbier et volumes', 'cercle_des_herbiers_de_cour', 'herbier', 'effets', 'volumes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:herbariumopen:seedbox']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
