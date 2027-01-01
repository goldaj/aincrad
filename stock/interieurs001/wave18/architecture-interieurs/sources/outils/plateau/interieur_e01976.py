"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e01976'
SCENE='E01976'
ROW={'origin': 'E01976', 'entrance_id': '101976', 'model': 'Cite0', 'sx': '0.748333332', 'sy': '0.983786285', 'sz': '1.085344841', 'shell_width': '12.452266650', 'shell_depth': '11.113931171', 'ground_storey_height': '3.766917685', 'upper_storey_height': '3.059575346', 'storeys': '2', 'door_width': '1.691233331', 'door_height': '2.697541993', 'door_local_x': '0.000000000', 'threshold_x': '1182.646789551', 'threshold_z': '1745.087340088', 'outward_x': '-0.477465503', 'outward_z': '-0.878650495'}
PROFILE=['Cercle des bagues et attaches', 'Cercle des bagues et attaches', 'artisans préparent fermoirs et attaches non armés', 'attaches_bagues', 'formes', 'effets', 'cordes', '735741', 'b18b5f', '927b64', 'e3dac6', '59422f', 'bench:clasp:rings']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
