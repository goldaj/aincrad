"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03173'
SCENE='E03173'
ROW={'origin': 'E03173', 'entrance_id': '103173', 'model': 'Cite4', 'sx': '1.239444402', 'sy': '1.039048791', 'sz': '0.980172432', 'shell_width': '20.624354853', 'shell_depth': '10.036965699', 'ground_storey_height': '3.978517820', 'upper_storey_height': '3.231441740', 'storeys': '2', 'door_width': '2.801144349', 'door_height': '2.849071785', 'door_local_x': '0.000000000', 'threshold_x': '3882.474317169', 'threshold_z': '1981.511364746', 'outward_x': '-0.315980247', 'outward_z': '0.948765769'}
PROFILE=['Atelier des bordures de panier', 'Atelier des bordures de panier', 'occupants partagent formes et graphique', 'atelier_des_bordures_de_panier', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:braidframe:comb']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
