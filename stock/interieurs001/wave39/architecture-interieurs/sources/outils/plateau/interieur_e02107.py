"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02107'
SCENE='E02107'
ROW={'origin': 'E02107', 'entrance_id': '102107', 'model': 'Cite10', 'sx': '1.175555563', 'sy': '0.979245782', 'sz': '1.237931012', 'shell_width': '19.561244574', 'shell_depth': '12.676413564', 'ground_storey_height': '3.947339747', 'upper_storey_height': '3.045454382', 'storeys': '2', 'door_width': '2.656755573', 'door_height': '2.685091934', 'door_local_x': '0.000000000', 'threshold_x': '2897.474395752', 'threshold_z': '1781.503536377', 'outward_x': '0.038562211', 'outward_z': '0.999256201'}
PROFILE=['Salle des constats de récoltes', 'Salle des constats de récoltes', 'occupants partagent herbier et graphique', 'salle_des_constats_de_récoltes', 'herbier', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:scale:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
