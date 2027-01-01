"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03119'
SCENE='E03119'
ROW={'origin': 'E03119', 'entrance_id': '103119', 'model': 'Cite2', 'sx': '0.970555533', 'sy': '1.040112853', 'sz': '1.136206859', 'shell_width': '16.150044076', 'shell_depth': '11.634758238', 'ground_storey_height': '4.192694911', 'upper_storey_height': '3.234750973', 'storeys': '2', 'door_width': '2.193455506', 'door_height': '2.851989443', 'door_local_x': '0.000000000', 'threshold_x': '3979.762970276', 'threshold_z': '1970.669464111', 'outward_x': '-0.271104490', 'outward_z': '0.962549924'}
PROFILE=['Salle des motifs de façade civils', 'Salle des motifs de façade civils', 'apprentis dessinent modèles et tuiles', 'motifs_facade_civils', 'maquette', 'effets', 'formes', '6a5546', 'ac9674', '6f728a', 'e3dac6', '554437', 'steppedbench:modelarch:tilemodel']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)
