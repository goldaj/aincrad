"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e04079'
SCENE='E04079'
ROW={'origin': 'E04079', 'entrance_id': '104079', 'model': 'Cite10', 'sx': '0.776666661', 'sy': '0.930457234', 'sz': '1.061206881', 'shell_width': '12.923733236', 'shell_depth': '10.866758461', 'ground_storey_height': '3.750673112', 'upper_storey_height': '2.893721999', 'storeys': '2', 'door_width': '1.755266653', 'door_height': '2.551313737', 'door_local_x': '0.000000000', 'threshold_x': '1372.749222107', 'threshold_z': '2168.756624451', 'outward_x': '-0.388480758', 'outward_z': '0.921456836'}
PROFILE=['Atelier des boîtes des apprentis', 'Atelier des boîtes des apprentis', 'menuisiers préparent boîtes de tri et cadres', 'boites_apprentis', 'boites', 'effets', 'formes', '574b41', '988776', '627e78', 'e5dcc9', '463b33', 'chestdesk:seedbox:moulding']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
