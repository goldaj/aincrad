"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04441'
SCENE='E04441'
ROW={'origin': 'E04441', 'entrance_id': '104441', 'model': 'Cite6', 'sx': '0.748888894', 'sy': '1.027485967', 'sz': '0.998275860', 'shell_width': '12.461511196', 'shell_depth': '10.222344810', 'ground_storey_height': '4.141795932', 'upper_storey_height': '3.195481356', 'storeys': '2', 'door_width': '1.692488900', 'door_height': '2.817366521', 'door_local_x': '0.000000000', 'threshold_x': '2253.232638245', 'threshold_z': '2220.610901184', 'outward_x': '0.575719009', 'outward_z': '-0.817647615'}
PROFILE=['Salle des récits de chemins', 'Salle des récits de chemins', 'occupants partagent lettres et carte', 'salle_des_récits_de_chemins', 'lettres', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:writingcase:routeboard']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
