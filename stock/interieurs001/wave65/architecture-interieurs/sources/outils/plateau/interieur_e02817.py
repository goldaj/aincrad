"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02817'
SCENE='E02817'
ROW={'origin': 'E02817', 'entrance_id': '102817', 'model': 'Cite8', 'sx': '0.736111116', 'sy': '0.974725425', 'sz': '0.982758621', 'shell_width': '12.248888965', 'shell_depth': '10.063448284', 'ground_storey_height': '3.732223653', 'upper_storey_height': '3.031396073', 'storeys': '2', 'door_width': '1.663611121', 'door_height': '2.672697116', 'door_local_x': '0.000000000', 'threshold_x': '2202.169432068', 'threshold_z': '1901.050348816', 'outward_x': '0.502718234', 'outward_z': '-0.864450332'}
PROFILE=['Foyer des fabricants de paniers de marché aux graines de fleurs bleues', 'Foyer des fabricants de paniers de marché aux graines de fleurs bleues', 'occupants partagent formes et herbier', 'foyer_des_fabricants_de_paniers_de_marché_aux_graines_de_fleurs_bleues', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:braidframe:seedbox']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
