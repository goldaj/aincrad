"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01680'
SCENE='E01680'
ROW={'origin': 'E01680', 'entrance_id': '101680', 'model': 'Cite0', 'sx': '0.694444448', 'sy': '1.077640176', 'sz': '1.041379296', 'shell_width': '11.555555618', 'shell_depth': '10.663723996', 'ground_storey_height': '4.126284233', 'upper_storey_height': '3.351460947', 'storeys': '2', 'door_width': '1.569444453', 'door_height': '2.954889362', 'door_local_x': '0.000000000', 'threshold_x': '1792.916521606', 'threshold_z': '1693.272434387', 'outward_x': '0.485114877', 'outward_z': '0.874450431'}
PROFILE=['Atelier des outils de tissage', 'Atelier des outils de tissage', 'occupants partagent textile et formes', 'atelier_des_outils_de_tissage', 'textile', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:shuttle:comb']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
