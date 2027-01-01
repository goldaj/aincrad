"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02440'
SCENE='E02440'
ROW={'origin': 'E02440', 'entrance_id': '102440', 'model': 'Cite2', 'sx': '0.792222218', 'sy': '0.933078349', 'sz': '1.233620721', 'shell_width': '13.182577706', 'shell_depth': '12.632276188', 'ground_storey_height': '3.761238823', 'upper_storey_height': '2.901873664', 'storeys': '2', 'door_width': '1.790422213', 'door_height': '2.558500832', 'door_local_x': '0.000000000', 'threshold_x': '3234.702748260', 'threshold_z': '1828.714642944', 'outward_x': '-0.273455612', 'outward_z': '-0.961884623'}
PROFILE=['Maison des gardes de linge', 'Maison des gardes de linge', 'occupants partagent formes et lettres', 'maison_des_gardes_de_linge', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:duster:loom']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
