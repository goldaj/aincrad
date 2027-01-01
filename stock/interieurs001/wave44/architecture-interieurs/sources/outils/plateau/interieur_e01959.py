"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01959'
SCENE='E01959'
ROW={'origin': 'E01959', 'entrance_id': '101959', 'model': 'Cite10', 'sx': '0.762222200', 'sy': '1.022933722', 'sz': '1.074137972', 'shell_width': '12.683377415', 'shell_depth': '10.999172835', 'ground_storey_height': '4.123445832', 'upper_storey_height': '3.181323874', 'storeys': '2', 'door_width': '1.722622173', 'door_height': '2.804884264', 'door_local_x': '0.000000000', 'threshold_x': '4326.028245392', 'threshold_z': '1741.724647827', 'outward_x': '0.357879105', 'outward_z': '-0.933767930'}
PROFILE=["Maison des herbiers d'intérieur", "Maison des herbiers d'intérieur", 'occupants partagent herbier et formes', "maison_des_herbiers_d'intérieur", 'herbier', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:herbariumopen:duster']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
