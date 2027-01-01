"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04242'
SCENE='E04242'
ROW={'origin': 'E04242', 'entrance_id': '104242', 'model': 'Cite8', 'sx': '0.759444433', 'sy': '0.995532572', 'sz': '0.854310369', 'shell_width': '12.637155360', 'shell_depth': '8.748138178', 'ground_storey_height': '3.811894219', 'upper_storey_height': '3.096106300', 'storeys': '2', 'door_width': '1.716344418', 'door_height': '2.729750313', 'door_local_x': '0.000000000', 'threshold_x': '3851.510226288', 'threshold_z': '2195.267104797', 'outward_x': '-0.304033066', 'outward_z': '0.952661480'}
PROFILE=['Cercle des motifs de bordures', 'Cercle des motifs de bordures', 'occupants partagent graphique et formes', 'cercle_des_motifs_de_bordures', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:moulding:tilemodel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
