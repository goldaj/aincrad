"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00846'
SCENE='E00846'
ROW={'origin': 'E00846', 'entrance_id': '100846', 'model': 'Cite10', 'sx': '0.719444459', 'sy': '0.944607735', 'sz': '1.037931029', 'shell_width': '11.971555797', 'shell_depth': '10.628413739', 'ground_storey_height': '3.807713778', 'upper_storey_height': '2.937730055', 'storeys': '2', 'door_width': '1.625944477', 'door_height': '2.590114408', 'door_local_x': '0.000000000', 'threshold_x': '1566.609317627', 'threshold_z': '1499.300852051', 'outward_x': '0.600141045', 'outward_z': '0.799894197'}
PROFILE=['Maison des guides de places', 'Maison des guides de places', 'occupants partagent carte et lettres', 'maison_des_guides_de_places', 'carte', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'bench:routeboard:bridge']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
