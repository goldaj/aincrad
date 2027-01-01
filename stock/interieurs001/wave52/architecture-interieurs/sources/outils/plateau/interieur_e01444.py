"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01444'
SCENE='E01444'
ROW={'origin': 'E01444', 'entrance_id': '101444', 'model': 'Cite2', 'sx': '0.940000021', 'sy': '1.003196716', 'sz': '0.880172412', 'shell_width': '15.641600354', 'shell_depth': '9.012965501', 'ground_storey_height': '4.043885963', 'upper_storey_height': '3.119941788', 'storeys': '2', 'door_width': '2.124400048', 'door_height': '2.750765396', 'door_local_x': '0.000000000', 'threshold_x': '2358.695339966', 'threshold_z': '1646.308166199', 'outward_x': '0.089937296', 'outward_z': '0.995947430'}
PROFILE=['Bureau des parcours de cours intérieures', 'Bureau des parcours de cours intérieures', 'occupants partagent carte et formes', 'bureau_des_parcours_de_cours_intérieures', 'carte', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:routeboard:measure']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
