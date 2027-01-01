"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00776'
SCENE='E00776'
ROW={'origin': 'E00776', 'entrance_id': '100776', 'model': 'Cite7', 'sx': '0.700555568', 'sy': '0.958723962', 'sz': '1.029310344', 'shell_width': '11.657244654', 'shell_depth': '10.540137918', 'ground_storey_height': '3.442777749', 'upper_storey_height': '2.981631523', 'storeys': '3', 'door_width': '1.583255584', 'door_height': '2.628821105', 'door_local_x': '0.000000000', 'threshold_x': '3953.426205444', 'threshold_z': '1480.769555054', 'outward_x': '-0.433344530', 'outward_z': '0.901228339'}
PROFILE=['Atelier des incrustations de tabourets', 'Atelier des incrustations de tabourets', 'occupants partagent graphique et formes', 'atelier_des_incrustations_de_tabourets', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:tilemodel:comb']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
