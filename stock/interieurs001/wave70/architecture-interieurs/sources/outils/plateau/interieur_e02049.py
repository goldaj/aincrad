"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02049'
SCENE='E02049'
ROW={'origin': 'E02049', 'entrance_id': '102049', 'model': 'Cite4', 'sx': '0.924444464', 'sy': '1.073458433', 'sz': '0.830172432', 'shell_width': '15.382755889', 'shell_depth': '8.500965706', 'ground_storey_height': '4.110272341', 'upper_storey_height': '3.338455727', 'storeys': '2', 'door_width': '2.089244490', 'door_height': '2.943423024', 'door_local_x': '0.000000000', 'threshold_x': '4371.722935333', 'threshold_z': '1770.118027649', 'outward_x': '-0.312169115', 'outward_z': '0.950026549'}
PROFILE=["Maison des jardins d'apprentissage du dessin", "Maison des jardins d'apprentissage du dessin", 'occupants partagent graphique et herbier', "maison_des_jardins_d'apprentissage_du_dessin", 'graphique', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:planter:quillstand']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
