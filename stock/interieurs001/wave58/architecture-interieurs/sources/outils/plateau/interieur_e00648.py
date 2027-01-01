"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00648'
SCENE='E00648'
ROW={'origin': 'E00648', 'entrance_id': '100648', 'model': 'Cite7', 'sx': '0.746666651', 'sy': '1.103420258', 'sz': '1.243103452', 'shell_width': '12.424533079', 'shell_depth': '12.729379346', 'ground_storey_height': '3.962382145', 'upper_storey_height': '3.431637001', 'storeys': '3', 'door_width': '1.687466632', 'door_height': '3.025578346', 'door_local_x': '0.000000000', 'threshold_x': '1856.441827393', 'threshold_z': '1432.297936096', 'outward_x': '-0.620326785', 'outward_z': '-0.784343471'}
PROFILE=['Salle des jeux à jetons de verre', 'Salle des jeux à jetons de verre', 'occupants partagent jetons et graphique', 'salle_des_jeux_à_jetons_de_verre', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:gameboard:pigmenttray']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
