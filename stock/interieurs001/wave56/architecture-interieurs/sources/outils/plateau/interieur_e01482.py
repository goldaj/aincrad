"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01482'
SCENE='E01482'
ROW={'origin': 'E01482', 'entrance_id': '101482', 'model': 'Cite2', 'sx': '1.348888878', 'sy': '0.953963041', 'sz': '1.133620718', 'shell_width': '22.445510937', 'shell_depth': '11.608276155', 'ground_storey_height': '3.845425020', 'upper_storey_height': '2.966825058', 'storeys': '2', 'door_width': '3.048488865', 'door_height': '2.615766659', 'door_local_x': '0.000000000', 'threshold_x': '1332.622411194', 'threshold_z': '1644.882212830', 'outward_x': '0.658558145', 'outward_z': '-0.752529847'}
PROFILE=['Atelier des bandes de tissage de paniers', 'Atelier des bandes de tissage de paniers', 'occupants partagent formes et graphique', 'atelier_des_bandes_de_tissage_de_paniers', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:weavepanel:measure']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
