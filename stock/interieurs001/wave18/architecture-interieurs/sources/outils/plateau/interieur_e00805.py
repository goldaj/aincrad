"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e00805'
SCENE='E00805'
ROW={'origin': 'E00805', 'entrance_id': '100805', 'model': 'Cite1', 'sx': '0.711666657', 'sy': '0.973119736', 'sz': '1.233620751', 'shell_width': '11.842133167', 'shell_depth': '12.632276490', 'ground_storey_height': '3.636548452', 'upper_storey_height': '3.026402378', 'storeys': '3', 'door_width': '1.608366644', 'door_height': '2.668294315', 'door_local_x': '0.000000000', 'threshold_x': '1959.713702393', 'threshold_z': '1477.832182007', 'outward_x': '0.486640370', 'outward_z': '-0.873602398'}
PROFILE=['Salle de jeu des jetons gravés', 'Salle de jeu des jetons gravés', 'familles jouent avec jetons de bois sans pari', 'jeu_jetons_graves', 'jetons', 'effets', 'pions', '594739', '9b826b', '65766c', 'e8e0d2', '44372c', 'pairedplinth:beadtray:top']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
