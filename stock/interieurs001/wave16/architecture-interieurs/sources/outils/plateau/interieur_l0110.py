"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0110'
SCENE='L0110'
ROW={'origin': 'L0110', 'entrance_id': '300110', 'model': 'Logette0', 'sx': '1.370414196', 'sy': '1.047899961', 'sz': '1.264783404', 'shell_width': '12.783223624', 'shell_depth': '7.973194579', 'ground_storey_height': '4.242946944', 'upper_storey_height': '3.469596772', 'storeys': '3', 'door_width': '2.529784607', 'door_height': '3.014808189', 'door_local_x': '0.000000000', 'threshold_x': '3522.390896516', 'threshold_z': '4301.040303198', 'outward_x': '-0.227501035', 'outward_z': '-0.973777839'}
PROFILE=['Logette des mesures du jardin', 'Logette des mesures du jardin', 'amateur compare petites semences et bacs', 'garden_measure', 'herbier', 'effets', 'pots', '6a5546', 'ac9674', '6d795e', 'ded9ca', '554437', 'pairedplinth:seedbox:planter']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
