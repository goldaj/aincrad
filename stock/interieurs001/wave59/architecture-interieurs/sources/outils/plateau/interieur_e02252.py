"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02252'
SCENE='E02252'
ROW={'origin': 'E02252', 'entrance_id': '102252', 'model': 'Cite7', 'sx': '1.367777776', 'sy': '1.168529868', 'sz': '1.211206891', 'shell_width': '22.759822185', 'shell_depth': '12.402758560', 'ground_storey_height': '4.196190756', 'upper_storey_height': '3.634127890', 'storeys': '3', 'door_width': '3.091177773', 'door_height': '3.204108898', 'door_local_x': '0.000000000', 'threshold_x': '1998.931902771', 'threshold_z': '1807.493787231', 'outward_x': '-0.565686816', 'outward_z': '0.824620171'}
PROFILE=['Maison des conservateurs de fioles de veillée', 'Maison des conservateurs de fioles de veillée', 'occupants partagent formes et lettres', 'maison_des_conservateurs_de_fioles_de_veillée', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:bottle:candlestand']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
