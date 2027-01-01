"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04056'
SCENE='E04056'
ROW={'origin': 'E04056', 'entrance_id': '104056', 'model': 'Cite4', 'sx': '1.332222182', 'sy': '1.064999223', 'sz': '1.210344852', 'shell_width': '22.168177101', 'shell_depth': '12.393931287', 'ground_storey_height': '4.077882024', 'upper_storey_height': '3.312147583', 'storeys': '2', 'door_width': '3.010822130', 'door_height': '2.920227869', 'door_local_x': '0.000000000', 'threshold_x': '3232.052676392', 'threshold_z': '2153.542734375', 'outward_x': '0.302203537', 'outward_z': '-0.953243422'}
PROFILE=['Atelier des chandeliers de tables de fête', 'Atelier des chandeliers de tables de fête', 'occupants partagent formes et lettres', 'atelier_des_chandeliers_de_tables_de_fête', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:candlestand:quillstand']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
