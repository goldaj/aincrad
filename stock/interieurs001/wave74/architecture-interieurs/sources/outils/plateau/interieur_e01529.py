"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01529'
SCENE='E01529'
ROW={'origin': 'E01529', 'entrance_id': '101529', 'model': 'Cite9', 'sx': '1.178888886', 'sy': '1.076471567', 'sz': '1.072413771', 'shell_width': '19.616711057', 'shell_depth': '10.981517016', 'ground_storey_height': '4.022774246', 'upper_storey_height': '3.347826574', 'storeys': '3', 'door_width': '2.664288882', 'door_height': '2.951685037', 'door_local_x': '0.000000000', 'threshold_x': '3061.783113403', 'threshold_z': '1655.214881592', 'outward_x': '0.521456472', 'outward_z': '-0.853277884'}
PROFILE=["Cabinet de correspondance des poseurs d'étagères", "Cabinet de correspondance des poseurs d'étagères", 'occupants partagent lettres et formes', "cabinet_de_correspondance_des_poseurs_d'étagères", 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:writingcase:rack']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
