"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e03610'
SCENE='E03610'
ROW={'origin': 'E03610', 'entrance_id': '103610', 'model': 'Cite0', 'sx': '1.076111109', 'sy': '1.057698131', 'sz': '0.842241396', 'shell_width': '17.906488853', 'shell_depth': '8.624551892', 'ground_storey_height': '4.049926142', 'upper_storey_height': '3.289441186', 'storeys': '2', 'door_width': '2.432011106', 'door_height': '2.900208274', 'door_local_x': '0.000000000', 'threshold_x': '4802.620774078', 'threshold_z': '2073.740215454', 'outward_x': '0.489534635', 'outward_z': '0.871983854'}
PROFILE=['Atelier des galons décoratifs', 'Atelier des galons décoratifs', 'artisans font petits motifs et reprises', 'galons_decoratifs', 'textile', 'effets', 'cordes', '735741', 'b18b5f', '627e78', 'ded9ca', '59422f', 'bench:weavepanel:embroidery']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
