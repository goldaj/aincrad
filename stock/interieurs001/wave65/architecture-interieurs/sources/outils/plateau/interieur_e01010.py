"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01010'
SCENE='E01010'
ROW={'origin': 'E01010', 'entrance_id': '101010', 'model': 'Cite8', 'sx': '1.072222251', 'sy': '1.068284154', 'sz': '0.971551705', 'shell_width': '17.841778258', 'shell_depth': '9.948689457', 'ground_storey_height': '4.090460025', 'upper_storey_height': '3.322363719', 'storeys': '2', 'door_width': '2.423222287', 'door_height': '2.929235150', 'door_local_x': '0.000000000', 'threshold_x': '1748.318404541', 'threshold_z': '1539.866979675', 'outward_x': '0.456010959', 'outward_z': '0.889974160'}
PROFILE=['Atelier des bandes de tissage de tentures de jardin nocturne', 'Atelier des bandes de tissage de tentures de jardin nocturne', 'occupants partagent formes et herbier', 'atelier_des_bandes_de_tissage_de_tentures_de_jardin_nocturne', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:weavepanel:planter']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
