"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02229'
SCENE='E02229'
ROW={'origin': 'E02229', 'entrance_id': '102229', 'model': 'Cite8', 'sx': '1.256666682', 'sy': '1.074574590', 'sz': '1.223275862', 'shell_width': '20.910933595', 'shell_depth': '12.526344830', 'ground_storey_height': '4.114546104', 'upper_storey_height': '3.341926974', 'storeys': '2', 'door_width': '2.840066702', 'door_height': '2.946483525', 'door_local_x': '0.000000000', 'threshold_x': '1231.290779114', 'threshold_z': '1801.125578918', 'outward_x': '-0.689619550', 'outward_z': '0.724171856'}
PROFILE=['Atelier des mesures de niches', 'Atelier des mesures de niches', 'occupants partagent formes et graphique', 'atelier_des_mesures_de_niches', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:measure:moulding']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
