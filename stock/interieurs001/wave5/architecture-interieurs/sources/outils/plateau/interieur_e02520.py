"""Original non-canonical interior, exact reserved inventory row wave5. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v5 import construire as build,lancer
CLE='e02520'
SCENE='E02520'
ROW={'origin': 'E02520', 'entrance_id': '102520', 'model': 'Cite7', 'sx': '0.714999978', 'sy': '0.989455640', 'sz': '1.233620640', 'shell_width': '11.897599635', 'shell_depth': '12.632275356', 'ground_storey_height': '3.553135204', 'upper_storey_height': '3.077207041', 'storeys': '3', 'door_width': '1.615899950', 'door_height': '2.713087366', 'door_local_x': '0.000000000', 'threshold_x': '3704.679830627', 'threshold_z': '1856.711165161', 'outward_x': '-0.456010976', 'outward_z': '0.889974151'}
PROFILE=['Cercle des petits lecteurs silencieux', 'Lecteurs silencieux', 'amis lisant en petits groupes', 'liseuses_aile', 'volumes', 'assises', 'lettres', '625043', 'b19a79', '656f89', 'e3d7c0', '866750', 'cabinet']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
