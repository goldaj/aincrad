"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04594'
SCENE='E04594'
ROW={'origin': 'E04594', 'entrance_id': '104594', 'model': 'Cite8', 'sx': '1.276111090', 'sy': '1.085041881', 'sz': '1.197413845', 'shell_width': '21.234488545', 'shell_depth': '12.261517768', 'ground_storey_height': '4.154625361', 'upper_storey_height': '3.374480249', 'storeys': '2', 'door_width': '2.884011064', 'door_height': '2.975184837', 'door_local_x': '0.000000000', 'threshold_x': '4759.583620605', 'threshold_z': '2255.198895264', 'outward_x': '0.476851978', 'outward_z': '0.878983613'}
PROFILE=['Maison des peignes de voyage', 'Maison des peignes de voyage', 'occupants partagent formes et lettres', 'maison_des_peignes_de_voyage', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:comb:writingcase']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
