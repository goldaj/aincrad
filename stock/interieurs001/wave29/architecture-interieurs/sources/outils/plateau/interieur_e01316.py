"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01316'
SCENE='E01316'
ROW={'origin': 'E01316', 'entrance_id': '101316', 'model': 'Cite9', 'sx': '0.699444461', 'sy': '1.020733356', 'sz': '0.824999986', 'shell_width': '11.638755837', 'shell_depth': '8.447999854', 'ground_storey_height': '3.814480553', 'upper_storey_height': '3.174480739', 'storeys': '3', 'door_width': '1.580744483', 'door_height': '2.798850863', 'door_local_x': '0.000000000', 'threshold_x': '2379.102459564', 'threshold_z': '1607.837984009', 'outward_x': '-0.030189607', 'outward_z': '-0.999544190'}
PROFILE=['Salle des courriers de voyage', 'Salle des courriers de voyage', 'occupants partagent lettres et carte', 'salle_des_courriers_de_voyage', 'lettres', 'effets', 'carte', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:writingcase:routeboard']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
