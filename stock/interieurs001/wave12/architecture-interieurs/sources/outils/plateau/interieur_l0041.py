"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0041'
SCENE='L0041'
ROW={'origin': 'L0041', 'entrance_id': '300041', 'model': 'Logette5', 'sx': '1.385816455', 'sy': '1.037899971', 'sz': '1.294179440', 'shell_width': '12.926895891', 'shell_depth': '8.158507187', 'ground_storey_height': '4.202456983', 'upper_storey_height': '3.436486804', 'storeys': '2', 'door_width': '2.558217176', 'door_height': '2.986038217', 'door_local_x': '4.167150080', 'threshold_x': '3007.760099070', 'threshold_z': '4387.761873896', 'outward_x': '-1.000000000', 'outward_z': '-0.000000673'}
PROFILE=['Logette du cuivre ornemental', 'Logette du cuivre ornemental', 'artisan de petits bols décoratifs', 'copper_bowls', 'pots', 'réserve', 'formes', '656641', '9fb567', '685b8a', 'd2e0ad', '735475', 'vie']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
