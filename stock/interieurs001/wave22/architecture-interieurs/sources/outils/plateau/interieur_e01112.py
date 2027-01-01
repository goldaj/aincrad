"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e01112'
SCENE='E01112'
ROW={'origin': 'E01112', 'entrance_id': '101112', 'model': 'Cite9', 'sx': '1.172222209', 'sy': '1.032576561', 'sz': '0.888793114', 'shell_width': '19.505777552', 'shell_depth': '9.101241490', 'ground_storey_height': '3.858738608', 'upper_storey_height': '3.211313105', 'storeys': '3', 'door_width': '2.649222192', 'door_height': '2.831324930', 'door_local_x': '0.000000000', 'threshold_x': '2219.321018753', 'threshold_z': '1565.081976929', 'outward_x': '0.061745355', 'outward_z': '0.998091935'}
PROFILE=['Cercle des échantillons de façade', 'Cercle des échantillons de façade', 'apprentis préparent petits motifs de bois et pierre', 'echantillons_facade', 'maquette', 'effets', 'formes', '735741', 'b18b5f', '9a7567', 'ded9ca', '59422f', 'steppedbench:tilemodel:modelarch']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
