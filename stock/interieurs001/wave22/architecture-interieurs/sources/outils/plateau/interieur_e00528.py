"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e00528'
SCENE='E00528'
ROW={'origin': 'E00528', 'entrance_id': '100528', 'model': 'Cite10', 'sx': '0.921111133', 'sy': '1.006085157', 'sz': '1.196551672', 'shell_width': '15.327289246', 'shell_depth': '12.252689123', 'ground_storey_height': '4.055529269', 'upper_storey_height': '3.128924839', 'storeys': '2', 'door_width': '2.081711160', 'door_height': '2.758685502', 'door_local_x': '0.000000000', 'threshold_x': '3327.538060455', 'threshold_z': '1396.619885254', 'outward_x': '0.386549989', 'outward_z': '-0.922268457'}
PROFILE=['Maison des lecteurs du matin', 'Maison des lecteurs du matin', 'couple lecteur garde livres et carnet près du repas', 'lecteurs_matin', 'volumes', 'effets', 'lettres', '6a5546', 'ac9674', '6f728a', 'e8e0d2', '554437', 'shelf:ledgeropen:bookrest']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
