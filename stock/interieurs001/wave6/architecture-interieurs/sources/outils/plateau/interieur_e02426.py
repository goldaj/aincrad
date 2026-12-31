"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e02426'
SCENE='E02426'
ROW={'origin': 'E02426', 'entrance_id': '102426', 'model': 'Cite0', 'sx': '0.725000008', 'sy': '1.074520946', 'sz': '1.012931061', 'shell_width': '12.064000131', 'shell_depth': '10.372414068', 'ground_storey_height': '4.114340701', 'upper_storey_height': '3.341760141', 'storeys': '2', 'door_width': '1.638500018', 'door_height': '2.946336433', 'door_local_x': '0.000000000', 'threshold_x': '2729.066886597', 'threshold_z': '1828.364551392', 'outward_x': '-0.598324613', 'outward_z': '-0.801253803'}
PROFILE=['Cercle des jeux de nœuds', 'Jeux de nœuds', 'voisins qui composent nœuds ornementaux', 'noeuds_jeu', 'cordes', 'assises', 'textile', '497362', '73c9b5', '664f77', 'afded8', '757157', 'salon']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
