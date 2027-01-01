"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04995'
SCENE='E04995'
ROW={'origin': 'E04995', 'entrance_id': '104995', 'model': 'Cite10', 'sx': '0.943888900', 'sy': '0.970841944', 'sz': '1.213793078', 'shell_width': '15.706311300', 'shell_depth': '12.429241122', 'ground_storey_height': '3.913463877', 'upper_storey_height': '3.019318447', 'storeys': '2', 'door_width': '2.133188914', 'door_height': '2.662048611', 'door_local_x': '0.000000000', 'threshold_x': '1654.794527893', 'threshold_z': '2320.362344666', 'outward_x': '0.692646891', 'outward_z': '0.721276843'}
PROFILE=['Atelier des petits motifs de bois', 'Atelier des petits motifs de bois', 'occupants partagent graphique et formes', 'atelier_des_petits_motifs_de_bois', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:tilemodel:top']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
