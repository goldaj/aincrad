"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e04277'
SCENE='E04277'
ROW={'origin': 'E04277', 'entrance_id': '104277', 'model': 'Cite10', 'sx': '1.243333289', 'sy': '1.011103988', 'sz': '1.194827626', 'shell_width': '20.689065937', 'shell_depth': '12.235034889', 'ground_storey_height': '4.075760174', 'upper_storey_height': '3.144533402', 'storeys': '2', 'door_width': '2.809933234', 'door_height': '2.772447134', 'door_local_x': '0.000000000', 'threshold_x': '1754.984909668', 'threshold_z': '2191.522539063', 'outward_x': '-0.288530507', 'outward_z': '-0.957470703'}
PROFILE=['Foyer des visiteurs des marchés', 'Visiteurs des marchés', 'famille qui conserve paniers et cadeaux', 'paniers_bancs', 'fruits', 'coffres', 'sacs', '73573c', 'c5a57a', '7e885d', 'e9dbc0', '9b6b52', 'axes']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
