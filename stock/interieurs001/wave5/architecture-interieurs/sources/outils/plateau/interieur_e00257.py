"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e00257'
SCENE='E00257'
ROW={'origin': 'E00257', 'entrance_id': '100257', 'model': 'Cite6', 'sx': '1.417777774', 'sy': '1.036545277', 'sz': '1.122413805', 'shell_width': '23.591822163', 'shell_depth': '11.493517363', 'ground_storey_height': '4.178314010', 'upper_storey_height': '3.223655810', 'storeys': '2', 'door_width': '3.204177770', 'door_height': '2.842207149', 'door_local_x': '0.000000000', 'threshold_x': '2499.077300720', 'threshold_z': '1318.521557922', 'outward_x': '-0.557310442', 'outward_z': '0.830304204'}
PROFILE=["Maison d'entraide des nouveaux arrivants", 'Entraide des arrivants', "guilde civile d'accueil et de dépose des effets", 'accueil_guichet', 'sacs', 'bancs', 'registre', '644a38', 'ba9e72', '59785c', 'e6d9bb', '946d52', 'axes']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
