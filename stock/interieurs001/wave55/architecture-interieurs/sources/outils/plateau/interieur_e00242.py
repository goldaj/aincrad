"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00242'
SCENE='E00242'
ROW={'origin': 'E00242', 'entrance_id': '100242', 'model': 'Cite3', 'sx': '0.770000024', 'sy': '1.009625673', 'sz': '1.247413844', 'shell_width': '12.812800406', 'shell_depth': '12.773517763', 'ground_storey_height': '3.625565793', 'upper_storey_height': '3.139935844', 'storeys': '3', 'door_width': '1.740200055', 'door_height': '2.768393596', 'door_local_x': '0.000000000', 'threshold_x': '2789.764122009', 'threshold_z': '1302.582772827', 'outward_x': '0.307522685', 'outward_z': '-0.951540750'}
PROFILE=['Maison des registres de prêt de jeux', 'Maison des registres de prêt de jeux', 'occupants partagent lettres et jetons', 'maison_des_registres_de_prêt_de_jeux', 'lettres', 'effets', 'jetons', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:ledgeropen:top']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
