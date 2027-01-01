"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00636'
SCENE='E00636'
ROW={'origin': 'E00636', 'entrance_id': '100636', 'model': 'Cite9', 'sx': '0.852777793', 'sy': '1.083640456', 'sz': '1.231896542', 'shell_width': '14.190222483', 'shell_depth': '12.614620590', 'ground_storey_height': '4.049564385', 'upper_storey_height': '3.370121819', 'storeys': '3', 'door_width': '1.927277813', 'door_height': '2.971342131', 'door_local_x': '0.000000000', 'threshold_x': '2654.779318237', 'threshold_z': '1439.716262817', 'outward_x': '0.432715233', 'outward_z': '0.901530658'}
PROFILE=['Salle des jeux de jetons laqués', 'Salle des jeux de jetons laqués', 'occupants partagent jetons et graphique', 'salle_des_jeux_de_jetons_laqués', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:gameboard:pigmenttray']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
