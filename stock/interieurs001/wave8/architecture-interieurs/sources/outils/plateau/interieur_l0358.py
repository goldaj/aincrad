"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0358'
SCENE='L0358'
ROW={'origin': 'L0358', 'entrance_id': '300358', 'model': 'Logette1', 'sx': '1.227983326', 'sy': '0.979600012', 'sz': '1.288270959', 'shell_width': '11.454628462', 'shell_depth': '8.121260126', 'ground_storey_height': '3.966400450', 'upper_storey_height': '3.243455641', 'storeys': '2', 'door_width': '2.266857219', 'door_height': '2.818309235', 'door_local_x': '-3.692545860', 'threshold_x': '2286.430588670', 'threshold_z': '3281.511688741', 'outward_x': '-0.970295831', 'outward_z': '-0.241921477'}
PROFILE=['Logette des petites boîtes à pièces', 'Boîtes à pièces', 'artisan de boîtes décoratives de rangement', 'boites_pieces', 'boites', 'coffres', 'jetons', '68426a', 'c775c3', '9a9c6a', 'e3b6db', '577175', 'atelier']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
