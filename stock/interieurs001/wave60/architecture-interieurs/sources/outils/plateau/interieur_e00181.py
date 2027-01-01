"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00181'
SCENE='E00181'
ROW={'origin': 'E00181', 'entrance_id': '100181', 'model': 'Cite11', 'sx': '1.172222238', 'sy': '1.127978206', 'sz': '1.088793131', 'shell_width': '19.505778037', 'shell_depth': '11.149241658', 'ground_storey_height': '4.050569737', 'upper_storey_height': '3.508012220', 'storeys': '3', 'door_width': '2.649222257', 'door_height': '3.092916240', 'door_local_x': '0.000000000', 'threshold_x': '2417.637341003', 'threshold_z': '1287.423660889', 'outward_x': '-0.569136017', 'outward_z': '0.822243391'}
PROFILE=['Maison des registres des prêts de paniers', 'Maison des registres des prêts de paniers', 'occupants partagent lettres et formes', 'maison_des_registres_des_prêts_de_paniers', 'lettres', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:ledgeropen:braidframe']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
