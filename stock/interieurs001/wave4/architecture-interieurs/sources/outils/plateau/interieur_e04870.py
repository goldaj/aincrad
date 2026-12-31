"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e04870'
SCENE='E04870'
ROW={'origin': 'E04870', 'entrance_id': '104870', 'model': 'Rue2', 'sx': '0.807777771', 'sy': '0.998290837', 'sz': '1.044827587', 'shell_width': '13.441422110', 'shell_depth': '10.699034488', 'ground_storey_height': '3.815467578', 'upper_storey_height': '3.104684502', 'storeys': '2', 'door_width': '1.500851099', 'door_height': '2.664438243', 'door_local_x': '0.000000000', 'threshold_x': '1328.229442749', 'threshold_z': '2298.692816162', 'outward_x': '-0.359019620', 'outward_z': '0.933330013'}
PROFILE=['Draperie des petites nappes de table', 'Nappes de table', 'drapier de nappes et textiles domestiques', 'nappes_etales', 'textile', 'coffres', 'rouleaux', '6b4f48', 'ba9b77', '7a6288', 'e7d5c6', '688277', 'atelier']
INDEX=29
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
