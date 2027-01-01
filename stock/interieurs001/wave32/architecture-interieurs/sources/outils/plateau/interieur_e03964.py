"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03964'
SCENE='E03964'
ROW={'origin': 'E03964', 'entrance_id': '103964', 'model': 'Cite6', 'sx': '0.987222236', 'sy': '1.028697491', 'sz': '1.079310316', 'shell_width': '16.427378006', 'shell_depth': '11.052137640', 'ground_storey_height': '4.146679585', 'upper_storey_height': '3.199249196', 'storeys': '2', 'door_width': '2.231122253', 'door_height': '2.820688519', 'door_local_x': '0.000000000', 'threshold_x': '4876.083253784', 'threshold_z': '2146.920576172', 'outward_x': '0.641181800', 'outward_z': '0.767389015'}
PROFILE=['Salle des bougeoirs du soir', 'Salle des bougeoirs du soir', 'occupants partagent formes et graphique', 'salle_des_bougeoirs_du_soir', 'formes', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:candlestand:tilemodel']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
