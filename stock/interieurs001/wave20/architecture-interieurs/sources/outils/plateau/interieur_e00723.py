"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e00723'
SCENE='E00723'
ROW={'origin': 'E00723', 'entrance_id': '100723', 'model': 'Cite2', 'sx': '0.914999979', 'sy': '0.955506027', 'sz': '1.164655116', 'shell_width': '15.225599649', 'shell_depth': '11.926068390', 'ground_storey_height': '3.851644794', 'upper_storey_height': '2.971623743', 'storeys': '2', 'door_width': '2.067899952', 'door_height': '2.619997525', 'door_local_x': '0.000000000', 'threshold_x': '2178.972759628', 'threshold_z': '1454.236143799', 'outward_x': '-0.080024954', 'outward_z': '-0.996792861'}
PROFILE=['Atelier des modèles de porches', 'Atelier des modèles de porches', 'bâtisseurs préparent petits cadres de bois', 'modeles_porches', 'maquette', 'effets', 'plans', '63503c', 'a48764', '8b6656', 'e9dfcf', '504033', 'pairedplinth:bridge:moulding']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
