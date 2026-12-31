"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e02518'
SCENE='E02518'
ROW={'origin': 'E02518', 'entrance_id': '102518', 'model': 'Cite3', 'sx': '1.185555555', 'sy': '1.110280156', 'sz': '1.150862085', 'shell_width': '19.727644434', 'shell_depth': '11.784827749', 'ground_storey_height': '3.987016041', 'upper_storey_height': '3.452971286', 'storeys': '3', 'door_width': '2.679355554', 'door_height': '3.044388188', 'door_local_x': '0.000000000', 'threshold_x': '3168.507021790', 'threshold_z': '1846.386760559', 'outward_x': '0.652891956', 'outward_z': '-0.757451050'}
PROFILE=['Salon de la correspondance', 'Correspondance', 'familles et lecteurs de lettres', 'ecritoire', 'lettres', 'sieges', 'plumes', '76604a', 'c9aa89', '63778a', 'e5d7b6', '695247', 'salon']
INDEX=9
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
