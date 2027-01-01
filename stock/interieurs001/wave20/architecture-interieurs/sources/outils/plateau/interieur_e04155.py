"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e04155'
SCENE='E04155'
ROW={'origin': 'E04155', 'entrance_id': '104155', 'model': 'Cite3', 'sx': '0.901111106', 'sy': '1.037963390', 'sz': '1.186206881', 'shell_width': '14.994488806', 'shell_depth': '12.146758458', 'ground_storey_height': '3.727326535', 'upper_storey_height': '3.228066144', 'storeys': '3', 'door_width': '2.036511100', 'door_height': '2.846095616', 'door_local_x': '0.000000000', 'threshold_x': '4766.370100708', 'threshold_z': '2181.659403687', 'outward_x': '0.530215245', 'outward_z': '0.847863075'}
PROFILE=['Atelier de réparation des rubans', 'Atelier de réparation des rubans', 'artisans de rubans et liens décoratifs', 'reparation_rubans', 'textile', 'effets', 'cordes', '594739', '9b826b', '8a815f', 'e3dac6', '44372c', 'bench:shuttle:rings']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
