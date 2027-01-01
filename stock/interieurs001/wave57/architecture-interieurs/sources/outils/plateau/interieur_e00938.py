"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00938'
SCENE='E00938'
ROW={'origin': 'E00938', 'entrance_id': '100938', 'model': 'Cite0', 'sx': '1.366666682', 'sy': '0.951562166', 'sz': '1.260344814', 'shell_width': '22.741333581', 'shell_depth': '12.905930898', 'ground_storey_height': '3.643531534', 'upper_storey_height': '2.959358337', 'storeys': '2', 'door_width': '3.088666700', 'door_height': '2.609183460', 'door_local_x': '0.000000000', 'threshold_x': '3717.381431580', 'threshold_z': '1525.782263184', 'outward_x': '-0.097409195', 'outward_z': '0.995244417'}
PROFILE=['Maison des sonneurs des heures de jardin', 'Maison des sonneurs des heures de jardin', 'occupants partagent formes et herbier', 'maison_des_sonneurs_des_heures_de_jardin', 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:bell:planter']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
