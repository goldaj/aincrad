"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04131'
SCENE='E04131'
ROW={'origin': 'E04131', 'entrance_id': '104131', 'model': 'Cite11', 'sx': '0.981666657', 'sy': '1.154342175', 'sz': '1.092241390', 'shell_width': '16.334933168', 'shell_depth': '11.184551830', 'ground_storey_height': '4.145242749', 'upper_storey_height': '3.590004163', 'storeys': '3', 'door_width': '2.218566644', 'door_height': '3.165206243', 'door_local_x': '0.000000000', 'threshold_x': '3116.807428284', 'threshold_z': '2177.698768311', 'outward_x': '-0.240058620', 'outward_z': '0.970758394'}
PROFILE=['Maison des navettes et jeux de comptoir', 'Maison des navettes et jeux de comptoir', 'occupants partagent formes et jetons', 'maison_des_navettes_et_jeux_de_comptoir', 'formes', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:shuttle:gameboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
