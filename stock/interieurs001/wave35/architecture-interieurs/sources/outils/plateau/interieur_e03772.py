"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03772'
SCENE='E03772'
ROW={'origin': 'E03772', 'entrance_id': '103772', 'model': 'Cite11', 'sx': '1.437777758', 'sy': '1.106066704', 'sz': '1.191379317', 'shell_width': '23.924621887', 'shell_depth': '12.199724204', 'ground_storey_height': '3.971885533', 'upper_storey_height': '3.439867449', 'storeys': '3', 'door_width': '3.249377732', 'door_height': '3.032834902', 'door_local_x': '0.000000000', 'threshold_x': '1293.472454071', 'threshold_z': '2111.202497559', 'outward_x': '-0.379940550', 'outward_z': '0.925010907'}
PROFILE=['Atelier des formes de petites arcades', 'Atelier des formes de petites arcades', 'occupants partagent maquette et graphique', 'atelier_des_formes_de_petites_arcades', 'maquette', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:modelarch:slate']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
