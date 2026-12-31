"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e01934'
SCENE='E01934'
ROW={'origin': 'E01934', 'entrance_id': '101934', 'model': 'Cite4', 'sx': '0.700555552', 'sy': '1.036125660', 'sz': '1.106896545', 'shell_width': '11.657244393', 'shell_depth': '11.334620624', 'ground_storey_height': '3.967325152', 'upper_storey_height': '3.222350802', 'storeys': '2', 'door_width': '1.583255549', 'door_height': '2.841056560', 'door_local_x': '0.000000000', 'threshold_x': '1428.552232056', 'threshold_z': '1746.182267151', 'outward_x': '-0.638364855', 'outward_z': '0.769733923'}
PROFILE=['Cercle de lecture des cartes du jour', 'Cartes du jour', 'groupe de voisins et cartes décoratives', 'cartes_table_aile', 'carte', 'banquettes', 'lettres', '685443', 'b29b72', '628176', 'e4d9b8', '8f6770', 'axes']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
