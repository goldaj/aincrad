"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00718'
SCENE='E00718'
ROW={'origin': 'E00718', 'entrance_id': '100718', 'model': 'Cite6', 'sx': '1.434999950', 'sy': '0.986323237', 'sz': '1.009482757', 'shell_width': '23.878399169', 'shell_depth': '10.337103435', 'ground_storey_height': '3.975868970', 'upper_storey_height': '3.067465268', 'storeys': '2', 'door_width': '3.243099887', 'door_height': '2.704498317', 'door_local_x': '0.000000000', 'threshold_x': '2369.891731567', 'threshold_z': '1452.633788452', 'outward_x': '0.538182527', 'outward_z': '-0.842828315'}
PROFILE=['Maison des gardiens de petites ruelles', 'Maison des gardiens de petites ruelles', 'occupants partagent carte et formes', 'maison_des_gardiens_de_petites_ruelles', 'carte', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bell:routeboard']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
