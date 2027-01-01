"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17_1 import construire as build,lancer
CLE='e02333'
SCENE='E02333'
ROW={'origin': 'E02333', 'entrance_id': '102333', 'model': 'Cite11', 'sx': '0.721111139', 'sy': '1.043621540', 'sz': '1.195689673', 'shell_width': '11.999289348', 'shell_depth': '12.243862251', 'ground_storey_height': '3.747644950', 'upper_storey_height': '3.245662990', 'storeys': '3', 'door_width': '1.629711173', 'door_height': '2.861610263', 'door_local_x': '0.000000000', 'threshold_x': '1593.636887512', 'threshold_z': '1821.710804443', 'outward_x': '0.455234126', 'outward_z': '0.890371771'}
PROFILE=['Cercle des motifs floraux domestiques', 'Cercle des motifs floraux domestiques', 'foyer compose feuilles et petits échantillons', 'motifs_floraux_domestiques', 'herbier', 'effets', 'graphique', '63503c', 'a48764', '6d795e', 'e9dfcf', '504033', 'framed:herbariumopen:tilemodel']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
