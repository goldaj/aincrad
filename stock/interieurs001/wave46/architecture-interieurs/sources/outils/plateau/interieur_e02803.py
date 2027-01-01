"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02803'
SCENE='E02803'
ROW={'origin': 'E02803', 'entrance_id': '102803', 'model': 'Cite8', 'sx': '0.858888874', 'sy': '1.008878708', 'sz': '0.872413815', 'shell_width': '14.291910861', 'shell_depth': '8.933517465', 'ground_storey_height': '3.862996572', 'upper_storey_height': '3.137612782', 'storeys': '2', 'door_width': '1.941088855', 'door_height': '2.766345417', 'door_local_x': '0.000000000', 'threshold_x': '2268.820777283', 'threshold_z': '1905.839177551', 'outward_x': '-0.525917074', 'outward_z': '0.850535850'}
PROFILE=['Maison des gardes de feu', 'Maison des gardes de feu', 'occupants partagent formes et carte', 'maison_des_gardes_de_feu', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:candlestand:bridge']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
