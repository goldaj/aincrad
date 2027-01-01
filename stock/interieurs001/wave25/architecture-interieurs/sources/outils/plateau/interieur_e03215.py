"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03215'
SCENE='E03215'
ROW={'origin': 'E03215', 'entrance_id': '103215', 'model': 'Cite0', 'sx': '0.829999970', 'sy': '0.948746502', 'sz': '1.114655160', 'shell_width': '13.811199505', 'shell_depth': '11.414068837', 'ground_storey_height': '3.632750358', 'upper_storey_height': '2.950601622', 'storeys': '2', 'door_width': '1.875799933', 'door_height': '2.601462910', 'door_local_x': '0.000000000', 'threshold_x': '1183.390594015', 'threshold_z': '1989.695321045', 'outward_x': '-0.024432178', 'outward_z': '0.999701490'}
PROFILE=['Atelier des couleurs de rubans', 'Atelier des couleurs de rubans', 'occupants partagent textile et graphique', 'couleurs_de_rubans', 'textile', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:weavepanel:pigmenttray']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
