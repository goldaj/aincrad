"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e01094'
SCENE='E01094'
ROW={'origin': 'E01094', 'entrance_id': '101094', 'model': 'Cite10', 'sx': '1.178888901', 'sy': '1.139413476', 'sz': '0.876724117', 'shell_width': '19.616711319', 'shell_depth': '8.977654954', 'ground_storey_height': '4.592975722', 'upper_storey_height': '3.543575910', 'storeys': '2', 'door_width': '2.664288917', 'door_height': '3.124271751', 'door_local_x': '0.000000000', 'threshold_x': '2271.478122988', 'threshold_z': '1560.426326904', 'outward_x': '0.032980739', 'outward_z': '0.999455987'}
PROFILE=['Maison des apprentis cartographes', 'Apprentis cartographes', 'apprentis au relevé des rues', 'dessin', 'graphique', 'plans', 'regles', '54614d', 'c29a68', '55444a', 'dfd8bd', '8f805a', 'atelier']
INDEX=5
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
