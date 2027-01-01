"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02686'
SCENE='E02686'
ROW={'origin': 'E02686', 'entrance_id': '102686', 'model': 'Cite9', 'sx': '0.989444457', 'sy': '1.076615214', 'sz': '1.137931043', 'shell_width': '16.464355769', 'shell_depth': '11.652413876', 'ground_storey_height': '4.023311056', 'upper_storey_height': '3.348273317', 'storeys': '3', 'door_width': '2.236144473', 'door_height': '2.952078918', 'door_local_x': '0.000000000', 'threshold_x': '4184.948230438', 'threshold_z': '1875.658284302', 'outward_x': '0.324082531', 'outward_z': '-0.946028812'}
PROFILE=['Atelier des livres de règles', 'Atelier des livres de règles', 'occupants partagent volumes et jetons', 'atelier_des_livres_de_règles', 'volumes', 'effets', 'jetons', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:ledgeropen:gameboard']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
