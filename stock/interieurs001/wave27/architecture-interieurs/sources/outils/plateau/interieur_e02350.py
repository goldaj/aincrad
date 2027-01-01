"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02350'
SCENE='E02350'
ROW={'origin': 'E02350', 'entrance_id': '102350', 'model': 'Cite8', 'sx': '1.368333326', 'sy': '1.008875132', 'sz': '1.053448296', 'shell_width': '22.769066547', 'shell_depth': '10.787310550', 'ground_storey_height': '3.862982879', 'upper_storey_height': '3.137601659', 'storeys': '2', 'door_width': '3.092433317', 'door_height': '2.766335611', 'door_local_x': '0.000000000', 'threshold_x': '2519.290536194', 'threshold_z': '1815.475394897', 'outward_x': '-0.663665155', 'outward_z': '-0.748029787'}
PROFILE=['Salle des dessins de motifs gravés', 'Salle des dessins de motifs gravés', 'occupants partagent graphique et formes', 'dessins_de_motifs_gravés', 'graphique', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:slate:moulding']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
