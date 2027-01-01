"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01166'
SCENE='E01166'
ROW={'origin': 'E01166', 'entrance_id': '101166', 'model': 'Cite4', 'sx': '1.236666698', 'sy': '1.042917490', 'sz': '1.202586192', 'shell_width': '20.578133848', 'shell_depth': '12.314482601', 'ground_storey_height': '3.993331069', 'upper_storey_height': '3.243473394', 'storeys': '2', 'door_width': '2.794866737', 'door_height': '2.859679758', 'door_local_x': '0.000000000', 'threshold_x': '1677.773758240', 'threshold_z': '1581.117809448', 'outward_x': '0.504075456', 'outward_z': '0.863659617'}
PROFILE=['Foyer des fabricants de housses de corbeilles', 'Foyer des fabricants de housses de corbeilles', 'occupants partagent formes et lettres', 'foyer_des_fabricants_de_housses_de_corbeilles', 'formes', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:sewingbox:measure']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
