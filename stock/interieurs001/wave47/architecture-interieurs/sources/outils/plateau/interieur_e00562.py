"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00562'
SCENE='E00562'
ROW={'origin': 'E00562', 'entrance_id': '100562', 'model': 'Cite5', 'sx': '0.831666671', 'sy': '1.098951340', 'sz': '1.237931077', 'shell_width': '13.838933402', 'shell_depth': '12.676414231', 'ground_storey_height': '4.106781157', 'upper_storey_height': '3.417738667', 'storeys': '3', 'door_width': '1.879566676', 'door_height': '3.013324574', 'door_local_x': '0.000000000', 'threshold_x': '2122.111767578', 'threshold_z': '1417.056196289', 'outward_x': '-0.506184297', 'outward_z': '0.862425335'}
PROFILE=['Salle des herbiers de saison', 'Salle des herbiers de saison', 'occupants partagent herbier et lettres', 'salle_des_herbiers_de_saison', 'herbier', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:herbariumopen:memorybox']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
