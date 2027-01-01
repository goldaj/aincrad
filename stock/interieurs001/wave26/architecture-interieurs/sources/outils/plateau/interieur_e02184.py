"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02184'
SCENE='E02184'
ROW={'origin': 'E02184', 'entrance_id': '102184', 'model': 'Cite3', 'sx': '1.145000033', 'sy': '1.009540915', 'sz': '0.906896564', 'shell_width': '19.052800542', 'shell_depth': '9.286620817', 'ground_storey_height': '3.625261428', 'upper_storey_height': '3.139672247', 'storeys': '3', 'door_width': '2.587700074', 'door_height': '2.768161190', 'door_local_x': '0.000000000', 'threshold_x': '3251.231034622', 'threshold_z': '1783.956168823', 'outward_x': '-0.251731543', 'outward_z': '-0.967797102'}
PROFILE=['Maison des lettres des amis de lecture', 'Maison des lettres des amis de lecture', 'occupants partagent lettres et volumes', 'lettres_des_amis_de_lecture', 'lettres', 'effets', 'volumes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:writingcase:ledgeropen']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
