"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03726'
SCENE='E03726'
ROW={'origin': 'E03726', 'entrance_id': '103726', 'model': 'Cite9', 'sx': '1.368333303', 'sy': '1.088745356', 'sz': '0.967241354', 'shell_width': '22.769066157', 'shell_depth': '9.904551467', 'ground_storey_height': '4.068641394', 'upper_storey_height': '3.385998056', 'storeys': '3', 'door_width': '3.092433264', 'door_height': '2.985339765', 'door_local_x': '0.000000000', 'threshold_x': '962.978562927', 'threshold_z': '2093.102563171', 'outward_x': '-0.561650268', 'outward_z': '-0.827374750'}
PROFILE=['Maison des grains à distribuer', 'Maison des grains à distribuer', 'occupants partagent herbier et lettres', 'maison_des_grains_à_distribuer', 'herbier', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:seedbox:ledgeropen']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
