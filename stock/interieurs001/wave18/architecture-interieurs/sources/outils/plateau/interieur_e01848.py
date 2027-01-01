"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e01848'
SCENE='E01848'
ROW={'origin': 'E01848', 'entrance_id': '101848', 'model': 'Cite1', 'sx': '0.766111116', 'sy': '1.080952525', 'sz': '0.991379334', 'shell_width': '12.748088978', 'shell_depth': '10.151724379', 'ground_storey_height': '4.039519586', 'upper_storey_height': '3.361762353', 'storeys': '3', 'door_width': '1.731411123', 'door_height': '2.963971824', 'door_local_x': '0.000000000', 'threshold_x': '3638.974236755', 'threshold_z': '1715.980770264', 'outward_x': '0.414534408', 'outward_z': '-0.910033639'}
PROFILE=['Maison des petits cadres d étude', 'Maison des petits cadres d étude', 'artistes préparent cadres de dessin et modèles', 'cadres_etude', 'graphique', 'effets', 'formes', '63503c', 'a48764', '6c8390', 'ded9ca', '504033', 'framed:moulding:slate']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
