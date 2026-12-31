"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e03930'
SCENE='E03930'
ROW={'origin': 'E03930', 'entrance_id': '103930', 'model': 'Rue6', 'sx': '1.183888916', 'sy': '1.030141115', 'sz': '1.250862074', 'shell_width': '19.699911554', 'shell_depth': '12.808827637', 'ground_storey_height': '3.855818194', 'upper_storey_height': '3.203738868', 'storeys': '3', 'door_width': '2.553648391', 'door_height': '2.749446636', 'door_local_x': '0.000000000', 'threshold_x': '4053.760479889', 'threshold_z': '2144.090989380', 'outward_x': '-0.318463012', 'outward_z': '0.947935288'}
PROFILE=['Cabinet du cuivre aux petites clés', 'Petites clés', 'artisan de clés et ornements inertes', 'clefs_raccords', 'cles', 'réserve', 'etuis', '514b42', 'b39b6e', '627f89', 'e1d4b8', '92674c', 'atelier']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
