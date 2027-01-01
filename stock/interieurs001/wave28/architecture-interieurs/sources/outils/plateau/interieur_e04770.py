"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04770'
SCENE='E04770'
ROW={'origin': 'E04770', 'entrance_id': '104770', 'model': 'Cite7', 'sx': '1.383888854', 'sy': '0.971096575', 'sz': '0.854310344', 'shell_width': '23.027910535', 'shell_depth': '8.748137919', 'ground_storey_height': '3.487207802', 'upper_storey_height': '3.020110349', 'storeys': '3', 'door_width': '3.127588811', 'door_height': '2.662746809', 'door_local_x': '0.000000000', 'threshold_x': '2974.135267639', 'threshold_z': '2281.907186890', 'outward_x': '-0.343987489', 'outward_z': '0.938974231'}
PROFILE=['Atelier des pièces de tissus', 'Atelier des pièces de tissus', 'occupants partagent textile et formes', 'atelier_des_pièces_de_tissus', 'textile', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:weavepanel:comb']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
