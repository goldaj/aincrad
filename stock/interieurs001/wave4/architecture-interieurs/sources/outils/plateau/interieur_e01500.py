"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e01500'
SCENE='E01500'
ROW={'origin': 'E01500', 'entrance_id': '101500', 'model': 'Cite5', 'sx': '1.316666684', 'sy': '1.060189486', 'sz': '1.044827624', 'shell_width': '21.909333618', 'shell_depth': '10.699034871', 'ground_storey_height': '3.961928108', 'upper_storey_height': '3.297189300', 'storeys': '3', 'door_width': '2.975666705', 'door_height': '2.907039569', 'door_local_x': '0.000000000', 'threshold_x': '3243.983586121', 'threshold_z': '1647.537922363', 'outward_x': '-0.255445752', 'outward_z': '-0.966823390'}
PROFILE=['Maison des apprentis dessinateurs de jardins', 'Dessins de jardins', 'apprentis des motifs et plans de petits jardins', 'jardins_planches', 'graphique', 'pupitres', 'herbier', '6b5845', 'ba9e75', '6f7f58', 'e4d9b8', '8e6557', 'atelier']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
