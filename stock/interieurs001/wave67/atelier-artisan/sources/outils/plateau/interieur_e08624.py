"""E08624 — Maison-atelier de plateaux avec coupe et deux tranches fines ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E08624', 'entrance_id': '108624', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+00_+11', 'plan_x': '-2586.420000000', 'plan_z': '3150.110000000', 'game_x': '247.580001831', 'game_y': '0.189999998', 'game_z': '2932.110107422', 'angle_rad': '2.513797730', 'sx': '1.178888873', 'sy': '1.072077274', 'sz': '1.063793117', 'threshold_x': '244.380866089', 'threshold_z': '2927.702023010', 'outward_x': '-0.587361564', 'outward_z': '-0.809324652', 'shell_width': '19.616710853', 'shell_depth': '10.893241515', 'ground_storey_height': '4.006352774', 'upper_storey_height': '3.334160323', 'storeys': '3', 'door_width': '2.664288854', 'door_height': '2.939635886', 'door_local_x': '0.000000000', 'door_local_z': '5.446620758', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=308
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
