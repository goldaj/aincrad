"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0339'
SCENE='L0339'
ROW={'origin': 'L0339', 'entrance_id': '300339', 'model': 'Logette1', 'sx': '1.296432792', 'sy': '0.945200026', 'sz': '1.232989253', 'shell_width': '12.093125080', 'shell_depth': '7.772764248', 'ground_storey_height': '3.827114905', 'upper_storey_height': '3.129557286', 'storeys': '2', 'door_width': '2.393214933', 'door_height': '2.719340475', 'door_local_x': '-3.898373404', 'threshold_x': '2411.898804767', 'threshold_z': '4176.313726749', 'outward_x': '0.458028730', 'outward_z': '-0.888937389'}
PROFILE=['Foyer de la gardienne de paniers', 'Gardienne de paniers', 'voisinage qui met en commun les paniers de marché', 'basketshare', 'cordes', 'paniers', 'fruits', '604349', 'ad6c6f', '649184', 'e3b6b6', '545975', 'vie']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
