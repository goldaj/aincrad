"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03462'
SCENE='E03462'
ROW={'origin': 'E03462', 'entrance_id': '103462', 'model': 'Cite0', 'sx': '0.741111084', 'sy': '1.083150983', 'sz': '1.056034540', 'shell_width': '12.332088437', 'shell_depth': '10.813793688', 'ground_storey_height': '4.147385113', 'upper_storey_height': '3.368599557', 'storeys': '2', 'door_width': '1.674911050', 'door_height': '2.969999995', 'door_local_x': '0.000000000', 'threshold_x': '1064.177543259', 'threshold_z': '2040.266091309', 'outward_x': '-0.017103393', 'outward_z': '0.999853726'}
PROFILE=['Cabinet des pots de fleurs de modèle architectural', 'Cabinet des pots de fleurs de modèle architectural', 'occupants partagent herbier et formes', 'cabinet_des_pots_de_fleurs_de_modèle_architectural', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:planter:tilemodel']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
