"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02353'
SCENE='E02353'
ROW={'origin': 'E02353', 'entrance_id': '102353', 'model': 'Cite7', 'sx': '0.816111111', 'sy': '1.087277293', 'sz': '0.870689646', 'shell_width': '13.580088887', 'shell_depth': '8.915861979', 'ground_storey_height': '3.904412760', 'upper_storey_height': '3.381432382', 'storeys': '3', 'door_width': '1.844411111', 'door_height': '2.981314338', 'door_local_x': '0.000000000', 'threshold_x': '1709.566066895', 'threshold_z': '1816.182921448', 'outward_x': '-0.447290836', 'outward_z': '-0.894388567'}
PROFILE=["Atelier des tissus d'épreuve", "Atelier des tissus d'épreuve", 'occupants partagent graphique et formes', "atelier_des_tissus_d'épreuve", 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:weavepanel:loom']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
