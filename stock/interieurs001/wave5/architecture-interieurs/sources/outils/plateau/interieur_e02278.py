"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e02278'
SCENE='E02278'
ROW={'origin': 'E02278', 'entrance_id': '102278', 'model': 'Cite0', 'sx': '1.429999994', 'sy': '1.002027988', 'sz': '1.225000024', 'shell_width': '23.795199897', 'shell_depth': '12.544000247', 'ground_storey_height': '3.836765168', 'upper_storey_height': '3.116307044', 'storeys': '2', 'door_width': '3.231799986', 'door_height': '2.747560744', 'door_local_x': '0.000000000', 'threshold_x': '4370.809493561', 'threshold_z': '1799.684702759', 'outward_x': '0.374606608', 'outward_z': '-0.927183849'}
PROFILE=['Salon des jeux de constructions', 'Jeux de constructions', 'familles et enfants avec pièces et maquettes', 'construction_table', 'maquette', 'assises', 'formes', '654b33', 'b8996a', '806e91', 'ead9b9', '5d7a65', 'salon']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
