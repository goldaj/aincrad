"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02728'
SCENE='E02728'
ROW={'origin': 'E02728', 'entrance_id': '102728', 'model': 'Cite3', 'sx': '1.188888930', 'sy': '1.066056252', 'sz': '0.831034502', 'shell_width': '19.783111797', 'shell_depth': '8.509793302', 'ground_storey_height': '3.828207999', 'upper_storey_height': '3.315434942', 'storeys': '3', 'door_width': '2.686888982', 'door_height': '2.923126242', 'door_local_x': '0.000000000', 'threshold_x': '2282.310849457', 'threshold_z': '1892.789641724', 'outward_x': '-0.498033756', 'outward_z': '0.867157643'}
PROFILE=['Atelier des peignes de tapisserie', 'Atelier des peignes de tapisserie', 'occupants partagent formes et graphique', 'atelier_des_peignes_de_tapisserie', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:comb:tilemodel']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
