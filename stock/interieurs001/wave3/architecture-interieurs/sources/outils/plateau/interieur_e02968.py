"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e02968'
SCENE='E02968'
ROW={'origin': 'E02968', 'entrance_id': '102968', 'model': 'Cite10', 'sx': '0.753888902', 'sy': '1.034033179', 'sz': '1.121551711', 'shell_width': '12.544711329', 'shell_depth': '11.484689524', 'ground_storey_height': '4.168187746', 'upper_storey_height': '3.215843188', 'storeys': '2', 'door_width': '1.703788918', 'door_height': '2.835318978', 'door_local_x': '0.000000000', 'threshold_x': '1489.699436646', 'threshold_z': '1938.327453003', 'outward_x': '-0.687974701', 'outward_z': '0.725734669'}
PROFILE=['Maison des maquettes de ponts', 'Maquettes de ponts', 'groupe de curieux du bâti et passages', 'ponts_maquettes', 'maquette', 'pupitres', 'plans', '75603f', 'b7a481', '658184', 'e3d9b8', '976a58', 'atelier']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
