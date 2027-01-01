"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03273'
SCENE='E03273'
ROW={'origin': 'E03273', 'entrance_id': '103273', 'model': 'Cite5', 'sx': '0.970555529', 'sy': '0.948679864', 'sz': '1.206034457', 'shell_width': '16.150043997', 'shell_depth': '12.349792841', 'ground_storey_height': '3.545216653', 'upper_storey_height': '2.950394378', 'storeys': '3', 'door_width': '2.193455495', 'door_height': '2.601280188', 'door_local_x': '0.000000000', 'threshold_x': '2293.271199646', 'threshold_z': '1989.498507080', 'outward_x': '0.228520791', 'outward_z': '-0.973539033'}
PROFILE=['Atelier des navettes à motif de chevrons', 'Atelier des navettes à motif de chevrons', 'occupants partagent formes et graphique', 'atelier_des_navettes_à_motif_de_chevrons', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:shuttle:tilemodel']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
