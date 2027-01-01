"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04923'
SCENE='E04923'
ROW={'origin': 'E04923', 'entrance_id': '104923', 'model': 'Cite0', 'sx': '0.884999990', 'sy': '1.096189022', 'sz': '0.864655154', 'shell_width': '14.726399832', 'shell_depth': '8.854068779', 'ground_storey_height': '4.197307765', 'upper_storey_height': '3.409147859', 'storeys': '2', 'door_width': '2.000099977', 'door_height': '3.005750299', 'door_local_x': '0.000000000', 'threshold_x': '5052.337986069', 'threshold_z': '2299.174913025', 'outward_x': '0.191494252', 'outward_z': '-0.981493735'}
PROFILE=['Maison des nettoyeurs de coffres de fête de printemps', 'Maison des nettoyeurs de coffres de fête de printemps', 'occupants partagent formes et herbier', 'maison_des_nettoyeurs_de_coffres_de_fête_de_printemps', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:duster:planter']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
