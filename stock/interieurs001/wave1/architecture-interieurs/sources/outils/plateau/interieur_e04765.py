"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e04765'
SCENE='E04765'
ROW={'origin': 'E04765', 'entrance_id': '104765', 'model': 'Rue1', 'sx': '0.725555544', 'sy': '1.000384331', 'sz': '1.031034508', 'shell_width': '12.073244256', 'shell_depth': '10.557793358', 'ground_storey_height': '3.740437013', 'upper_storey_height': '3.111195269', 'storeys': '3', 'door_width': '1.348082201', 'door_height': '2.670025779', 'door_local_x': '0.000000000', 'threshold_x': '2386.916513977', 'threshold_z': '2281.728768005', 'outward_x': '-0.561361423', 'outward_z': '0.827570754'}
PROFILE=['Boulangerie des petites fournées', 'Petites fournées', 'boulanger artisanal et visiteurs', 'octogone', 'pain', 'bancs', 'boites', '5e3d2c', 'aa845b', '7e4252', 'dfcdaa', '5a6c58', 'salon']
INDEX=25
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
