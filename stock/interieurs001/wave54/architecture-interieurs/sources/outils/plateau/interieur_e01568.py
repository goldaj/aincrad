"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01568'
SCENE='E01568'
ROW={'origin': 'E01568', 'entrance_id': '101568', 'model': 'Cite2', 'sx': '0.715555561', 'sy': '1.039252877', 'sz': '0.918965526', 'shell_width': '11.906844541', 'shell_depth': '9.410206989', 'ground_storey_height': '4.189228348', 'upper_storey_height': '3.232076448', 'storeys': '2', 'door_width': '1.617155569', 'door_height': '2.849631389', 'door_local_x': '0.000000000', 'threshold_x': '1597.354510498', 'threshold_z': '1663.112487793', 'outward_x': '-0.438998520', 'outward_z': '-0.898487785'}
PROFILE=['Foyer des préparateurs de pains de fête', 'Foyer des préparateurs de pains de fête', 'occupants partagent formes et lettres', 'foyer_des_préparateurs_de_pains_de_fête', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:breadboard:ledgeropen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
