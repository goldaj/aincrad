"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01412'
SCENE='E01412'
ROW={'origin': 'E01412', 'entrance_id': '101412', 'model': 'Cite1', 'sx': '1.173333325', 'sy': '1.030111432', 'sz': '0.850862052', 'shell_width': '19.524266520', 'shell_depth': '8.712827417', 'ground_storey_height': '3.849526422', 'upper_storey_height': '3.203646554', 'storeys': '3', 'door_width': '2.651733313', 'door_height': '2.824565547', 'door_local_x': '0.000000000', 'threshold_x': '1423.437583008', 'threshold_z': '1632.149234619', 'outward_x': '0.660525978', 'outward_z': '-0.750803191'}
PROFILE=['Maison des jardiniers de jeux de cour', 'Maison des jardiniers de jeux de cour', 'occupants partagent herbier et jetons', 'maison_des_jardiniers_de_jeux_de_cour', 'herbier', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:planter:top']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
