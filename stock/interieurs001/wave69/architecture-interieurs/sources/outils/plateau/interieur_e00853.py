"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00853'
SCENE='E00853'
ROW={'origin': 'E00853', 'entrance_id': '100853', 'model': 'Cite8', 'sx': '1.177777797', 'sy': '0.929152966', 'sz': '1.041379290', 'shell_width': '19.598222535', 'shell_depth': '10.663723934', 'ground_storey_height': '3.557726705', 'upper_storey_height': '2.889665723', 'storeys': '2', 'door_width': '2.661777820', 'door_height': '2.547737432', 'door_local_x': '0.000000000', 'threshold_x': '3376.348476562', 'threshold_z': '1500.568100281', 'outward_x': '-0.589196341', 'outward_z': '0.807989896'}
PROFILE=['Salle des repas des maîtres de jeux', 'Salle des repas des maîtres de jeux', 'occupants partagent effets et jetons', 'salle_des_repas_des_maîtres_de_jeux', 'effets', 'effets', 'jetons', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:breadboard:gameboard']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
