"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00200'
SCENE='E00200'
ROW={'origin': 'E00200', 'entrance_id': '100200', 'model': 'Cite5', 'sx': '0.704444465', 'sy': '1.057574153', 'sz': '1.059482801', 'shell_width': '11.721955890', 'shell_depth': '10.849103884', 'ground_storey_height': '3.952154610', 'upper_storey_height': '3.289055616', 'storeys': '3', 'door_width': '1.592044490', 'door_height': '2.899868327', 'door_local_x': '0.000000000', 'threshold_x': '2747.614312134', 'threshold_z': '1287.643632813', 'outward_x': '0.310510529', 'outward_z': '-0.950569940'}
PROFILE=['Maison des graveurs de motifs civils', 'Maison des graveurs de motifs civils', 'occupants partagent graphique et formes', 'graveurs_de_motifs_civils', 'graphique', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:tilemodel:measure']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
