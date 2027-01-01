"""E09411 — Maison-atelier de montage des petits supports de serviettes à anse ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E09411', 'entrance_id': '109411', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+11', 'plan_x': '-480.090000000', 'plan_z': '3265.790000000', 'game_x': '2353.909912109', 'game_y': '0.039999999', 'game_z': '3047.790039062', 'angle_rad': '0.326725647', 'sx': '0.754444422', 'sy': '0.992693603', 'sz': '1.063793086', 'threshold_x': '2352.161853943', 'threshold_z': '3052.948524170', 'outward_x': '-0.320943620', 'outward_z': '0.947098302', 'shell_width': '12.553955188', 'shell_depth': '10.893241199', 'ground_storey_height': '3.709695995', 'upper_storey_height': '3.087277105', 'storeys': '3', 'door_width': '1.705044394', 'door_height': '2.721965860', 'door_local_x': '0.000000000', 'door_local_z': '5.446620600', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
