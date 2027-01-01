"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00100'
SCENE='E00100'
ROW={'origin': 'E00100', 'entrance_id': '100100', 'model': 'Cite9', 'sx': '0.879999998', 'sy': '0.994398117', 'sz': '0.825862086', 'shell_width': '14.643199966', 'shell_depth': '8.456827762', 'ground_storey_height': '3.716065763', 'upper_storey_height': '3.092578144', 'storeys': '3', 'door_width': '1.988799995', 'door_height': '2.726639637', 'door_local_x': '0.000000000', 'threshold_x': '2526.789514923', 'threshold_z': '1245.173329468', 'outward_x': '0.529623202', 'outward_z': '-0.848233024'}
PROFILE=["Cabinet d'étalonnage des petites cloches", "Cabinet d'étalonnage des petites cloches", 'occupants partagent formes et graphique', "cabinet_d'étalonnage_des_petites_cloches", 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bell:measure']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
