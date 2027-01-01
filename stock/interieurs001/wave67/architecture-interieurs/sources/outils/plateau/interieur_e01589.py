"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01589'
SCENE='E01589'
ROW={'origin': 'E01589', 'entrance_id': '101589', 'model': 'Cite0', 'sx': '1.146111115', 'sy': '0.994212091', 'sz': '1.245689696', 'shell_width': '19.071288949', 'shell_depth': '12.755862484', 'ground_storey_height': '3.806838096', 'upper_storey_height': '3.091999603', 'storeys': '2', 'door_width': '2.590211119', 'door_height': '2.726129553', 'door_local_x': '0.000000000', 'threshold_x': '3785.633986511', 'threshold_z': '1666.461661377', 'outward_x': '0.436487742', 'outward_z': '-0.899710204'}
PROFILE=['Foyer des porteurs de repas des marchés fleuris', 'Foyer des porteurs de repas des marchés fleuris', 'occupants partagent formes et herbier', 'foyer_des_porteurs_de_repas_des_marchés_fleuris', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:breadboard:rake']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
