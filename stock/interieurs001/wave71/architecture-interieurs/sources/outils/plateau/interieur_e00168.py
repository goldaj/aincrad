"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00168'
SCENE='E00168'
ROW={'origin': 'E00168', 'entrance_id': '100168', 'model': 'Cite0', 'sx': '1.201111156', 'sy': '1.085633874', 'sz': '1.051724143', 'shell_width': '19.986489638', 'shell_depth': '10.769655227', 'ground_storey_height': '4.156892103', 'upper_storey_height': '3.376321348', 'storeys': '2', 'door_width': '2.714511213', 'door_height': '2.976808082', 'door_local_x': '0.000000000', 'threshold_x': '2173.019189148', 'threshold_z': '1283.542085266', 'outward_x': '-0.531250704', 'outward_z': '0.847214666'}
PROFILE=['Maison des cloches pour fêtes des tisserands', 'Maison des cloches pour fêtes des tisserands', 'occupants partagent formes et effets', 'maison_des_cloches_pour_fêtes_des_tisserands', 'formes', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:bell:shuttle']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
