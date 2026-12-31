"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e02639'
SCENE='E02639'
ROW={'origin': 'E02639', 'entrance_id': '102639', 'model': 'Cite0', 'sx': '1.002777792', 'sy': '0.995518982', 'sz': '1.109482792', 'shell_width': '16.686222459', 'shell_depth': '11.361103793', 'ground_storey_height': '3.811842184', 'upper_storey_height': '3.096064035', 'storeys': '2', 'door_width': '2.266277810', 'door_height': '2.729713050', 'door_local_x': '0.000000000', 'threshold_x': '3644.650938568', 'threshold_z': '1869.082481689', 'outward_x': '0.419135170', 'outward_z': '-0.907923845'}
PROFILE=['Foyer des passeurs de livrets', 'Passeurs de livrets', 'voisins qui échangent des petits carnets', 'depot_livrets', 'dossiers', 'réserve', 'courrier', '695742', 'a39276', '476965', 'e2ddbf', '8e6554', 'axes']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
