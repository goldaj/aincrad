"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02362'
SCENE='E02362'
ROW={'origin': 'E02362', 'entrance_id': '102362', 'model': 'Cite3', 'sx': '0.937222240', 'sy': '1.048010468', 'sz': '1.224999973', 'shell_width': '15.595378081', 'shell_depth': '12.543999727', 'ground_storey_height': '3.763405592', 'upper_storey_height': '3.259312557', 'storeys': '3', 'door_width': '2.118122263', 'door_height': '2.873644705', 'door_local_x': '0.000000000', 'threshold_x': '3301.433991089', 'threshold_z': '1816.088533936', 'outward_x': '-0.217802570', 'outward_z': '-0.975992849'}
PROFILE=['Atelier des peignes de soie', 'Atelier des peignes de soie', 'occupants partagent formes et graphique', 'atelier_des_peignes_de_soie', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:comb:weavepanel']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
