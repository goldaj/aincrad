"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00449'
SCENE='E00449'
ROW={'origin': 'E00449', 'entrance_id': '100449', 'model': 'Cite1', 'sx': '0.884444459', 'sy': '0.950290799', 'sz': '1.064655141', 'shell_width': '14.717155797', 'shell_depth': '10.902068644', 'ground_storey_height': '3.551236716', 'upper_storey_height': '2.955404385', 'storeys': '3', 'door_width': '1.998844477', 'door_height': '2.605697371', 'door_local_x': '0.000000000', 'threshold_x': '3639.105187607', 'threshold_z': '1372.505111084', 'outward_x': '0.177084743', 'outward_z': '-0.984195607'}
PROFILE=['Maison des registres de prêt de vaisselle', 'Maison des registres de prêt de vaisselle', 'occupants partagent lettres et formes', 'maison_des_registres_de_prêt_de_vaisselle', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:ledgeropen:bottle']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
