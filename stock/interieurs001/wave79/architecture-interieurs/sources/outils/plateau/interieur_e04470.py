"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04470'
SCENE='E04470'
ROW={'origin': 'E04470', 'entrance_id': '104470', 'model': 'Cite1', 'sx': '1.420555554', 'sy': '0.954523981', 'sz': '1.160344793', 'shell_width': '23.638044421', 'shell_depth': '11.881930679', 'ground_storey_height': '3.567056116', 'upper_storey_height': '2.968569580', 'storeys': '3', 'door_width': '3.210455552', 'door_height': '2.617304755', 'door_local_x': '0.000000000', 'threshold_x': '4130.670322418', 'threshold_z': '2235.392497559', 'outward_x': '-0.262526017', 'outward_z': '0.964924914'}
PROFILE=['Maison des jeux de clochettes sur ardoise', 'Maison des jeux de clochettes sur ardoise', 'occupants partagent jetons et graphique', 'maison_des_jeux_de_clochettes_sur_ardoise', 'jetons', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:bell:slate']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
