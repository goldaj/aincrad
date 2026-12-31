"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e01634'
SCENE='E01634'
ROW={'origin': 'E01634', 'entrance_id': '101634', 'model': 'Cite1', 'sx': '1.095555589', 'sy': '0.970731378', 'sz': '0.863793100', 'shell_width': '18.230045005', 'shell_depth': '8.845241344', 'ground_storey_height': '3.627623158', 'upper_storey_height': '3.018974584', 'storeys': '3', 'door_width': '2.475955632', 'door_height': '2.661745437', 'door_local_x': '0.000000000', 'threshold_x': '2386.800689926', 'threshold_z': '1685.228991394', 'outward_x': '0.040829351', 'outward_z': '0.999166134'}
PROFILE=['Foyer des amis des puzzles de voyage', 'Puzzles de voyage', 'amis qui jouent avec pièces et maquettes', 'puzzles_cabanes', 'formes', 'bancs', 'maquettes', '63493b', 'b68c64', '80718a', 'e7dbbd', '61775f', 'salon']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
