"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04491'
SCENE='E04491'
ROW={'origin': 'E04491', 'entrance_id': '104491', 'model': 'Cite11', 'sx': '0.806111131', 'sy': '0.945000947', 'sz': '1.134482812', 'shell_width': '13.413689219', 'shell_depth': '11.617103993', 'ground_storey_height': '3.393498399', 'upper_storey_height': '2.938952944', 'storeys': '3', 'door_width': '1.821811156', 'door_height': '2.591192595', 'door_local_x': '0.000000000', 'threshold_x': '4370.462773895', 'threshold_z': '2238.896879272', 'outward_x': '-0.307688758', 'outward_z': '0.951487061'}
PROFILE=['Atelier des chandeliers de petites chapelles', 'Atelier des chandeliers de petites chapelles', 'occupants partagent formes et graphique', 'atelier_des_chandeliers_de_petites_chapelles', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:candlestand:modelarch']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
