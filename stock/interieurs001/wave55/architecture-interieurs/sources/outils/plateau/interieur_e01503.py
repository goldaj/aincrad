"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01503'
SCENE='E01503'
ROW={'origin': 'E01503', 'entrance_id': '101503', 'model': 'Cite0', 'sx': '1.018888905', 'sy': '0.961336792', 'sz': '0.943103430', 'shell_width': '16.954311384', 'shell_depth': '9.657379127', 'ground_storey_height': '3.680958575', 'upper_storey_height': '2.989757422', 'storeys': '2', 'door_width': '2.302688926', 'door_height': '2.635985482', 'door_local_x': '0.000000000', 'threshold_x': '3159.382360535', 'threshold_z': '1649.258606567', 'outward_x': '0.489230236', 'outward_z': '-0.872154674'}
PROFILE=['Atelier des bandes de tissage de coffres', 'Atelier des bandes de tissage de coffres', 'occupants partagent formes et graphique', 'atelier_des_bandes_de_tissage_de_coffres', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:weavepanel:measure']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
