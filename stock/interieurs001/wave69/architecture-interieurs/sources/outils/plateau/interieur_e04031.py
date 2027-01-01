"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04031'
SCENE='E04031'
ROW={'origin': 'E04031', 'entrance_id': '104031', 'model': 'Cite5', 'sx': '1.096666680', 'sy': '1.027694464', 'sz': '0.879310371', 'shell_width': '18.248533550', 'shell_depth': '9.004138197', 'ground_storey_height': '3.840494211', 'upper_storey_height': '3.196129782', 'storeys': '3', 'door_width': '2.478466696', 'door_height': '2.817938220', 'door_local_x': '0.000000000', 'threshold_x': '2809.510427551', 'threshold_z': '2159.617891235', 'outward_x': '0.579850102', 'outward_z': '0.814723180'}
PROFILE=['Bureau de pesée des fils et rubans', 'Bureau de pesée des fils et rubans', 'occupants partagent formes et graphique', 'bureau_de_pesée_des_fils_et_rubans', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:scale:weavepanel']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
