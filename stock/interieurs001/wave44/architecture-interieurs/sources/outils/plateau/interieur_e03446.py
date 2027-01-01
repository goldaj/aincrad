"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03446'
SCENE='E03446'
ROW={'origin': 'E03446', 'entrance_id': '103446', 'model': 'Cite9', 'sx': '1.311666631', 'sy': '1.107691407', 'sz': '1.171551682', 'shell_width': '21.826132733', 'shell_depth': '11.996689227', 'ground_storey_height': '4.139442789', 'upper_storey_height': '3.444920276', 'storeys': '3', 'door_width': '2.964366585', 'door_height': '3.037289839', 'door_local_x': '0.000000000', 'threshold_x': '3828.644986420', 'threshold_z': '2025.318330078', 'outward_x': '0.240905682', 'outward_z': '-0.970548532'}
PROFILE=["Atelier des ardoises d'étal", "Atelier des ardoises d'étal", 'occupants partagent graphique et formes', "atelier_des_ardoises_d'étal", 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:slate:breadboard']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
