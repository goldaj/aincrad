"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e01451'
SCENE='E01451'
ROW={'origin': 'E01451', 'entrance_id': '101451', 'model': 'Cite10', 'sx': '1.232222228', 'sy': '1.020934701', 'sz': '1.076724081', 'shell_width': '20.504177876', 'shell_depth': '11.025654592', 'ground_storey_height': '4.115387780', 'upper_storey_height': '3.175106920', 'storeys': '2', 'door_width': '2.784822236', 'door_height': '2.799402950', 'door_local_x': '0.000000000', 'threshold_x': '2334.884241867', 'threshold_z': '1637.503642578', 'outward_x': '-0.077241071', 'outward_z': '-0.997012446'}
PROFILE=['Cercle des lecteurs de contes de rue', 'Contes de rue', 'amis qui lisent et mettent en scène histoires originales', 'contes_rue', 'volumes', 'bancs', 'masques', '4c6a44', '77c973', '576282', 'afdeb3', '755857', 'theatre']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
