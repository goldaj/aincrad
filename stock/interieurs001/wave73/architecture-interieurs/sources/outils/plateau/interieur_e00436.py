"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00436'
SCENE='E00436'
ROW={'origin': 'E00436', 'entrance_id': '100436', 'model': 'Cite7', 'sx': '1.105555580', 'sy': '1.090430856', 'sz': '0.892241373', 'shell_width': '18.396444857', 'shell_depth': '9.136551658', 'ground_storey_height': '3.915737203', 'upper_storey_height': '3.391239961', 'storeys': '3', 'door_width': '2.498555612', 'door_height': '2.989961406', 'door_local_x': '0.000000000', 'threshold_x': '3026.017470703', 'threshold_z': '1370.262417603', 'outward_x': '-0.571859565', 'outward_z': '-0.820351533'}
PROFILE=['Atelier des tablettes pour motifs de tissus', 'Atelier des tablettes pour motifs de tissus', 'occupants partagent graphique et formes', 'atelier_des_tablettes_pour_motifs_de_tissus', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:slate:shuttle']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
