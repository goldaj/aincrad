"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0379'
SCENE='L0379'
ROW={'origin': 'L0379', 'entrance_id': '300379', 'model': 'Logette0', 'sx': '1.242192887', 'sy': '1.059499979', 'sz': '1.242174438', 'shell_width': '11.587175253', 'shell_depth': '7.830667654', 'ground_storey_height': '4.289915415', 'upper_storey_height': '3.508004431', 'storeys': '3', 'door_width': '2.293088070', 'door_height': '3.048181440', 'door_local_x': '0.000000000', 'threshold_x': '3164.760542673', 'threshold_z': '2526.513691339', 'outward_x': '-0.622104418', 'outward_z': '0.782934284'}
PROFILE=['Atelier des petits cadres de récits', 'Cadres de récits', 'artisan de cadres de motifs figuratifs', 'cadres_recits', 'graphique', 'coffres', 'manuscrit', '6a424f', 'bf7185', '66855a', 'e3b6bc', '575c75', 'atelier']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
