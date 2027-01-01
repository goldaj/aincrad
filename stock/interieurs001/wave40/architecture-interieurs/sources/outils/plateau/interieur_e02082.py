"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02082'
SCENE='E02082'
ROW={'origin': 'E02082', 'entrance_id': '102082', 'model': 'Cite7', 'sx': '0.872222222', 'sy': '1.011619806', 'sz': '1.200862085', 'shell_width': '14.513777772', 'shell_depth': '12.296827748', 'ground_storey_height': '3.632726724', 'upper_storey_height': '3.146137598', 'storeys': '3', 'door_width': '1.971222221', 'door_height': '2.773861509', 'door_local_x': '0.000000000', 'threshold_x': '2734.330455933', 'threshold_z': '1775.013111877', 'outward_x': '0.644123646', 'outward_z': '0.764921388'}
PROFILE=['Maison des essayeurs de poids', 'Maison des essayeurs de poids', 'occupants partagent formes et lettres', 'maison_des_essayeurs_de_poids', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:scale:ledgeropen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
