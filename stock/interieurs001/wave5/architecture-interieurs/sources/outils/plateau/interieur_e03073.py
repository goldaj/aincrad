"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e03073'
SCENE='E03073'
ROW={'origin': 'E03073', 'entrance_id': '103073', 'model': 'Cite0', 'sx': '0.748888896', 'sy': '0.927517831', 'sz': '0.834482759', 'shell_width': '12.461511237', 'shell_depth': '8.545103451', 'ground_storey_height': '3.551465776', 'upper_storey_height': '2.884580455', 'storeys': '2', 'door_width': '1.692488906', 'door_height': '2.543253893', 'door_local_x': '0.000000000', 'threshold_x': '4268.911147766', 'threshold_z': '1959.213471985', 'outward_x': '-0.301704358', 'outward_z': '0.953401532'}
PROFILE=['Foyer des motifs de ponts', 'Motifs de ponts', 'famille de bâtisseurs amateurs', 'ponts_panneaux', 'maquette', 'réserve', 'pierres', '675946', 'ada17e', '647e86', 'e4dac0', '8e6d57', 'atelier']
INDEX=17
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
