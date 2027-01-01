"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00141'
SCENE='E00141'
ROW={'origin': 'E00141', 'entrance_id': '100141', 'model': 'Cite4', 'sx': '0.869999986', 'sy': '1.065669060', 'sz': '1.044827604', 'shell_width': '14.476799775', 'shell_depth': '10.699034666', 'ground_storey_height': '4.080446830', 'upper_storey_height': '3.314230776', 'storeys': '2', 'door_width': '1.966199969', 'door_height': '2.922064562', 'door_local_x': '0.000000000', 'threshold_x': '2265.829703369', 'threshold_z': '1273.180227356', 'outward_x': '-0.510392834', 'outward_z': '0.859941367'}
PROFILE=['Atelier des dessins de jardin', 'Atelier des dessins de jardin', 'occupants partagent graphique et herbier', 'atelier_des_dessins_de_jardin', 'graphique', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:slate:planter']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
