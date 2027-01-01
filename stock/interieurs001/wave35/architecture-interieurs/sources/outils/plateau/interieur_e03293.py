"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03293'
SCENE='E03293'
ROW={'origin': 'E03293', 'entrance_id': '103293', 'model': 'Cite4', 'sx': '1.073888924', 'sy': '0.975091219', 'sz': '1.108620721', 'shell_width': '17.869511698', 'shell_depth': '11.352276181', 'ground_storey_height': '3.733624277', 'upper_storey_height': '3.032533691', 'storeys': '2', 'door_width': '2.426988969', 'door_height': '2.673700122', 'door_local_x': '0.000000000', 'threshold_x': '2796.258748169', 'threshold_z': '1994.110126343', 'outward_x': '-0.627419592', 'outward_z': '-0.778681357'}
PROFILE=['Salle des souvenirs de jardins', 'Salle des souvenirs de jardins', 'occupants partagent souvenirs et herbier', 'salle_des_souvenirs_de_jardins', 'souvenirs', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:memorybox:planter']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
