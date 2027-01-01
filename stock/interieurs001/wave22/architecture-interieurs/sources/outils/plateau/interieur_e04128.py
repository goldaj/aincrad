"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e04128'
SCENE='E04128'
ROW={'origin': 'E04128', 'entrance_id': '104128', 'model': 'Cite4', 'sx': '0.803333351', 'sy': '1.009773493', 'sz': '1.086206897', 'shell_width': '13.367466965', 'shell_depth': '11.122758628', 'ground_storey_height': '3.866422704', 'upper_storey_height': '3.140395563', 'storeys': '2', 'door_width': '1.815533374', 'door_height': '2.768798917', 'door_local_x': '0.000000000', 'threshold_x': '776.945306091', 'threshold_z': '2167.303763733', 'outward_x': '0.583541195', 'outward_z': '-0.812083539'}
PROFILE=['Atelier des teintes de tissu', 'Atelier des teintes de tissu', 'artistes préparent cadres et motifs colorés', 'teintes_tissu', 'textile', 'effets', 'graphique', '63503c', 'a48764', '6d795e', 'e9dfcf', '504033', 'lowcase:weavepanel:pigmenttray']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
