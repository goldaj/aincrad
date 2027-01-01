"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03234'
SCENE='E03234'
ROW={'origin': 'E03234', 'entrance_id': '103234', 'model': 'Cite9', 'sx': '1.030000009', 'sy': '0.985883713', 'sz': '1.137068951', 'shell_width': '17.139200142', 'shell_depth': '11.643586058', 'ground_storey_height': '3.684247435', 'upper_storey_height': '3.066098347', 'storeys': '3', 'door_width': '2.327800019', 'door_height': '2.703293140', 'door_local_x': '0.000000000', 'threshold_x': '3291.039304199', 'threshold_z': '1992.008387451', 'outward_x': '-0.537741122', 'outward_z': '0.843110008'}
PROFILE=['Cercle des dessins de carreaux', 'Cercle des dessins de carreaux', 'occupants partagent graphique et formes', 'cercle_des_dessins_de_carreaux', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:tilemodel:slate']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
