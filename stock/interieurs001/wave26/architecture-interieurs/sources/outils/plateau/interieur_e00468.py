"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00468'
SCENE='E00468'
ROW={'origin': 'E00468', 'entrance_id': '100468', 'model': 'Cite1', 'sx': '0.968333318', 'sy': '1.059275627', 'sz': '0.880172415', 'shell_width': '16.113066412', 'shell_depth': '9.012965529', 'ground_storey_height': '3.958513019', 'upper_storey_height': '3.294347200', 'storeys': '3', 'door_width': '2.188433299', 'door_height': '2.904533770', 'door_local_x': '0.000000000', 'threshold_x': '3051.915473633', 'threshold_z': '1379.528799133', 'outward_x': '-0.615661495', 'outward_z': '-0.788010739'}
PROFILE=['Atelier des gardiens des registres du quartier', 'Atelier des gardiens des registres du quartier', 'occupants partagent volumes et lettres', 'gardiens_des_registres_du_quartier', 'volumes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:ledgeropen:writingcase']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
