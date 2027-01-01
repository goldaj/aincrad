"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03899'
SCENE='E03899'
ROW={'origin': 'E03899', 'entrance_id': '103899', 'model': 'Cite5', 'sx': '0.969444458', 'sy': '0.986495435', 'sz': '0.978448259', 'shell_width': '16.131555781', 'shell_depth': '10.019310177', 'ground_storey_height': '3.686533441', 'upper_storey_height': '3.068000804', 'storeys': '3', 'door_width': '2.190944475', 'door_height': '2.704970483', 'door_local_x': '0.000000000', 'threshold_x': '798.950086365', 'threshold_z': '2126.365849609', 'outward_x': '-0.558903490', 'outward_z': '-0.829232711'}
PROFILE=['Maison des nettoyeurs de dépôts', 'Maison des nettoyeurs de dépôts', 'occupants partagent formes et lettres', 'maison_des_nettoyeurs_de_dépôts', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:duster:writingcase']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
