"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e02051'
SCENE='E02051'
ROW={'origin': 'E02051', 'entrance_id': '102051', 'model': 'Cite8', 'sx': '1.163888856', 'sy': '1.085168242', 'sz': '1.199137896', 'shell_width': '19.367110559', 'shell_depth': '12.279172053', 'ground_storey_height': '4.155109200', 'upper_storey_height': '3.374873234', 'storeys': '2', 'door_width': '2.630388814', 'door_height': '2.975531321', 'door_local_x': '0.000000000', 'threshold_x': '2415.629099350', 'threshold_z': '1760.041735229', 'outward_x': '-0.115803987', 'outward_z': '-0.993272086'}
PROFILE=['Maison des jeux de cheminement', 'Jeux de cheminement', 'amis qui dessinent des labyrinthes', 'labyrinthe_table', 'formes', 'assises', 'pions', '564d43', 'b2a072', '496350', 'ded8c4', '855450', 'salon']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
