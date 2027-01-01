"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00979'
SCENE='E00979'
ROW={'origin': 'E00979', 'entrance_id': '100979', 'model': 'Cite10', 'sx': '1.023333344', 'sy': '1.007063270', 'sz': '1.220689685', 'shell_width': '17.028266849', 'shell_depth': '12.499862373', 'ground_storey_height': '4.059472040', 'upper_storey_height': '3.131966769', 'storeys': '2', 'door_width': '2.312733358', 'door_height': '2.761367485', 'door_local_x': '0.000000000', 'threshold_x': '3495.921547852', 'threshold_z': '1533.665515137', 'outward_x': '-0.562949186', 'outward_z': '0.826491509'}
PROFILE=['Atelier des cartes des petites cours', 'Atelier des cartes des petites cours', 'occupants partagent carte et graphique', 'cartes_des_petites_cours', 'carte', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:routeboard:slate']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
