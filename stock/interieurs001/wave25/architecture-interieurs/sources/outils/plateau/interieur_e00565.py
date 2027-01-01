"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00565'
SCENE='E00565'
ROW={'origin': 'E00565', 'entrance_id': '100565', 'model': 'Cite4', 'sx': '0.711111106', 'sy': '0.967306256', 'sz': '1.135344844', 'shell_width': '11.832888803', 'shell_depth': '11.625931206', 'ground_storey_height': '3.703815655', 'upper_storey_height': '3.008322457', 'storeys': '2', 'door_width': '1.607111099', 'door_height': '2.652353755', 'door_local_x': '0.000000000', 'threshold_x': '1895.970526123', 'threshold_z': '1417.668829346', 'outward_x': '0.581555180', 'outward_z': '0.813506959'}
PROFILE=['Atelier des cahiers de comptage', 'Atelier des cahiers de comptage', 'occupants partagent volumes et graphique', 'cahiers_de_comptage', 'volumes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:ledgeropen:slate']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
