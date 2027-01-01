"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03661'
SCENE='E03661'
ROW={'origin': 'E03661', 'entrance_id': '103661', 'model': 'Cite3', 'sx': '0.973888897', 'sy': '0.984544516', 'sz': '1.234482752', 'shell_width': '16.205511241', 'shell_depth': '12.641103377', 'ground_storey_height': '3.535499356', 'upper_storey_height': '3.061933444', 'storeys': '3', 'door_width': '2.200988907', 'door_height': '2.699621062', 'door_local_x': '0.000000000', 'threshold_x': '1945.297425842', 'threshold_z': '2076.989718628', 'outward_x': '-0.441819035', 'outward_z': '-0.897104197'}
PROFILE=['Maison des gardes de tissus de cérémonie', 'Maison des gardes de tissus de cérémonie', 'occupants partagent formes et lettres', 'maison_des_gardes_de_tissus_de_cérémonie', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:loom:duster']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
