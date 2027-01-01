"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02617'
SCENE='E02617'
ROW={'origin': 'E02617', 'entrance_id': '102617', 'model': 'Cite3', 'sx': '1.417777831', 'sy': '1.003749490', 'sz': '1.242241386', 'shell_width': '23.591823109', 'shell_depth': '12.720551795', 'ground_storey_height': '3.604464418', 'upper_storey_height': '3.121660913', 'storeys': '3', 'door_width': '3.204177898', 'door_height': '2.752281101', 'door_local_x': '0.000000000', 'threshold_x': '3901.786320648', 'threshold_z': '1862.548126831', 'outward_x': '0.247844533', 'outward_z': '-0.968799818'}
PROFILE=['Maison des souvenirs de graines', 'Maison des souvenirs de graines', 'occupants partagent herbier et souvenirs', 'maison_des_souvenirs_de_graines', 'herbier', 'effets', 'souvenirs', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:seedbox:memorybox']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
