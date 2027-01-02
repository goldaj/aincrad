"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03669'
SCENE='E03669'
ROW={'origin': 'E03669', 'entrance_id': '103669', 'model': 'Cite1', 'sx': '0.848888915', 'sy': '1.030918241', 'sz': '1.001724100', 'shell_width': '14.125511550', 'shell_depth': '10.257654783', 'ground_storey_height': '3.852541465', 'upper_storey_height': '3.206155728', 'storeys': '3', 'door_width': '1.918488949', 'door_height': '2.826777816', 'door_local_x': '0.000000000', 'threshold_x': '1038.741048512', 'threshold_z': '2079.021082764', 'outward_x': '-0.001745328', 'outward_z': '-0.999998477'}
PROFILE=['Atelier des peignes de coiffure à chandelle', 'Atelier des peignes de coiffure à chandelle', 'occupants partagent formes et effets', 'atelier_des_peignes_de_coiffure_à_chandelle', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:comb:candlestand']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
