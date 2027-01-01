"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01172'
SCENE='E01172'
ROW={'origin': 'E01172', 'entrance_id': '101172', 'model': 'Cite4', 'sx': '1.078888884', 'sy': '0.952435195', 'sz': '1.136206895', 'shell_width': '17.952711035', 'shell_depth': '11.634758603', 'ground_storey_height': '3.646874363', 'upper_storey_height': '2.962073458', 'storeys': '2', 'door_width': '2.438288879', 'door_height': '2.611577306', 'door_local_x': '0.000000000', 'threshold_x': '3376.591656189', 'threshold_z': '1571.965158691', 'outward_x': '0.576147062', 'outward_z': '-0.817346048'}
PROFILE=['Maison des gardes de plantes', 'Maison des gardes de plantes', 'occupants partagent herbier et formes', 'maison_des_gardes_de_plantes', 'herbier', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:herbariumopen:candlestand']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
