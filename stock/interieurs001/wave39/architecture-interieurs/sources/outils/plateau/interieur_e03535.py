"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03535'
SCENE='E03535'
ROW={'origin': 'E03535', 'entrance_id': '103535', 'model': 'Cite11', 'sx': '1.125555606', 'sy': '1.165663838', 'sz': '0.843965512', 'shell_width': '18.729245277', 'shell_depth': '8.642206846', 'ground_storey_height': '4.185898844', 'upper_storey_height': '3.625214537', 'storeys': '3', 'door_width': '2.543755669', 'door_height': '3.196250245', 'door_local_x': '0.000000000', 'threshold_x': '2314.839935608', 'threshold_z': '2054.570628357', 'outward_x': '-0.261515394', 'outward_z': '0.965199305'}
PROFILE=['Atelier des instruments de taille', 'Atelier des instruments de taille', 'occupants partagent formes et graphique', 'atelier_des_instruments_de_taille', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:measure:comb']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
