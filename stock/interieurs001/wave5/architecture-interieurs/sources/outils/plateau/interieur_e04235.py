"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e04235'
SCENE='E04235'
ROW={'origin': 'E04235', 'entrance_id': '104235', 'model': 'Cite10', 'sx': '1.228333309', 'sy': '0.988581479', 'sz': '0.892241385', 'shell_width': '20.439466259', 'shell_depth': '9.136551779', 'ground_storey_height': '3.984971940', 'upper_storey_height': '3.074488398', 'storeys': '2', 'door_width': '2.776033278', 'door_height': '2.710690414', 'door_local_x': '0.000000000', 'threshold_x': '2847.372440491', 'threshold_z': '2193.315453491', 'outward_x': '0.611250820', 'outward_z': '0.791436943'}
PROFILE=['Maison des fils et nœuds décoratifs', 'Fils et nœuds', "groupe d'amis qui compose nœuds et textiles", 'noeuds_echelles', 'cordes', 'réserve', 'textile', '68503f', 'ad916d', '776c89', 'e4d7b8', '66816a', 'atelier']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
