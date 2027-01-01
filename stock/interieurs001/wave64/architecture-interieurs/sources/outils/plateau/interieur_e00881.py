"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00881'
SCENE='E00881'
ROW={'origin': 'E00881', 'entrance_id': '100881', 'model': 'Cite5', 'sx': '1.063888909', 'sy': '0.958025455', 'sz': '0.944827605', 'shell_width': '17.703111447', 'shell_depth': '9.675034672', 'ground_storey_height': '3.580141127', 'upper_storey_height': '2.979459167', 'storeys': '3', 'door_width': '2.404388934', 'door_height': '2.626905799', 'door_local_x': '0.000000000', 'threshold_x': '3460.999375305', 'threshold_z': '1507.026933289', 'outward_x': '-0.554118208', 'outward_z': '0.832437993'}
PROFILE=['Salle des jeux à jetons de terre vernissée', 'Salle des jeux à jetons de terre vernissée', 'occupants partagent jetons et graphique', 'salle_des_jeux_à_jetons_de_terre_vernissée', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:gameboard:slate']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
