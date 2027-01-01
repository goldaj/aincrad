"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04706'
SCENE='E04706'
ROW={'origin': 'E04706', 'entrance_id': '104706', 'model': 'Cite2', 'sx': '1.061111128', 'sy': '0.962460935', 'sz': '0.989655158', 'shell_width': '17.656889175', 'shell_depth': '10.134068820', 'ground_storey_height': '3.879680029', 'upper_storey_height': '2.993253508', 'storeys': '2', 'door_width': '2.398111150', 'door_height': '2.639067884', 'door_local_x': '0.000000000', 'threshold_x': '2669.078481750', 'threshold_z': '2263.372264099', 'outward_x': '-0.604181979', 'outward_z': '-0.796846369'}
PROFILE=['Salle des poids pour recettes', 'Salle des poids pour recettes', 'occupants partagent tasses et formes', 'salle_des_poids_pour_recettes', 'tasses', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:scale:breadboard']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
