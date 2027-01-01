"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04192'
SCENE='E04192'
ROW={'origin': 'E04192', 'entrance_id': '104192', 'model': 'Cite10', 'sx': '0.848333344', 'sy': '1.039469719', 'sz': '0.899137945', 'shell_width': '14.116266850', 'shell_depth': '9.207172559', 'ground_storey_height': '4.190102437', 'upper_storey_height': '3.232750826', 'storeys': '2', 'door_width': '1.917233358', 'door_height': '2.850225969', 'door_local_x': '0.000000000', 'threshold_x': '1800.783498230', 'threshold_z': '2178.496477356', 'outward_x': '-0.366338843', 'outward_z': '-0.930481516'}
PROFILE=['Maison des jeux des chemins du quartier', 'Maison des jeux des chemins du quartier', 'occupants partagent jetons et carte', 'jeux_des_chemins_du_quartier', 'jetons', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:gameboard:routeboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
