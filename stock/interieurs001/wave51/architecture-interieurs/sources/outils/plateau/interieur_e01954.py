"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01954'
SCENE='E01954'
ROW={'origin': 'E01954', 'entrance_id': '101954', 'model': 'Cite11', 'sx': '0.825555569', 'sy': '1.115927935', 'sz': '1.129310306', 'shell_width': '13.737244664', 'shell_depth': '11.564137529', 'ground_storey_height': '4.007297213', 'upper_storey_height': '3.470535877', 'storeys': '3', 'door_width': '1.865755585', 'door_height': '3.059874397', 'door_local_x': '0.000000000', 'threshold_x': '1810.659253540', 'threshold_z': '1751.069535522', 'outward_x': '0.437429693', 'outward_z': '0.899252614'}
PROFILE=['Salle des essais de poids en bois', 'Salle des essais de poids en bois', 'occupants partagent formes et graphique', 'salle_des_essais_de_poids_en_bois', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:scale:top']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
