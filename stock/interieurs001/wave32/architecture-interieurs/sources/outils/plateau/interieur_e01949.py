"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01949'
SCENE='E01949'
ROW={'origin': 'E01949', 'entrance_id': '101949', 'model': 'Cite5', 'sx': '1.443888901', 'sy': '1.078316927', 'sz': '0.835344850', 'shell_width': '24.026311308', 'shell_depth': '8.553931268', 'ground_storey_height': '4.029670356', 'upper_storey_height': '3.353565643', 'storeys': '3', 'door_width': '3.263188916', 'door_height': '2.956745014', 'door_local_x': '0.000000000', 'threshold_x': '2469.457972050', 'threshold_z': '1749.200392151', 'outward_x': '0.055647245', 'outward_z': '0.998450492'}
PROFILE=['Salle des notes de couture', 'Salle des notes de couture', 'occupants partagent textile et volumes', 'salle_des_notes_de_couture', 'textile', 'effets', 'volumes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:weavepanel:quillstand']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
