"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02672'
SCENE='E02672'
ROW={'origin': 'E02672', 'entrance_id': '102672', 'model': 'Cite3', 'sx': '0.998888900', 'sy': '1.045675874', 'sz': '0.852586216', 'shell_width': '16.621511290', 'shell_depth': '8.730482848', 'ground_storey_height': '3.755022063', 'upper_storey_height': '3.252051967', 'storeys': '3', 'door_width': '2.257488913', 'door_height': '2.867243246', 'door_local_x': '0.000000000', 'threshold_x': '1200.797881756', 'threshold_z': '1883.854069824', 'outward_x': '-0.071497443', 'outward_z': '0.997440783'}
PROFILE=['Atelier des peignes pour maquettes de bois', 'Atelier des peignes pour maquettes de bois', 'occupants partagent formes et graphique', 'atelier_des_peignes_pour_maquettes_de_bois', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:comb:modelarch']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
