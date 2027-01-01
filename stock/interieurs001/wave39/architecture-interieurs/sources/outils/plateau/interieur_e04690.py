"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04690'
SCENE='E04690'
ROW={'origin': 'E04690', 'entrance_id': '104690', 'model': 'Cite6', 'sx': '0.749999990', 'sy': '1.011033535', 'sz': '0.936206882', 'shell_width': '12.479999833', 'shell_depth': '9.586758474', 'ground_storey_height': '4.075476180', 'upper_storey_height': '3.144314294', 'storeys': '2', 'door_width': '1.694999977', 'door_height': '2.772253953', 'door_local_x': '0.000000000', 'threshold_x': '913.037953720', 'threshold_z': '2260.129641724', 'outward_x': '-0.242429915', 'outward_z': '-0.970168921'}
PROFILE=['Maison des tisserands de lisière', 'Maison des tisserands de lisière', 'occupants partagent formes et lettres', 'maison_des_tisserands_de_lisière', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:shuttle:weavepanel']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
