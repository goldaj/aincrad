"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01639'
SCENE='E01639'
ROW={'origin': 'E01639', 'entrance_id': '101639', 'model': 'Cite4', 'sx': '1.274999969', 'sy': '1.037142873', 'sz': '1.212930997', 'shell_width': '21.215999489', 'shell_depth': '12.420413413', 'ground_storey_height': '3.971220060', 'upper_storey_height': '3.225514334', 'storeys': '2', 'door_width': '2.881499931', 'door_height': '2.843845757', 'door_local_x': '0.000000000', 'threshold_x': '2362.044912262', 'threshold_z': '1688.243577881', 'outward_x': '0.073238198', 'outward_z': '0.997314477'}
PROFILE=['Maison des gardes de pots de terrasse', 'Maison des gardes de pots de terrasse', 'occupants partagent formes et herbier', 'maison_des_gardes_de_pots_de_terrasse', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:bottle:rake']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
