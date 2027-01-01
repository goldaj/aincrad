"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02782'
SCENE='E02782'
ROW={'origin': 'E02782', 'entrance_id': '102782', 'model': 'Cite5', 'sx': '0.709444425', 'sy': '1.032159328', 'sz': '1.021551740', 'shell_width': '11.805155228', 'shell_depth': '10.460689821', 'ground_storey_height': '3.857179410', 'upper_storey_height': '3.210015512', 'storeys': '3', 'door_width': '1.603344400', 'door_height': '2.830180879', 'door_local_x': '0.000000000', 'threshold_x': '2404.752621765', 'threshold_z': '1893.868008423', 'outward_x': '0.518624052', 'outward_z': '-0.855002393'}
PROFILE=['Cercle des mesures de couleur', 'Cercle des mesures de couleur', 'occupants partagent plans et graphique', 'cercle_des_mesures_de_couleur', 'plans', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:measure:pigmenttray']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
