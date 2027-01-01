"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02837'
SCENE='E02837'
ROW={'origin': 'E02837', 'entrance_id': '102837', 'model': 'Cite8', 'sx': '0.848888900', 'sy': '1.082751989', 'sz': '1.007758626', 'shell_width': '14.125511303', 'shell_depth': '10.319448334', 'ground_storey_height': '4.145857367', 'upper_storey_height': '3.367358687', 'storeys': '2', 'door_width': '1.918488915', 'door_height': '2.968905955', 'door_local_x': '0.000000000', 'threshold_x': '1027.035722351', 'threshold_z': '1914.318472290', 'outward_x': '0.532137623', 'outward_z': '0.846657871'}
PROFILE=['Bureau des notes de motifs de faïence', 'Bureau des notes de motifs de faïence', 'occupants partagent lettres et graphique', 'bureau_des_notes_de_motifs_de_faïence', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:quillstand:tilemodel']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
