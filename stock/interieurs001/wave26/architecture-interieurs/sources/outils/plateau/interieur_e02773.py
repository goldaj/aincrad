"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02773'
SCENE='E02773'
ROW={'origin': 'E02773', 'entrance_id': '102773', 'model': 'Cite4', 'sx': '1.329444478', 'sy': '1.064419270', 'sz': '1.117241378', 'shell_width': '22.121956120', 'shell_depth': '11.440551711', 'ground_storey_height': '4.075661383', 'upper_storey_height': '3.310343928', 'storeys': '2', 'door_width': '3.004544521', 'door_height': '2.918637637', 'door_local_x': '0.000000000', 'threshold_x': '3020.640337410', 'threshold_z': '1902.440713501', 'outward_x': '0.057738269', 'outward_z': '0.998331755'}
PROFILE=['Salle des motifs de pavés en couleur', 'Salle des motifs de pavés en couleur', 'occupants partagent graphique et formes', 'motifs_de_pavés_en_couleur', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:tilemodel:pigmenttray']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
