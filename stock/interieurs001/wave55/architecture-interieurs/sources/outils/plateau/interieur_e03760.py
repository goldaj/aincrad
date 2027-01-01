"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03760'
SCENE='E03760'
ROW={'origin': 'E03760', 'entrance_id': '103760', 'model': 'Cite3', 'sx': '1.256666698', 'sy': '1.047985077', 'sz': '0.905172421', 'shell_width': '20.910933846', 'shell_depth': '9.268965589', 'ground_storey_height': '3.763314411', 'upper_storey_height': '3.259233589', 'storeys': '3', 'door_width': '2.840066736', 'door_height': '2.873575081', 'door_local_x': '0.000000000', 'threshold_x': '3237.683978806', 'threshold_z': '2107.333088684', 'outward_x': '-0.236498995', 'outward_z': '0.971631733'}
PROFILE=['Maison des gardes de tissus de repas', 'Maison des gardes de tissus de repas', 'occupants partagent formes et lettres', 'maison_des_gardes_de_tissus_de_repas', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:loom:duster']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
