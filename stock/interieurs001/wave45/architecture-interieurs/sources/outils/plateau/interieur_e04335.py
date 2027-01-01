"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04335'
SCENE='E04335'
ROW={'origin': 'E04335', 'entrance_id': '104335', 'model': 'Cite0', 'sx': '1.351666691', 'sy': '1.033922791', 'sz': '1.156896558', 'shell_width': '22.491733735', 'shell_depth': '11.846620756', 'ground_storey_height': '3.958890369', 'upper_storey_height': '3.215499882', 'storeys': '2', 'door_width': '3.054766721', 'door_height': '2.835016294', 'door_local_x': '0.000000000', 'threshold_x': '3432.664900208', 'threshold_z': '2203.312390137', 'outward_x': '0.622104779', 'outward_z': '-0.782933997'}
PROFILE=['Atelier des lettres sous coffret', 'Atelier des lettres sous coffret', 'occupants partagent lettres et formes', 'atelier_des_lettres_sous_coffret', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:writingcase:top']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
