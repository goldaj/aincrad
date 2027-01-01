"""E07099 — Maison-atelier de tressage des rubans à bordure entrelacée ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E07099', 'entrance_id': '107099', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+10', 'plan_x': '412.230000000', 'plan_z': '2880.480000000', 'game_x': '3246.229980469', 'game_y': '0.519999981', 'game_z': '2662.479980469', 'angle_rad': '-2.400874929', 'sx': '0.794444443', 'sy': '1.025833368', 'sz': '0.944827557', 'threshold_x': '3249.494422913', 'threshold_z': '2658.909968262', 'outward_x': '0.674817755', 'outward_z': '-0.737984415', 'shell_width': '13.219555529', 'shell_depth': '9.675034187', 'ground_storey_height': '3.833539297', 'upper_storey_height': '3.190341775', 'storeys': '3', 'door_width': '1.795444441', 'door_height': '2.812835096', 'door_local_x': '0.000000000', 'door_local_z': '4.837517093', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=128
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
