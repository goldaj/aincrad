"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e01727'
SCENE='E01727'
ROW={'origin': 'E01727', 'entrance_id': '101727', 'model': 'Cite2', 'sx': '1.191666659', 'sy': '0.957930803', 'sz': '1.081034448', 'shell_width': '19.829333198', 'shell_depth': '11.069792750', 'ground_storey_height': '3.861419068', 'upper_storey_height': '2.979164798', 'storeys': '2', 'door_width': '2.693166648', 'door_height': '2.626646263', 'door_local_x': '0.000000000', 'threshold_x': '3999.813967590', 'threshold_z': '1692.640732727', 'outward_x': '0.548147242', 'outward_z': '-0.836381851'}
PROFILE=["Maison des amateurs d'objets de pierre", 'Objets de pierre', 'collectionneurs de petits objets façonnés', 'pierres_arbores', 'pierres', 'réserve', 'boites', '61574e', 'af9c7d', '6a8382', 'e8ddcb', '875f51', 'galerie']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
