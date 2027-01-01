"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01459'
SCENE='E01459'
ROW={'origin': 'E01459', 'entrance_id': '101459', 'model': 'Cite4', 'sx': '1.135555581', 'sy': '1.048734188', 'sz': '1.193103433', 'shell_width': '18.895644871', 'shell_depth': '12.217379154', 'ground_storey_height': '4.015603206', 'upper_storey_height': '3.261563325', 'storeys': '2', 'door_width': '2.566355613', 'door_height': '2.875629144', 'door_local_x': '0.000000000', 'threshold_x': '3820.485922852', 'threshold_z': '1649.851193848', 'outward_x': '-0.632570165', 'outward_z': '0.774503058'}
PROFILE=['Salle des toupies peintes', 'Salle des toupies peintes', 'occupants partagent jetons et graphique', 'salle_des_toupies_peintes', 'jetons', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:top:pigmenttray']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
