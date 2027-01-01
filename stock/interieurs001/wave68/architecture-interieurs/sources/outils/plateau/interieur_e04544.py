"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04544'
SCENE='E04544'
ROW={'origin': 'E04544', 'entrance_id': '104544', 'model': 'Cite8', 'sx': '1.046666663', 'sy': '1.089912057', 'sz': '1.120689640', 'shell_width': '17.416533272', 'shell_depth': '11.475861917', 'ground_storey_height': '4.173273266', 'upper_storey_height': '3.389626497', 'storeys': '2', 'door_width': '2.365466658', 'door_height': '2.988538860', 'door_local_x': '0.000000000', 'threshold_x': '836.811079712', 'threshold_z': '2237.361563416', 'outward_x': '0.561361406', 'outward_z': '-0.827570766'}
PROFILE=['Salle des écoles de dessin de coiffures', 'Salle des écoles de dessin de coiffures', 'occupants partagent graphique et lettres', 'salle_des_écoles_de_dessin_de_coiffures', 'graphique', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:comb:quillstand']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
