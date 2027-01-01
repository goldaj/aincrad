"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03599'
SCENE='E03599'
ROW={'origin': 'E03599', 'entrance_id': '103599', 'model': 'Cite6', 'sx': '0.738333325', 'sy': '0.999614775', 'sz': '1.068103450', 'shell_width': '12.285866521', 'shell_depth': '10.937379330', 'ground_storey_height': '4.029447159', 'upper_storey_height': '3.108801951', 'storeys': '2', 'door_width': '1.668633314', 'door_height': '2.740943714', 'door_local_x': '0.000000000', 'threshold_x': '4003.594237518', 'threshold_z': '2071.804138184', 'outward_x': '-0.264378060', 'outward_z': '0.964419121'}
PROFILE=['Salle des petites passerelles', 'Salle des petites passerelles', 'occupants partagent maquette et plans', 'salle_des_petites_passerelles', 'maquette', 'effets', 'plans', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:bridge:scale']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
