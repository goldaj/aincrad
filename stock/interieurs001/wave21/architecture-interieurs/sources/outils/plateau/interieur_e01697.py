"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01697'
SCENE='E01697'
ROW={'origin': 'E01697', 'entrance_id': '101697', 'model': 'Cite10', 'sx': '1.427222220', 'sy': '1.023728967', 'sz': '0.959482750', 'shell_width': '23.748977746', 'shell_depth': '9.825103364', 'ground_storey_height': '4.126651465', 'upper_storey_height': '3.183797086', 'storeys': '2', 'door_width': '3.225522218', 'door_height': '2.807064827', 'door_local_x': '0.000000000', 'threshold_x': '1508.092098389', 'threshold_z': '1696.065121765', 'outward_x': '-0.681487607', 'outward_z': '0.731829653'}
PROFILE=['Cercle des cartes et récits', 'Cercle des cartes et récits', 'aventuriers partagent itinéraires imaginaires', 'cartes_recits', 'carte', 'effets', 'lettres', '735741', 'b18b5f', '6d795e', 'e9dfcf', '59422f', 'desk:routeboard:ledgeropen']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
