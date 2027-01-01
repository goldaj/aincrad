"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02387'
SCENE='E02387'
ROW={'origin': 'E02387', 'entrance_id': '102387', 'model': 'Cite6', 'sx': '0.829444469', 'sy': '0.983458340', 'sz': '0.893965528', 'shell_width': '13.801955969', 'shell_depth': '9.154207011', 'ground_storey_height': '3.964320569', 'upper_storey_height': '3.058555438', 'storeys': '2', 'door_width': '1.874544501', 'door_height': '2.696642769', 'door_local_x': '0.000000000', 'threshold_x': '2686.086410217', 'threshold_z': '1822.775037537', 'outward_x': '-0.658426781', 'outward_z': '-0.752644786'}
PROFILE=['Cercle des apprentis dessinateurs', 'Cercle des apprentis dessinateurs', 'occupants partagent graphique et plans', 'cercle_des_apprentis_dessinateurs', 'graphique', 'effets', 'plans', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:slate:measure']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
