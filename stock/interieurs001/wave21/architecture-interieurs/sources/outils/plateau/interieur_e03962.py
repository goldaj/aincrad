"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03962'
SCENE='E03962'
ROW={'origin': 'E03962', 'entrance_id': '103962', 'model': 'Cite2', 'sx': '0.736111098', 'sy': '0.979379177', 'sz': '0.972413798', 'shell_width': '12.248888664', 'shell_depth': '9.957517294', 'ground_storey_height': '3.947877463', 'upper_storey_height': '3.045869241', 'storeys': '2', 'door_width': '1.663611081', 'door_height': '2.685457704', 'door_local_x': '0.000000000', 'threshold_x': '3890.917253571', 'threshold_z': '2137.381320496', 'outward_x': '0.266565568', 'outward_z': '-0.963816786'}
PROFILE=['Cercle des formes de potager', 'Cercle des formes de potager', 'voisins classent plants et petits motifs', 'formes_potager', 'herbier', 'effets', 'pots', '594739', '9b826b', '627e78', 'ded9ca', '44372c', 'framed:herbariumopen:planter']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
