"""E07543 — Maison-atelier de montage des petits supports de cartes à double pivot ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E07543', 'entrance_id': '107543', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+10', 'plan_x': '-514.230000000', 'plan_z': '2955.690000000', 'game_x': '2319.770019531', 'game_y': '0.419999987', 'game_z': '2737.689941406', 'angle_rad': '0.354825433', 'sx': '0.776666688', 'sy': '1.111436009', 'sz': '0.982758618', 'threshold_x': '2318.021864319', 'threshold_z': '2742.408225098', 'outward_x': '-0.347426678', 'outward_z': '0.937707152', 'shell_width': '12.923733693', 'shell_depth': '10.063448244', 'ground_storey_height': '3.991166710', 'upper_storey_height': '3.456565989', 'storeys': '3', 'door_width': '1.755266716', 'door_height': '3.047557538', 'door_local_x': '0.000000000', 'door_local_z': '5.031724122', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=228
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
