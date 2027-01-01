"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03572'
SCENE='E03572'
ROW={'origin': 'E03572', 'entrance_id': '103572', 'model': 'Cite0', 'sx': '1.317777762', 'sy': '0.990519464', 'sz': '1.179310320', 'shell_width': '21.927821954', 'shell_depth': '12.076137675', 'ground_storey_height': '3.792699028', 'upper_storey_height': '3.080515533', 'storeys': '2', 'door_width': '2.978177741', 'door_height': '2.716004370', 'door_local_x': '0.000000000', 'threshold_x': '4733.183255920', 'threshold_z': '2053.415486755', 'outward_x': '-0.539358814', 'outward_z': '-0.842076048'}
PROFILE=['Cercle des courriers de la cité tranquille', 'Cercle des courriers de la cité tranquille', 'occupants partagent lettres et carte', 'courriers_de_la_cité_tranquille', 'lettres', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:quillstand:routeboard']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
