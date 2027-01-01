"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01540'
SCENE='E01540'
ROW={'origin': 'E01540', 'entrance_id': '101540', 'model': 'Cite0', 'sx': '0.739444436', 'sy': '1.065368056', 'sz': '0.821551739', 'shell_width': '12.304355421', 'shell_depth': '8.412689807', 'ground_storey_height': '4.079294288', 'upper_storey_height': '3.313294655', 'storeys': '2', 'door_width': '1.671144426', 'door_height': '2.921239210', 'door_local_x': '0.000000000', 'threshold_x': '3400.797743073', 'threshold_z': '1665.780563049', 'outward_x': '0.222909849', 'outward_z': '0.974839063'}
PROFILE=['Maison des interprètes de cartes', 'Maison des interprètes de cartes', 'occupants partagent carte et lettres', 'maison_des_interprètes_de_cartes', 'carte', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'shelf:routeboard:quillstand']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
