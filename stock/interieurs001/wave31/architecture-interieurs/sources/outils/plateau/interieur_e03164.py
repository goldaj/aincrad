"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03164'
SCENE='E03164'
ROW={'origin': 'E03164', 'entrance_id': '103164', 'model': 'Cite5', 'sx': '1.275555523', 'sy': '1.082732558', 'sz': '0.863793089', 'shell_width': '21.225243907', 'shell_depth': '8.845241235', 'ground_storey_height': '4.046171570', 'upper_storey_height': '3.367298256', 'storeys': '3', 'door_width': '2.882755483', 'door_height': '2.968852675', 'door_local_x': '0.000000000', 'threshold_x': '2192.624723587', 'threshold_z': '1979.234586792', 'outward_x': '-0.229540159', 'outward_z': '0.973299191'}
PROFILE=['Maison des herbiers et cahiers', 'Maison des herbiers et cahiers', 'occupants partagent herbier et volumes', 'maison_des_herbiers_et_cahiers', 'herbier', 'effets', 'volumes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:herbariumopen:ledgeropen']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
