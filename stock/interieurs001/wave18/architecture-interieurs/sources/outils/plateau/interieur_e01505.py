"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e01505'
SCENE='E01505'
ROW={'origin': 'E01505', 'entrance_id': '101505', 'model': 'Cite7', 'sx': '1.239999951', 'sy': '1.044706225', 'sz': '1.061206887', 'shell_width': '20.633599180', 'shell_depth': '10.866758528', 'ground_storey_height': '3.751540055', 'upper_storey_height': '3.249036361', 'storeys': '3', 'door_width': '2.802399889', 'door_height': '2.864584470', 'door_local_x': '0.000000000', 'threshold_x': '4328.147818909', 'threshold_z': '1649.013360901', 'outward_x': '0.336437926', 'outward_z': '-0.941705645'}
PROFILE=['Cercle des herbiers décoratifs', 'Cercle des herbiers décoratifs', 'habitants classent feuilles et plantes locales', 'herbiers_decoratifs', 'herbier', 'effets', 'volumes', '6a5546', 'ac9674', '6d795e', 'e5dcc9', '554437', 'shelf:herbbox:gardenlabel']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
