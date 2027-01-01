"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04710'
SCENE='E04710'
ROW={'origin': 'E04710', 'entrance_id': '104710', 'model': 'Cite2', 'sx': '0.956666670', 'sy': '1.031220078', 'sz': '0.932758626', 'shell_width': '15.918933389', 'shell_depth': '9.551448334', 'ground_storey_height': '4.156848136', 'upper_storey_height': '3.207094444', 'storeys': '2', 'door_width': '2.162066674', 'door_height': '2.827605455', 'door_local_x': '0.000000000', 'threshold_x': '1552.439662933', 'threshold_z': '2263.653930359', 'outward_x': '0.414534405', 'outward_z': '-0.910033641'}
PROFILE=['Cercle des récipients et recettes', 'Cercle des récipients et recettes', 'occupants partagent tasses et formes', 'cercle_des_récipients_et_recettes', 'tasses', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:bottle:scale']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
