"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02597'
SCENE='E02597'
ROW={'origin': 'E02597', 'entrance_id': '102597', 'model': 'Cite7', 'sx': '0.794999984', 'sy': '1.099095345', 'sz': '1.031034488', 'shell_width': '13.228799726', 'shell_depth': '10.557793161', 'ground_storey_height': '3.946851382', 'upper_storey_height': '3.418186522', 'storeys': '3', 'door_width': '1.796699963', 'door_height': '3.013719435', 'door_local_x': '0.000000000', 'threshold_x': '4224.561401672', 'threshold_z': '1860.265307922', 'outward_x': '0.360159649', 'outward_z': '-0.932890683'}
PROFILE=["Salle des prêts d'outils de jardin mesurés", "Salle des prêts d'outils de jardin mesurés", 'occupants partagent herbier et formes', "salle_des_prêts_d'outils_de_jardin_mesurés", 'herbier', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:rake:measure']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
