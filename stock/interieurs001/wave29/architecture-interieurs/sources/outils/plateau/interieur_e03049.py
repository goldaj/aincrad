"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03049'
SCENE='E03049'
ROW={'origin': 'E03049', 'entrance_id': '103049', 'model': 'Cite0', 'sx': '1.346666635', 'sy': '1.085970521', 'sz': '0.898275853', 'shell_width': '22.408532811', 'shell_depth': '9.198344730', 'ground_storey_height': '4.158181125', 'upper_storey_height': '3.377368320', 'storeys': '2', 'door_width': '3.043466596', 'door_height': '2.977731169', 'door_local_x': '0.000000000', 'threshold_x': '2016.578754501', 'threshold_z': '1955.111538391', 'outward_x': '-0.182921923', 'outward_z': '0.983127443'}
PROFILE=['Salle des plans de petites places', 'Salle des plans de petites places', 'occupants partagent carte et maquette', 'salle_des_plans_de_petites_places', 'carte', 'effets', 'maquette', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:routeboard:modelarch']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
