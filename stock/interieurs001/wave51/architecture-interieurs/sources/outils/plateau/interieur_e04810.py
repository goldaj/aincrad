"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04810'
SCENE='E04810'
ROW={'origin': 'E04810', 'entrance_id': '104810', 'model': 'Cite0', 'sx': '1.088333286', 'sy': '1.027704835', 'sz': '1.001724144', 'shell_width': '18.109865884', 'shell_depth': '10.257655230', 'ground_storey_height': '3.935081813', 'upper_storey_height': '3.196162037', 'storeys': '2', 'door_width': '2.459633227', 'door_height': '2.817966657', 'door_local_x': '0.000000000', 'threshold_x': '3049.262672119', 'threshold_z': '2288.597166748', 'outward_x': '-0.315317822', 'outward_z': '0.948986128'}
PROFILE=['Atelier des cartes de promenades', 'Atelier des cartes de promenades', 'occupants partagent carte et lettres', 'atelier_des_cartes_de_promenades', 'carte', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:routeboard:quillstand']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
