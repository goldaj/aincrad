"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02856'
SCENE='E02856'
ROW={'origin': 'E02856', 'entrance_id': '102856', 'model': 'Cite0', 'sx': '1.389444425', 'sy': '1.041423559', 'sz': '1.178448275', 'shell_width': '23.120355240', 'shell_depth': '12.067310335', 'ground_storey_height': '3.987610808', 'upper_storey_height': '3.238827269', 'storeys': '2', 'door_width': '3.140144402', 'door_height': '2.855583399', 'door_local_x': '0.000000000', 'threshold_x': '3289.578335419', 'threshold_z': '1918.175323486', 'outward_x': '0.266565571', 'outward_z': '0.963816786'}
PROFILE=["Atelier des peignes d'arpentage des motifs", "Atelier des peignes d'arpentage des motifs", 'occupants partagent graphique et carte', "atelier_des_peignes_d'arpentage_des_motifs", 'graphique', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:comb:routeboard']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
