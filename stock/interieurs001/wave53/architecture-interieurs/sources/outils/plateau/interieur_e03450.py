"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03450'
SCENE='E03450'
ROW={'origin': 'E03450', 'entrance_id': '103450', 'model': 'Cite5', 'sx': '0.921666661', 'sy': '1.048521876', 'sz': '1.129310384', 'shell_width': '15.336533231', 'shell_depth': '11.564138331', 'ground_storey_height': '3.918326252', 'upper_storey_height': '3.260903035', 'storeys': '3', 'door_width': '2.082966653', 'door_height': '2.875046985', 'door_local_x': '0.000000000', 'threshold_x': '1008.951724062', 'threshold_z': '2038.121965942', 'outward_x': '-0.004886903', 'outward_z': '0.999988059'}
PROFILE=['Cercle des joueurs de plateau du soir', 'Cercle des joueurs de plateau du soir', 'occupants partagent jetons et lettres', 'cercle_des_joueurs_de_plateau_du_soir', 'jetons', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:gameboard:candlestand']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
