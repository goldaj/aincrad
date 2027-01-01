"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03526'
SCENE='E03526'
ROW={'origin': 'E03526', 'entrance_id': '103526', 'model': 'Cite0', 'sx': '0.842777802', 'sy': '1.061942816', 'sz': '1.033620718', 'shell_width': '14.023822628', 'shell_depth': '10.584276154', 'ground_storey_height': '4.066179042', 'upper_storey_height': '3.302642157', 'storeys': '2', 'door_width': '1.904677833', 'door_height': '2.911847201', 'door_local_x': '0.000000000', 'threshold_x': '839.719341736', 'threshold_z': '2052.973151855', 'outward_x': '0.602651010', 'outward_z': '0.798004862'}
PROFILE=['Atelier des navettes à motif de tiges et fleurettes', 'Atelier des navettes à motif de tiges et fleurettes', 'occupants partagent formes et herbier', 'atelier_des_navettes_à_motif_de_tiges_et_fleurettes', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:shuttle:planter']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
