"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0149'
SCENE='L0149'
ROW={'origin': 'L0149', 'entrance_id': '300149', 'model': 'Logette3', 'sx': '1.349035957', 'sy': '0.977100015', 'sz': '1.264780028', 'shell_width': '12.583807405', 'shell_depth': '7.973173298', 'ground_storey_height': '3.956277959', 'upper_storey_height': '3.235178149', 'storeys': '3', 'door_width': '2.490320376', 'door_height': '2.811116742', 'door_local_x': '0.000000000', 'threshold_x': '2176.218775461', 'threshold_z': '3450.863404808', 'outward_x': '0.808503659', 'outward_z': '0.588491150'}
PROFILE=['Atelier des bols mouchetés', 'Bols mouchetés', 'potier des petits bols à motifs', 'bols_mouchetes', 'tasses', 'étagères', 'pots', '737247', 'babf71', '5a8385', 'dae3b6', '755771', 'atelier']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
