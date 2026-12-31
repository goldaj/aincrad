"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l1221'
SCENE='L1221'
ROW={'origin': 'L1221', 'entrance_id': '301221', 'model': 'Logette3', 'sx': '1.550057054', 'sy': '1.036000013', 'sz': '1.542053580', 'shell_width': '14.458932196', 'shell_depth': '9.721105770', 'ground_storey_height': '4.194764054', 'upper_storey_height': '3.430196044', 'storeys': '3', 'door_width': '2.861405321', 'door_height': '2.980572038', 'door_local_x': '0.000000000', 'threshold_x': '3073.873089693', 'threshold_z': '2783.080079713', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Logette de la table des petits goûters', 'Logette de la table des petits goûters', 'salon familial de goûter', 'snack_house', 'pain', 'réserve', 'tasses', '455436', '75b264', '625782', 'bbe3ac', '755465', 'vie']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
