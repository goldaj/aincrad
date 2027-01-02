"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03056'
SCENE='E03056'
ROW={'origin': 'E03056', 'entrance_id': '103056', 'model': 'Cite1', 'sx': '1.093333309', 'sy': '1.009448647', 'sz': '0.823275873', 'shell_width': '18.193066262', 'shell_depth': '8.430344935', 'ground_storey_height': '3.772309596', 'upper_storey_height': '3.139385294', 'storeys': '3', 'door_width': '2.470933278', 'door_height': '2.767908191', 'door_local_x': '0.000000000', 'threshold_x': '3711.070870667', 'threshold_z': '1955.878683472', 'outward_x': '-0.407852460', 'outward_z': '0.913047847'}
PROFILE=['Salle des outils de jardin et trames végétales', 'Salle des outils de jardin et trames végétales', 'occupants partagent herbier et formes', 'salle_des_outils_de_jardin_et_trames_végétales', 'herbier', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:rake:weavepanel']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
