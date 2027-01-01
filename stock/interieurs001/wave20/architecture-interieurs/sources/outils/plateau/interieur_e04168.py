"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e04168'
SCENE='E04168'
ROW={'origin': 'E04168', 'entrance_id': '104168', 'model': 'Cite10', 'sx': '0.701666646', 'sy': '1.016448617', 'sz': '0.975000007', 'shell_width': '11.675732986', 'shell_depth': '9.984000076', 'ground_storey_height': '4.097304375', 'upper_storey_height': '3.161155199', 'storeys': '2', 'door_width': '1.585766620', 'door_height': '2.787102108', 'door_local_x': '0.000000000', 'threshold_x': '1686.837962494', 'threshold_z': '2183.505390320', 'outward_x': '0.366176417', 'outward_z': '0.930545448'}
PROFILE=['Maison des repas des voyageurs', 'Maison des repas des voyageurs', 'foyer prépare repas et réserve de vaisselle', 'repas_voyageurs', 'pain', 'effets', 'tasses', '6a5546', 'ac9674', '6d795e', 'e8e0d2', '554437', 'counter:breadboard:bottle']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
