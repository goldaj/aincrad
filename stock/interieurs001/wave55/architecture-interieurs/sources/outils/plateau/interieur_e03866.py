"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03866'
SCENE='E03866'
ROW={'origin': 'E03866', 'entrance_id': '103866', 'model': 'Cite1', 'sx': '1.110000032', 'sy': '1.093211889', 'sz': '1.216379284', 'shell_width': '18.470400530', 'shell_depth': '12.455723867', 'ground_storey_height': '4.085332830', 'upper_storey_height': '3.399888976', 'storeys': '3', 'door_width': '2.508600072', 'door_height': '2.997587000', 'door_local_x': '0.000000000', 'threshold_x': '2842.769609375', 'threshold_z': '2120.445207520', 'outward_x': '-0.618271230', 'outward_z': '-0.785964812'}
PROFILE=['Atelier des chandeliers de veillées', 'Atelier des chandeliers de veillées', 'occupants partagent formes et lettres', 'atelier_des_chandeliers_de_veillées', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:candlestand:breadboard']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
