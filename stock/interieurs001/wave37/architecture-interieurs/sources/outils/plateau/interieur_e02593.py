"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02593'
SCENE='E02593'
ROW={'origin': 'E02593', 'entrance_id': '102593', 'model': 'Cite1', 'sx': '1.003888861', 'sy': '0.965656102', 'sz': '0.890517242', 'shell_width': '16.704710649', 'shell_depth': '9.118896563', 'ground_storey_height': '3.608656852', 'upper_storey_height': '3.003190476', 'storeys': '3', 'door_width': '2.268788826', 'door_height': '2.647829031', 'door_local_x': '0.000000000', 'threshold_x': '1947.653309021', 'threshold_z': '1861.082054443', 'outward_x': '0.617035863', 'outward_z': '-0.786935032'}
PROFILE=['Maison des bouteilles pour promenades', 'Maison des bouteilles pour promenades', 'occupants partagent tasses et carte', 'maison_des_bouteilles_pour_promenades', 'tasses', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bottle:routeboard']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
