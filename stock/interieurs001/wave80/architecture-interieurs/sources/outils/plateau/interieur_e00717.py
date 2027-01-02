"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00717'
SCENE='E00717'
ROW={'origin': 'E00717', 'entrance_id': '100717', 'model': 'Cite11', 'sx': '0.890000019', 'sy': '1.140567899', 'sz': '0.824137947', 'shell_width': '14.809600309', 'shell_depth': '8.439172575', 'ground_storey_height': '4.095779324', 'upper_storey_height': '3.547166165', 'storeys': '3', 'door_width': '2.011400042', 'door_height': '3.127437178', 'door_local_x': '0.000000000', 'threshold_x': '2450.294363098', 'threshold_z': '1460.312461243', 'outward_x': '-0.591450382', 'outward_z': '0.806341396'}
PROFILE=['Foyer des repas après les travaux de tapisserie', 'Foyer des repas après les travaux de tapisserie', 'occupants partagent effets et formes', 'foyer_des_repas_après_les_travaux_de_tapisserie', 'effets', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:breadboard:weavepanel']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
