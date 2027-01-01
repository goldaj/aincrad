"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01052'
SCENE='E01052'
ROW={'origin': 'E01052', 'entrance_id': '101052', 'model': 'Cite4', 'sx': '1.241666627', 'sy': '0.978292048', 'sz': '0.986206879', 'shell_width': '20.661332678', 'shell_depth': '10.098758445', 'ground_storey_height': '3.745880252', 'upper_storey_height': '3.042488269', 'storeys': '2', 'door_width': '2.806166578', 'door_height': '2.682476796', 'door_local_x': '0.000000000', 'threshold_x': '2672.992463837', 'threshold_z': '1542.019429932', 'outward_x': '-0.429250424', 'outward_z': '-0.903185515'}
PROFILE=['Bureau des parcours des cours de jardin', 'Bureau des parcours des cours de jardin', 'occupants partagent carte et herbier', 'bureau_des_parcours_des_cours_de_jardin', 'carte', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:routeboard:planter']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
