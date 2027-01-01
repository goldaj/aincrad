"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02261'
SCENE='E02261'
ROW={'origin': 'E02261', 'entrance_id': '102261', 'model': 'Cite2', 'sx': '1.183888878', 'sy': '0.988347888', 'sz': '1.118103477', 'shell_width': '19.699910926', 'shell_depth': '11.449379602', 'ground_storey_height': '3.984030336', 'upper_storey_height': '3.073761932', 'storeys': '2', 'door_width': '2.675588864', 'door_height': '2.710049909', 'door_local_x': '0.000000000', 'threshold_x': '4073.462333832', 'threshold_z': '1808.673329468', 'outward_x': '-0.293039255', 'outward_z': '0.956100411'}
PROFILE=['Atelier des lettres en relief', 'Atelier des lettres en relief', 'artistes dessinent motifs de carnets', 'lettres_relief', 'graphique', 'effets', 'lettres', '574b41', '988776', '927b64', 'e8e0d2', '463b33', 'lowcase:writingcase:tilemodel']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
