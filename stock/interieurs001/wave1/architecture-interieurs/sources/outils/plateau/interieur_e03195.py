"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
import architecture_publique_batch as B
import interieurs_001_batch_tronc_v2 as V
from architecture_publique_batch import lancer
CLE='e03195'
SCENE='E03195'
ROW={'origin': 'E03195', 'entrance_id': '103195', 'model': 'Cite2', 'sx': '0.651111108', 'sy': '1.060049176', 'sz': '1.184482750', 'shell_width': '10.834488835', 'shell_depth': '12.129103358', 'ground_storey_height': '4.273058229', 'upper_storey_height': '3.296752938', 'storeys': '2', 'door_width': '1.471511104', 'door_height': '2.906654841', 'door_local_x': '0.000000000', 'threshold_x': '2490.988906250', 'threshold_z': '1975.690590515', 'outward_x': '-0.649846107', 'outward_z': '-0.760065811'}
PROFILE=['Cercle des jeux de logique', 'Jeux de logique', 'amateurs de casse-têtes géométriques', 'puzzle', 'formes', 'tables', 'boites', '574546', 'b39d78', '517285', 'd7daca', '8e5b49', 'salon']
INDEX=22
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    prior=B.T
    B.T=V
    try:return B.construire(ROW,PROFILE,INDEX)
    finally:B.T=prior
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
