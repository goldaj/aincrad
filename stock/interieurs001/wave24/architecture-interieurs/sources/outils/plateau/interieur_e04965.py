"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04965'
SCENE='E04965'
ROW={'origin': 'E04965', 'entrance_id': '104965', 'model': 'Cite10', 'sx': '1.305555558', 'sy': '1.029453278', 'sz': '1.120689651', 'shell_width': '21.724444484', 'shell_depth': '11.475862024', 'ground_storey_height': '4.149726162', 'upper_storey_height': '3.201599693', 'storeys': '2', 'door_width': '2.950555561', 'door_height': '2.822760887', 'door_local_x': '0.000000000', 'threshold_x': '704.990794067', 'threshold_z': '2305.053579407', 'outward_x': '0.577002646', 'outward_z': '-0.816742277'}
PROFILE=['Atelier des motifs de textile et pierre', 'Atelier des motifs de textile et pierre', 'artisans préparent échantillons de surfaces', 'motifs_textile_pierre', 'textile', 'effets', 'formes', '6a5546', 'ac9674', '6d795e', 'ded9ca', '554437', 'desk:weavepanel:tilemodel']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
