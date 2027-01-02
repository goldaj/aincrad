"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02551'
SCENE='E02551'
ROW={'origin': 'E02551', 'entrance_id': '102551', 'model': 'Cite3', 'sx': '0.765555582', 'sy': '0.961236835', 'sz': '0.987931044', 'shell_width': '12.738844892', 'shell_depth': '10.116413888', 'ground_storey_height': '3.451801473', 'upper_storey_height': '2.989446555', 'storeys': '3', 'door_width': '1.730155616', 'door_height': '2.635711400', 'door_local_x': '0.000000000', 'threshold_x': '3272.865254211', 'threshold_z': '1851.450250244', 'outward_x': '-0.255951947', 'outward_z': '-0.966689506'}
PROFILE=['Atelier des chandeliers à mesures de hauteur', 'Atelier des chandeliers à mesures de hauteur', 'occupants partagent formes et graphique', 'atelier_des_chandeliers_à_mesures_de_hauteur', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:candlestand:measure']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
