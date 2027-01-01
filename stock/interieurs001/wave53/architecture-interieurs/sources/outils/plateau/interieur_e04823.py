"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04823'
SCENE='E04823'
ROW={'origin': 'E04823', 'entrance_id': '104823', 'model': 'Cite4', 'sx': '1.113888874', 'sy': '1.082546234', 'sz': '1.224137935', 'shell_width': '18.535110861', 'shell_depth': '12.535172457', 'ground_storey_height': '4.145069530', 'upper_storey_height': '3.366718788', 'storeys': '2', 'door_width': '2.517388855', 'door_height': '2.968341774', 'door_local_x': '0.000000000', 'threshold_x': '4920.035709534', 'threshold_z': '2282.056007385', 'outward_x': '-0.664448117', 'outward_z': '-0.747334396'}
PROFILE=["Maison des entreteneurs d'objets de jeux", "Maison des entreteneurs d'objets de jeux", 'occupants partagent jetons et formes', "maison_des_entreteneurs_d'objets_de_jeux", 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:duster:gameboard']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
