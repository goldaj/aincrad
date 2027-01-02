"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02029'
SCENE='E02029'
ROW={'origin': 'E02029', 'entrance_id': '102029', 'model': 'Cite11', 'sx': '1.313888906', 'sy': '0.965086997', 'sz': '1.083620712', 'shell_width': '21.863111390', 'shell_depth': '11.096276092', 'ground_storey_height': '3.465627405', 'upper_storey_height': '3.001420559', 'storeys': '3', 'door_width': '2.969388927', 'door_height': '2.646268545', 'door_local_x': '0.000000000', 'threshold_x': '2652.066631775', 'threshold_z': '1765.438254700', 'outward_x': '0.641047856', 'outward_z': '0.767500910'}
PROFILE=['Salle des ponts miniatures avec plateaux de couleur', 'Salle des ponts miniatures avec plateaux de couleur', 'occupants partagent carte et formes', 'salle_des_ponts_miniatures_avec_plateaux_de_couleur', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:bridge:pigmenttray']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
