"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03912'
SCENE='E03912'
ROW={'origin': 'E03912', 'entrance_id': '103912', 'model': 'Cite6', 'sx': '1.186111079', 'sy': '0.971339464', 'sz': '0.947413798', 'shell_width': '19.736888355', 'shell_depth': '9.701517294', 'ground_storey_height': '3.915469380', 'upper_storey_height': '3.020865734', 'storeys': '2', 'door_width': '2.680611039', 'door_height': '2.663412811', 'door_local_x': '0.000000000', 'threshold_x': '1885.933282166', 'threshold_z': '2129.494255371', 'outward_x': '-0.370395336', 'outward_z': '-0.928874208'}
PROFILE=['Salle des motifs de textile', 'Salle des motifs de textile', 'occupants partagent textile et graphique', 'salle_des_motifs_de_textile', 'textile', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:weavepanel:pigmenttray']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
