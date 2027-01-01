"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02685'
SCENE='E02685'
ROW={'origin': 'E02685', 'entrance_id': '102685', 'model': 'Cite8', 'sx': '0.744444453', 'sy': '1.071265459', 'sz': '1.095689649', 'shell_width': '12.387555703', 'shell_depth': '11.219862004', 'ground_storey_height': '4.101875443', 'upper_storey_height': '3.331635578', 'storeys': '2', 'door_width': '1.682444464', 'door_height': '2.937409889', 'door_local_x': '0.000000000', 'threshold_x': '1297.537119446', 'threshold_z': '1885.394709778', 'outward_x': '-0.647588093', 'outward_z': '0.761990592'}
PROFILE=['Atelier des accessoires de foyer', 'Atelier des accessoires de foyer', 'occupants partagent formes et lettres', 'atelier_des_accessoires_de_foyer', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:candlestand:duster']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
