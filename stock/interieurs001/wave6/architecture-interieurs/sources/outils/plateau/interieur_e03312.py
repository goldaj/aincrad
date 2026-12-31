"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e03312'
SCENE='E03312'
ROW={'origin': 'E03312', 'entrance_id': '103312', 'model': 'Cite7', 'sx': '0.733333350', 'sy': '1.042954803', 'sz': '0.909482738', 'shell_width': '12.202666942', 'shell_depth': '9.313103234', 'ground_storey_height': '3.745250696', 'upper_storey_height': '3.243589436', 'storeys': '3', 'door_width': '1.657333371', 'door_height': '2.859782068', 'door_local_x': '0.000000000', 'threshold_x': '4035.334200516', 'threshold_z': '1997.391152039', 'outward_x': '0.273623494', 'outward_z': '-0.961836880'}
PROFILE=['Le cercle des étuis décoratifs', 'Étuis décoratifs', 'amateurs de coffrets et étuis inertes', 'etuis_cercle', 'etuis', 'rangement', 'boites', '3e3e61', '7d6ec2', '8e5f60', 'bdafde', '57755f', 'atelier']
INDEX=18
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
