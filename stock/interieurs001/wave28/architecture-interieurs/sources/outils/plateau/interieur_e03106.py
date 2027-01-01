"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03106'
SCENE='E03106'
ROW={'origin': 'E03106', 'entrance_id': '103106', 'model': 'Cite1', 'sx': '1.128333344', 'sy': '1.047437906', 'sz': '1.130172383', 'shell_width': '18.775466844', 'shell_depth': '11.572965204', 'ground_storey_height': '3.914275456', 'upper_storey_height': '3.257531888', 'storeys': '3', 'door_width': '2.550033357', 'door_height': '2.872074739', 'door_local_x': '0.000000000', 'threshold_x': '3830.817126312', 'threshold_z': '1967.302495117', 'outward_x': '-0.221718685', 'outward_z': '0.975110673'}
PROFILE=['Maison des ouvrages de galons', 'Maison des ouvrages de galons', 'occupants partagent textile et souvenirs', 'maison_des_ouvrages_de_galons', 'textile', 'effets', 'souvenirs', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:weavepanel:memorybox']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
