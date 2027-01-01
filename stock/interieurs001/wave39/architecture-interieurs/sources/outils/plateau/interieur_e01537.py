"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01537'
SCENE='E01537'
ROW={'origin': 'E01537', 'entrance_id': '101537', 'model': 'Cite0', 'sx': '1.036666647', 'sy': '1.036347985', 'sz': '0.951724125', 'shell_width': '17.250132998', 'shell_depth': '9.745655042', 'ground_storey_height': '3.968176436', 'upper_storey_height': '3.223042234', 'storeys': '2', 'door_width': '2.342866621', 'door_height': '2.841666176', 'door_local_x': '0.000000000', 'threshold_x': '1742.197969208', 'threshold_z': '1665.233869324', 'outward_x': '0.512642426', 'outward_z': '0.858602203'}
PROFILE=['Cercle des jeux de clochettes', 'Cercle des jeux de clochettes', 'occupants partagent jetons et graphique', 'cercle_des_jeux_de_clochettes', 'jetons', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:bell:top']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
