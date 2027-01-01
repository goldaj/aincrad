"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00561'
SCENE='E00561'
ROW={'origin': 'E00561', 'entrance_id': '100561', 'model': 'Cite6', 'sx': '0.884444438', 'sy': '1.014850020', 'sz': '1.011206919', 'shell_width': '14.717155442', 'shell_depth': '10.354758854', 'ground_storey_height': '4.090860432', 'upper_storey_height': '3.156183563', 'storeys': '2', 'door_width': '1.998844429', 'door_height': '2.782718756', 'door_local_x': '0.000000000', 'threshold_x': '3718.117301559', 'threshold_z': '1406.315993042', 'outward_x': '0.155917300', 'outward_z': '-0.987770113'}
PROFILE=['Cercle des apprentis de mosaïque', 'Cercle des apprentis de mosaïque', 'occupants partagent graphique et formes', 'cercle_des_apprentis_de_mosaïque', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:tilemodel:measure']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
