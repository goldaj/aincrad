"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e03182'
SCENE='E03182'
ROW={'origin': 'E03182', 'entrance_id': '103182', 'model': 'Rue3', 'sx': '1.287222183', 'sy': '1.069889188', 'sz': '1.071551710', 'shell_width': '21.419377133', 'shell_depth': '10.972689510', 'ground_storey_height': '4.124422819', 'upper_storey_height': '3.327355374', 'storeys': '3', 'door_width': '2.391658817', 'door_height': '2.855534242', 'door_local_x': '0.000000000', 'threshold_x': '2119.842038498', 'threshold_z': '1972.654751587', 'outward_x': '0.217291512', 'outward_z': '-0.976106756'}
PROFILE=['Atelier des maisons en argile', 'Maisons en argile', 'potier réalisant de petites maquettes décoratives', 'maquette', 'maquette', 'etagere', 'pots', '71574c', 'c7b091', '557788', 'ded8c4', '9a7162', 'atelier']
INDEX=11
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
