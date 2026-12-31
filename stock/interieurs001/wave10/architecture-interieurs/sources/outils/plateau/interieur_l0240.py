"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0240'
SCENE='L0240'
ROW={'origin': 'L0240', 'entrance_id': '300240', 'model': 'Logette1', 'sx': '1.284998747', 'sy': '0.940400004', 'sz': '1.289724712', 'shell_width': '11.986468315', 'shell_depth': '8.130424582', 'ground_storey_height': '3.807679618', 'upper_storey_height': '3.113664415', 'storeys': '2', 'door_width': '2.372107687', 'door_height': '2.705530813', 'door_local_x': '-3.863991233', 'threshold_x': '3502.875362484', 'threshold_z': '2531.577649234', 'outward_x': '0.614560992', 'outward_z': '-0.788869310'}
PROFILE=['Atelier des signes dessinés', 'Signes dessinés', 'artiste de petits panneaux figuratifs', 'signpaint', 'graphique', 'tableaux', 'formes', '434f60', '6777a6', '9d846c', 'b6bfe3', '607554', 'vie']
INDEX=13
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
