"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04825'
SCENE='E04825'
ROW={'origin': 'E04825', 'entrance_id': '104825', 'model': 'Cite3', 'sx': '1.112777781', 'sy': '1.104396462', 'sz': '0.862931031', 'shell_width': '18.516622273', 'shell_depth': '8.836413756', 'ground_storey_height': '3.965887697', 'upper_storey_height': '3.434672998', 'storeys': '3', 'door_width': '2.514877785', 'door_height': '3.028255100', 'door_local_x': '0.000000000', 'threshold_x': '703.702189026', 'threshold_z': '2290.279581909', 'outward_x': '-0.633245791', 'outward_z': '0.773950753'}
PROFILE=['Cercle des dessins de textiles', 'Cercle des dessins de textiles', 'occupants partagent textile et graphique', 'dessins_de_textiles', 'textile', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:weavepanel:slate']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
