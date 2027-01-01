"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02579'
SCENE='E02579'
ROW={'origin': 'E02579', 'entrance_id': '102579', 'model': 'Cite4', 'sx': '0.765000030', 'sy': '1.042466998', 'sz': '1.218965515', 'shell_width': '12.729600503', 'shell_depth': '12.482206873', 'ground_storey_height': '3.991606136', 'upper_storey_height': '3.242072364', 'storeys': '2', 'door_width': '1.728900068', 'door_height': '2.858444509', 'door_local_x': '0.000000000', 'threshold_x': '1899.888000488', 'threshold_z': '1857.694101257', 'outward_x': '0.655004609', 'outward_z': '-0.755624882'}
PROFILE=['Maison des cuisiniers de pique-nique de guilde', 'Maison des cuisiniers de pique-nique de guilde', 'occupants partagent effets et herbier', 'maison_des_cuisiniers_de_pique-nique_de_guilde', 'effets', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:breadboard:herbbox']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
