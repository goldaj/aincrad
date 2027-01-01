"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00709'
SCENE='E00709'
ROW={'origin': 'E00709', 'entrance_id': '100709', 'model': 'Cite0', 'sx': '0.789444454', 'sy': '0.930909276', 'sz': '1.153448289', 'shell_width': '13.136355713', 'shell_depth': '11.811310476', 'ground_storey_height': '3.564451618', 'upper_storey_height': '2.895127848', 'storeys': '2', 'door_width': '1.784144466', 'door_height': '2.552553235', 'door_local_x': '0.000000000', 'threshold_x': '1749.510423279', 'threshold_z': '1450.755607910', 'outward_x': '-0.590887317', 'outward_z': '-0.806754101'}
PROFILE=['Cercle des joueurs de marques', 'Cercle des joueurs de marques', 'occupants partagent jetons et graphique', 'cercle_des_joueurs_de_marques', 'jetons', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:gameboard:tilemodel']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
