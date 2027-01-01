"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03782'
SCENE='E03782'
ROW={'origin': 'E03782', 'entrance_id': '103782', 'model': 'Cite1', 'sx': '0.739444423', 'sy': '1.010421276', 'sz': '0.883620675', 'shell_width': '12.304355205', 'shell_depth': '9.048275712', 'ground_storey_height': '3.775944309', 'upper_storey_height': '3.142410169', 'storeys': '3', 'door_width': '1.671144397', 'door_height': '2.770575139', 'door_local_x': '0.000000000', 'threshold_x': '3772.293505478', 'threshold_z': '2112.304659729', 'outward_x': '-0.271104475', 'outward_z': '0.962549928'}
PROFILE=['Cercle des motifs de saison', 'Cercle des motifs de saison', 'artistes dessinent tuiles et teintes textiles', 'motifs_saison', 'graphique', 'effets', 'textile', '63503c', 'a48764', '87697e', 'e5dcc9', '504033', 'counter:tilemodel:weavepanel']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
