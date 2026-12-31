"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e03869'
SCENE='E03869'
ROW={'origin': 'E03869', 'entrance_id': '103869', 'model': 'Cite6', 'sx': '0.895555559', 'sy': '0.989207566', 'sz': '1.006034498', 'shell_width': '14.902044504', 'shell_depth': '10.301793258', 'ground_storey_height': '3.987495698', 'upper_storey_height': '3.076435530', 'storeys': '2', 'door_width': '2.023955564', 'door_height': '2.712407145', 'door_local_x': '0.000000000', 'threshold_x': '1426.752445221', 'threshold_z': '2130.731912537', 'outward_x': '-0.356737991', 'outward_z': '0.934204478'}
PROFILE=['Cercle des cartes et récits imaginaires', 'Cartes et récits imaginaires', 'amis qui illustrent itinéraires et contes fictifs', 'cartes_recits', 'plans', 'bancs', 'manuscrit', '63446a', 'c16ec2', '827957', 'deafd9', '577375', 'theatre']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
