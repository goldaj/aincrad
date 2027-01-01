"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00618'
SCENE='E00618'
ROW={'origin': 'E00618', 'entrance_id': '100618', 'model': 'Cite5', 'sx': '0.748888893', 'sy': '1.028018832', 'sz': '1.018965498', 'shell_width': '12.461511181', 'shell_depth': '10.434206696', 'ground_storey_height': '3.841706376', 'upper_storey_height': '3.197138568', 'storeys': '3', 'door_width': '1.692488898', 'door_height': '2.818827638', 'door_local_x': '0.000000000', 'threshold_x': '3887.558159485', 'threshold_z': '1432.096751709', 'outward_x': '-0.611803197', 'outward_z': '0.791010017'}
PROFILE=['Atelier des modèles de porches civils', 'Atelier des modèles de porches civils', 'menuisiers préparent modèles civils non canoniques', 'porches_civils', 'maquette', 'effets', 'plans', '735741', 'b18b5f', '87697e', 'e9dfcf', '59422f', 'chestdesk:modelarch:measure']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
