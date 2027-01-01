"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00583'
SCENE='E00583'
ROW={'origin': 'E00583', 'entrance_id': '100583', 'model': 'Cite8', 'sx': '1.086666678', 'sy': '0.993856430', 'sz': '1.057758590', 'shell_width': '18.082133517', 'shell_depth': '10.831447958', 'ground_storey_height': '3.805476271', 'upper_storey_height': '3.090893497', 'storeys': '2', 'door_width': '2.455866692', 'door_height': '2.725154331', 'door_local_x': '0.000000000', 'threshold_x': '2201.490621948', 'threshold_z': '1414.495725098', 'outward_x': '0.541121237', 'outward_z': '-0.840944592'}
PROFILE=['Maison des repères aux lanternes', 'Maison des repères aux lanternes', 'occupants partagent carte et formes', 'maison_des_repères_aux_lanternes', 'carte', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:routeboard:candlestand']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
