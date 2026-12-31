"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e04856'
SCENE='E04856'
ROW={'origin': 'E04856', 'entrance_id': '104856', 'model': 'Cite11', 'sx': '1.104999994', 'sy': '0.966807306', 'sz': '0.868103441', 'shell_width': '18.387199896', 'shell_depth': '8.889379235', 'ground_storey_height': '3.471805035', 'upper_storey_height': '3.006770721', 'storeys': '3', 'door_width': '2.497299986', 'door_height': '2.650985633', 'door_local_x': '0.000000000', 'threshold_x': '2778.959546204', 'threshold_z': '2288.745823059', 'outward_x': '-0.663795680', 'outward_z': '-0.747913963'}
PROFILE=['Le cercle des voisins conteurs de soir', 'Conteurs du soir', 'amis qui partagent histoires en fin de journée', 'veille_scene', 'masques', 'banquettes', 'manuscrit', '63404a', 'b88d73', '7f617f', 'e5d5c0', '5d796c', 'theatre']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
