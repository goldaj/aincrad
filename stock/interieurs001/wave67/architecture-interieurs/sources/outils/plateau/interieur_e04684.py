"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04684'
SCENE='E04684'
ROW={'origin': 'E04684', 'entrance_id': '104684', 'model': 'Cite8', 'sx': '1.296111095', 'sy': '1.037364841', 'sz': '1.205172455', 'shell_width': '21.567288616', 'shell_depth': '12.340965943', 'ground_storey_height': '3.972069974', 'upper_storey_height': '3.226204654', 'storeys': '2', 'door_width': '2.929211074', 'door_height': '2.844454393', 'door_local_x': '0.000000000', 'threshold_x': '1342.273703003', 'threshold_z': '2258.380083008', 'outward_x': '0.345789540', 'outward_z': '-0.938312098'}
PROFILE=['Salle des moulures de bordures de panier de voyage', 'Salle des moulures de bordures de panier de voyage', 'occupants partagent formes et graphique', 'salle_des_moulures_de_bordures_de_panier_de_voyage', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:moulding:braidframe']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
