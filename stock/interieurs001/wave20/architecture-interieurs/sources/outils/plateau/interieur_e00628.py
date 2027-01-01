"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e00628'
SCENE='E00628'
ROW={'origin': 'E00628', 'entrance_id': '100628', 'model': 'Cite9', 'sx': '1.097222205', 'sy': '1.047747970', 'sz': '1.047413814', 'shell_width': '18.257777487', 'shell_depth': '10.725517451', 'ground_storey_height': '3.915434162', 'upper_storey_height': '3.258496186', 'storeys': '3', 'door_width': '2.479722183', 'door_height': '2.872924933', 'door_local_x': '0.000000000', 'threshold_x': '3959.519483490', 'threshold_z': '1436.635260315', 'outward_x': '-0.455078745', 'outward_z': '0.890451198'}
PROFILE=['Maison des hôtes de passage', 'Maison des hôtes de passage', 'habitants préparent repas et lettres aux visiteurs', 'hotes_passage', 'pain', 'effets', 'tasses', '574b41', '988776', '627e78', 'e5dcc9', '463b33', 'chestdesk:breadboard:bottle']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
