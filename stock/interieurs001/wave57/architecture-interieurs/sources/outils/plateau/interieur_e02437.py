"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02437'
SCENE='E02437'
ROW={'origin': 'E02437', 'entrance_id': '102437', 'model': 'Cite4', 'sx': '1.285555559', 'sy': '1.076706529', 'sz': '1.180172431', 'shell_width': '21.391644496', 'shell_depth': '12.084965697', 'ground_storey_height': '4.122709298', 'upper_storey_height': '3.348557304', 'storeys': '2', 'door_width': '2.905355563', 'door_height': '2.952329302', 'door_local_x': '0.000000000', 'threshold_x': '1273.550623474', 'threshold_z': '1838.850684204', 'outward_x': '-0.681743022', 'outward_z': '0.731591725'}
PROFILE=['Bureau des notes de motifs de boiserie', 'Bureau des notes de motifs de boiserie', 'occupants partagent lettres et graphique', 'bureau_des_notes_de_motifs_de_boiserie', 'lettres', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:quillstand:moulding']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
