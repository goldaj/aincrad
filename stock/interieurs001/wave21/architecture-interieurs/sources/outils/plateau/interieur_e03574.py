"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03574'
SCENE='E03574'
ROW={'origin': 'E03574', 'entrance_id': '103574', 'model': 'Cite4', 'sx': '0.943888884', 'sy': '1.095031142', 'sz': '1.131896521', 'shell_width': '15.706311035', 'shell_depth': '11.590620374', 'ground_storey_height': '4.192874244', 'upper_storey_height': '3.405546852', 'storeys': '2', 'door_width': '2.133188879', 'door_height': '3.002575392', 'door_local_x': '0.000000000', 'threshold_x': '1286.584890289', 'threshold_z': '2054.418370972', 'outward_x': '0.366663626', 'outward_z': '-0.930353581'}
PROFILE=['Maison des petits plans de quartier', 'Maison des petits plans de quartier', 'habitants imaginent des aménagements civils', 'plans_quartier', 'carte', 'effets', 'maquette', '574b41', '988776', '927b64', 'e8e0d2', '463b33', 'chestdesk:routeboard:modelarch']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
