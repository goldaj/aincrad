"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03921'
SCENE='E03921'
ROW={'origin': 'E03921', 'entrance_id': '103921', 'model': 'Cite10', 'sx': '1.304444466', 'sy': '0.947959363', 'sz': '1.150862100', 'shell_width': '21.705955909', 'shell_depth': '11.784827900', 'ground_storey_height': '3.821224194', 'upper_storey_height': '2.948153620', 'storeys': '2', 'door_width': '2.948044492', 'door_height': '2.599304575', 'door_local_x': '0.000000000', 'threshold_x': '1405.247927704', 'threshold_z': '2130.466796875', 'outward_x': '0.395064524', 'outward_z': '-0.918653374'}
PROFILE=['Cercle des plans de petites arcades', 'Cercle des plans de petites arcades', 'occupants partagent maquette et plans', 'plans_de_petites_arcades', 'maquette', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:modelarch:routeboard']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
