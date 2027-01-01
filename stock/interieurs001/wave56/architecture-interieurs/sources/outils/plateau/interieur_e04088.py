"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04088'
SCENE='E04088'
ROW={'origin': 'E04088', 'entrance_id': '104088', 'model': 'Cite7', 'sx': '1.356666719', 'sy': '1.128026128', 'sz': '1.204310356', 'shell_width': '22.574934211', 'shell_depth': '12.332138044', 'ground_storey_height': '4.050741825', 'upper_storey_height': '3.508161258', 'storeys': '3', 'door_width': '3.066066786', 'door_height': '3.093047642', 'door_local_x': '0.000000000', 'threshold_x': '1214.416457062', 'threshold_z': '2170.980252686', 'outward_x': '-0.352495038', 'outward_z': '0.935813682'}
PROFILE=['Maison des gardes de tissus de lecture', 'Maison des gardes de tissus de lecture', 'occupants partagent formes et lettres', 'maison_des_gardes_de_tissus_de_lecture', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:loom:duster']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
