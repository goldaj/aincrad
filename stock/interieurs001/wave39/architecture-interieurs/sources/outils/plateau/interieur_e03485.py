"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03485'
SCENE='E03485'
ROW={'origin': 'E03485', 'entrance_id': '103485', 'model': 'Cite9', 'sx': '1.351111068', 'sy': '1.065806985', 'sz': '1.000862032', 'shell_width': '22.482488174', 'shell_depth': '10.248827203', 'ground_storey_height': '3.982920703', 'upper_storey_height': '3.314659723', 'storeys': '3', 'door_width': '3.053511014', 'door_height': '2.922442753', 'door_local_x': '0.000000000', 'threshold_x': '1877.660693054', 'threshold_z': '2034.230139160', 'outward_x': '0.622651241', 'outward_z': '-0.782499477'}
PROFILE=['Maison des semences de rue', 'Maison des semences de rue', 'occupants partagent herbier et carte', 'maison_des_semences_de_rue', 'herbier', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:seedbox:routeboard']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
