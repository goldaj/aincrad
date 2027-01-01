"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00568'
SCENE='E00568'
ROW={'origin': 'E00568', 'entrance_id': '100568', 'model': 'Cite9', 'sx': '0.949999981', 'sy': '1.067657113', 'sz': '0.856896574', 'shell_width': '15.807999683', 'shell_depth': '8.774620919', 'ground_storey_height': '3.989834632', 'upper_storey_height': '3.320413622', 'storeys': '3', 'door_width': '2.146999957', 'door_height': '2.927515804', 'door_local_x': '0.000000000', 'threshold_x': '3303.622318420', 'threshold_z': '1410.227091370', 'outward_x': '0.105396307', 'outward_z': '-0.994430298'}
PROFILE=['Salle des peignes et cadres de bois', 'Salle des peignes et cadres de bois', 'occupants partagent formes et maquette', 'salle_des_peignes_et_cadres_de_bois', 'formes', 'effets', 'maquette', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:comb:moulding']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
