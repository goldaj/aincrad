"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01843'
SCENE='E01843'
ROW={'origin': 'E01843', 'entrance_id': '101843', 'model': 'Cite2', 'sx': '0.691666634', 'sy': '1.009057045', 'sz': '1.194827589', 'shell_width': '11.509332791', 'shell_depth': '12.235034507', 'ground_storey_height': '4.067508948', 'upper_storey_height': '3.138167410', 'storeys': '2', 'door_width': '1.563166593', 'door_height': '2.766834417', 'door_local_x': '0.000000000', 'threshold_x': '1239.685153198', 'threshold_z': '1713.642852783', 'outward_x': '-0.448695198', 'outward_z': '-0.893684854'}
PROFILE=['Atelier des toupies rainurées', 'Atelier des toupies rainurées', 'occupants partagent jetons et formes', 'atelier_des_toupies_rainurées', 'jetons', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:top:measure']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
