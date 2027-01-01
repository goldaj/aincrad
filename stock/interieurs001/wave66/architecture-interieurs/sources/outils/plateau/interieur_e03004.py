"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03004'
SCENE='E03004'
ROW={'origin': 'E03004', 'entrance_id': '103004', 'model': 'Cite0', 'sx': '0.918888926', 'sy': '1.012696147', 'sz': '1.262068949', 'shell_width': '15.290311732', 'shell_depth': '12.923586037', 'ground_storey_height': '3.877613547', 'upper_storey_height': '3.149485017', 'storeys': '2', 'door_width': '2.076688973', 'door_height': '2.776812835', 'door_local_x': '0.000000000', 'threshold_x': '3162.816242065', 'threshold_z': '1946.656349487', 'outward_x': '-0.590183064', 'outward_z': '0.807269442'}
PROFILE=['Maison des mains de soin des textiles', 'Maison des mains de soin des textiles', 'occupants partagent formes et lettres', 'maison_des_mains_de_soin_des_textiles', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:duster:shuttle']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
