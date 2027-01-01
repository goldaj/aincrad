"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04047'
SCENE='E04047'
ROW={'origin': 'E04047', 'entrance_id': '104047', 'model': 'Cite5', 'sx': '1.395000008', 'sy': '1.032045245', 'sz': '1.024999987', 'shell_width': '23.212800131', 'shell_depth': '10.495999868', 'ground_storey_height': '3.856753081', 'upper_storey_height': '3.209660712', 'storeys': '3', 'door_width': '3.152700018', 'door_height': '2.829868062', 'door_local_x': '0.000000000', 'threshold_x': '3134.715123749', 'threshold_z': '2153.027380371', 'outward_x': '0.256289375', 'outward_z': '-0.966600102'}
PROFILE=["Atelier des tablettes d'ardoise", "Atelier des tablettes d'ardoise", 'occupants partagent graphique et lettres', "atelier_des_tablettes_d'ardoise", 'graphique', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:slate:quillstand']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
