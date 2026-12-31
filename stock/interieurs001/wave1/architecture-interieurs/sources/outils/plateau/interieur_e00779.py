"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e00779'
SCENE='E00779'
ROW={'origin': 'E00779', 'entrance_id': '100779', 'model': 'Cite8', 'sx': '1.319444440', 'sy': '0.966505766', 'sz': '0.784482773', 'shell_width': '21.955555481', 'shell_depth': '8.033103593', 'ground_storey_height': '3.700750578', 'upper_storey_height': '3.005832932', 'storeys': '2', 'door_width': '2.981944434', 'door_height': '2.650158810', 'door_local_x': '0.000000000', 'threshold_x': '3350.516031342', 'threshold_z': '1481.077016907', 'outward_x': '-0.571143423', 'outward_z': '0.820850285'}
PROFILE=['Salon des jeux de stratégie', 'Jeux de stratégie', 'amateurs de jeux de plateau', 'jeux', 'tablier', 'tabourets', 'pions', '705542', 'af9c73', '4d4c64', 'd8c6a9', '866545', 'salon']
INDEX=2
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
