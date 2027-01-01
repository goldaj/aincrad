"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03319'
SCENE='E03319'
ROW={'origin': 'E03319', 'entrance_id': '103319', 'model': 'Cite7', 'sx': '1.008888909', 'sy': '0.924750626', 'sz': '1.099137972', 'shell_width': '16.787911447', 'shell_depth': '11.255172829', 'ground_storey_height': '3.320779498', 'upper_storey_height': '2.875974447', 'storeys': '3', 'door_width': '2.280088934', 'door_height': '2.535666217', 'door_local_x': '0.000000000', 'threshold_x': '2228.345211334', 'threshold_z': '1998.170682373', 'outward_x': '0.235481375', 'outward_z': '-0.971878862'}
PROFILE=['Cercle des herbiers de salle', 'Cercle des herbiers de salle', 'occupants partagent herbier et lettres', 'cercle_des_herbiers_de_salle', 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:herbariumopen:quillstand']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
