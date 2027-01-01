"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02443'
SCENE='E02443'
ROW={'origin': 'E02443', 'entrance_id': '102443', 'model': 'Cite5', 'sx': '1.013888867', 'sy': '1.044591665', 'sz': '1.039655179', 'shell_width': '16.871110749', 'shell_depth': '10.646069032', 'ground_storey_height': '3.903639053', 'upper_storey_height': '3.248680079', 'storeys': '3', 'door_width': '2.291388840', 'door_height': '2.864270346', 'door_local_x': '0.000000000', 'threshold_x': '4264.354528198', 'threshold_z': '1830.267989502', 'outward_x': '0.389766982', 'outward_z': '-0.920913514'}
PROFILE=['Salle des petits motifs d entrée', 'Salle des petits motifs d entrée', 'artisans composent échantillons de porches', 'motifs_entree', 'maquette', 'effets', 'formes', '63503c', 'a48764', '8b6656', 'e8e0d2', '504033', 'framed:tilemodel:modelarch']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
