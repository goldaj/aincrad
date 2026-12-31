"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e03876'
SCENE='E03876'
ROW={'origin': 'E03876', 'entrance_id': '103876', 'model': 'Cite8', 'sx': '0.895000016', 'sy': '1.013123870', 'sz': '1.187068954', 'shell_width': '14.892800265', 'shell_depth': '12.155586091', 'ground_storey_height': '3.879251298', 'upper_storey_height': '3.150815235', 'storeys': '2', 'door_width': '2.022700036', 'door_height': '2.777985651', 'door_local_x': '0.000000000', 'threshold_x': '2716.338226013', 'threshold_z': '2121.934190063', 'outward_x': '-0.620600487', 'outward_z': '-0.784126926'}
PROFILE=['Maison de la collection de motifs de cuivre', 'Motifs de cuivre', 'collectionneurs de ferrures décoratives', 'cuivre_motifs', 'cles', 'réserve', 'cachets', '734972', 'c973b9', '8e8d5f', 'deafcf', '576d75', 'atelier']
INDEX=23
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
