"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02248'
SCENE='E02248'
ROW={'origin': 'E02248', 'entrance_id': '102248', 'model': 'Cite9', 'sx': '1.303888918', 'sy': '1.086257100', 'sz': '1.129310370', 'shell_width': '21.696711601', 'shell_depth': '11.564138193', 'ground_storey_height': '4.059342783', 'upper_storey_height': '3.378259581', 'storeys': '3', 'door_width': '2.946788955', 'door_height': '2.978516968', 'door_local_x': '0.000000000', 'threshold_x': '2694.227117004', 'threshold_z': '1805.960446472', 'outward_x': '0.656717389', 'outward_z': '0.754136772'}
PROFILE=['Maison des chasseurs de plantes', 'Maison des chasseurs de plantes', 'occupants partagent herbier et carte', 'maison_des_chasseurs_de_plantes', 'herbier', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:rake:routeboard']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
