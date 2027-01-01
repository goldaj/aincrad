"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01490'
SCENE='E01490'
ROW={'origin': 'E01490', 'entrance_id': '101490', 'model': 'Cite9', 'sx': '0.834444452', 'sy': '1.099508166', 'sz': '1.012931049', 'shell_width': '13.885155683', 'shell_depth': '10.372413946', 'ground_storey_height': '4.108862018', 'upper_storey_height': '3.419470397', 'storeys': '3', 'door_width': '1.885844462', 'door_height': '3.014851392', 'door_local_x': '0.000000000', 'threshold_x': '1851.104496460', 'threshold_z': '1646.949912720', 'outward_x': '-0.500453375', 'outward_z': '-0.865763489'}
PROFILE=['Atelier des motifs de carreaux', 'Atelier des motifs de carreaux', 'artisans trient motifs non canoniques', 'motifs_carreaux', 'formes', 'effets', 'graphique', '63503c', 'a48764', '8a815f', 'e5dcc9', '504033', 'framed:tilemodel:moulding']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
