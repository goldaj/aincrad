"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03664'
SCENE='E03664'
ROW={'origin': 'E03664', 'entrance_id': '103664', 'model': 'Cite0', 'sx': '1.399444426', 'sy': '1.077912092', 'sz': '1.019827592', 'shell_width': '23.286755249', 'shell_depth': '10.443034539', 'ground_storey_height': '4.127325401', 'upper_storey_height': '3.352306607', 'storeys': '2', 'door_width': '3.162744403', 'door_height': '2.955634957', 'door_local_x': '0.000000000', 'threshold_x': '2834.076199646', 'threshold_z': '2078.789091797', 'outward_x': '-0.611665135', 'outward_z': '-0.791116782'}
PROFILE=['Salle des modèles de porches', 'Salle des modèles de porches', 'occupants partagent maquette et plans', 'salle_des_modèles_de_porches', 'maquette', 'effets', 'plans', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:modelarch:measure']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
