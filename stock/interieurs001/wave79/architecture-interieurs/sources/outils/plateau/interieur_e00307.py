"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00307'
SCENE='E00307'
ROW={'origin': 'E00307', 'entrance_id': '100307', 'model': 'Cite7', 'sx': '0.987777758', 'sy': '1.124022126', 'sz': '1.198275824', 'shell_width': '16.436621894', 'shell_depth': '12.270344439', 'ground_storey_height': '4.036363455', 'upper_storey_height': '3.495708812', 'storeys': '3', 'door_width': '2.232377733', 'door_height': '3.082068670', 'door_local_x': '0.000000000', 'threshold_x': '3207.732575073', 'threshold_z': '1336.580812988', 'outward_x': '-0.306027654', 'outward_z': '0.952022623'}
PROFILE=['Atelier des clochettes pour métiers à tisser', 'Atelier des clochettes pour métiers à tisser', 'occupants partagent formes et effets', 'atelier_des_clochettes_pour_métiers_à_tisser', 'formes', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bell:loom']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
