"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03413'
SCENE='E03413'
ROW={'origin': 'E03413', 'entrance_id': '103413', 'model': 'Cite4', 'sx': '1.057222227', 'sy': '0.976046503', 'sz': '1.047413793', 'shell_width': '17.592177857', 'shell_depth': '10.725517244', 'ground_storey_height': '3.737282058', 'upper_storey_height': '3.035504623', 'storeys': '2', 'door_width': '2.389322233', 'door_height': '2.676319510', 'door_local_x': '0.000000000', 'threshold_x': '4735.348504028', 'threshold_z': '2019.029852600', 'outward_x': '-0.449630802', 'outward_z': '-0.893214499'}
PROFILE=['Cercle des cahiers illustrés', 'Cercle des cahiers illustrés', 'apprentis dessinent motifs et récits', 'cahiers_illustres', 'graphique', 'effets', 'volumes', '6a5546', 'ac9674', '6c8390', 'e3dac6', '554437', 'lowcase:ledgeropen:slate']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
