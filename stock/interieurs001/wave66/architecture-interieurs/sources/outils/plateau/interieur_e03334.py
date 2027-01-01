"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03334'
SCENE='E03334'
ROW={'origin': 'E03334', 'entrance_id': '103334', 'model': 'Cite3', 'sx': '0.726666673', 'sy': '0.944330096', 'sz': '1.230172462', 'shell_width': '12.091733441', 'shell_depth': '12.596966008', 'ground_storey_height': '3.391089376', 'upper_storey_height': '2.936866599', 'storeys': '3', 'door_width': '1.642266681', 'door_height': '2.589353124', 'door_local_x': '0.000000000', 'threshold_x': '905.819981384', 'threshold_z': '2012.261281738', 'outward_x': '0.573147459', 'outward_z': '0.819452250'}
PROFILE=['Atelier des peignes de jeunes tisserands', 'Atelier des peignes de jeunes tisserands', 'occupants partagent formes et graphique', 'atelier_des_peignes_de_jeunes_tisserands', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:comb:bell']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
