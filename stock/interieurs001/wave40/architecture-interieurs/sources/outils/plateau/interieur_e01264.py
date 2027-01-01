"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01264'
SCENE='E01264'
ROW={'origin': 'E01264', 'entrance_id': '101264', 'model': 'Cite4', 'sx': '1.211111086', 'sy': '1.005176663', 'sz': '1.210344843', 'shell_width': '20.152888474', 'shell_depth': '12.393931195', 'ground_storey_height': '3.848821444', 'upper_storey_height': '3.126099423', 'storeys': '2', 'door_width': '2.737111055', 'door_height': '2.756194411', 'door_local_x': '0.000000000', 'threshold_x': '3662.580255661', 'threshold_z': '1594.749431763', 'outward_x': '0.108172864', 'outward_z': '-0.994132100'}
PROFILE=['Atelier des tresses de bannières', 'Atelier des tresses de bannières', 'occupants partagent formes et graphique', 'atelier_des_tresses_de_bannières', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:weavepanel:braidframe']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
