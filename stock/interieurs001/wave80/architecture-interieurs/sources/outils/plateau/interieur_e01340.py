"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01340'
SCENE='E01340'
ROW={'origin': 'E01340', 'entrance_id': '101340', 'model': 'Cite3', 'sx': '1.171111088', 'sy': '0.993581176', 'sz': '1.263793081', 'shell_width': '19.487288497', 'shell_depth': '12.941241153', 'ground_storey_height': '3.567950002', 'upper_storey_height': '3.090037457', 'storeys': '3', 'door_width': '2.646711058', 'door_height': '2.724399584', 'door_local_x': '0.000000000', 'threshold_x': '4217.690809326', 'threshold_z': '1611.872205200', 'outward_x': '0.496216516', 'outward_z': '-0.868198808'}
PROFILE=['Maison des pots de fleurs près des trames', 'Maison des pots de fleurs près des trames', 'occupants partagent herbier et formes', 'maison_des_pots_de_fleurs_près_des_trames', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:planter:shuttle']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
