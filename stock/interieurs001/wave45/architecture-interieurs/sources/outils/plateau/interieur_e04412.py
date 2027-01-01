"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04412'
SCENE='E04412'
ROW={'origin': 'E04412', 'entrance_id': '104412', 'model': 'Cite10', 'sx': '0.852222225', 'sy': '1.013291001', 'sz': '0.955172434', 'shell_width': '14.180977826', 'shell_depth': '9.780965729', 'ground_storey_height': '4.084576026', 'upper_storey_height': '3.151335014', 'storeys': '2', 'door_width': '1.926022229', 'door_height': '2.778443926', 'door_local_x': '0.000000000', 'threshold_x': '1690.661249237', 'threshold_z': '2225.654654846', 'outward_x': '0.364226708', 'outward_z': '0.931310316'}
PROFILE=['Foyer des cartographes du soir', 'Foyer des cartographes du soir', 'occupants partagent carte et lettres', 'foyer_des_cartographes_du_soir', 'carte', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:routeboard:candlestand']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
