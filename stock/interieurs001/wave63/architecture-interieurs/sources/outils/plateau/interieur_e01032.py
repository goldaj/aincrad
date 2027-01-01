"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01032'
SCENE='E01032'
ROW={'origin': 'E01032', 'entrance_id': '101032', 'model': 'Cite0', 'sx': '1.101111101', 'sy': '0.949422538', 'sz': '1.177586182', 'shell_width': '18.322488716', 'shell_depth': '12.058482502', 'ground_storey_height': '3.635338899', 'upper_storey_height': '2.952704094', 'storeys': '2', 'door_width': '2.488511088', 'door_height': '2.603316600', 'door_local_x': '0.000000000', 'threshold_x': '4112.866642456', 'threshold_z': '1536.302299194', 'outward_x': '0.445572923', 'outward_z': '-0.895245648'}
PROFILE=['Atelier des bandes de tissage de tentures de jardin', 'Atelier des bandes de tissage de tentures de jardin', 'occupants partagent formes et herbier', 'atelier_des_bandes_de_tissage_de_tentures_de_jardin', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:weavepanel:planter']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
