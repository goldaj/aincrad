"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_layout_top_v2 import construire as build,lancer
CLE='e04532'
SCENE='E04532'
ROW={'origin': 'E04532', 'entrance_id': '104532', 'model': 'Cite1', 'sx': '0.728333353', 'sy': '1.065443516', 'sz': '0.890517248', 'shell_width': '12.119466988', 'shell_depth': '9.118896625', 'ground_storey_height': '3.981562418', 'upper_storey_height': '3.313529334', 'storeys': '3', 'door_width': '1.646033377', 'door_height': '2.921446120', 'door_local_x': '0.000000000', 'threshold_x': '3784.189903793', 'threshold_z': '2235.469240723', 'outward_x': '0.217121131', 'outward_z': '-0.976144669'}
PROFILE=['Maison des collections de motifs de façade', 'Motifs de façade', 'voisins qui comparent les formes de bâtis', 'facades_reliques', 'maquette', 'réserve', 'pierres', '72634d', 'bcab85', '647780', 'e7dcc6', '906a58', 'cabinet']
INDEX=27
VARIANT="wave3"
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,VARIANT,2)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
