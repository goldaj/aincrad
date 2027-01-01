"""E07307 — Maison-atelier de cahiers à couverture barrée et insigne rond ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E07307', 'entrance_id': '107307', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+10', 'plan_x': '-999.930000000', 'plan_z': '2916.550000000', 'game_x': '1834.069946289', 'game_y': '0.469999999', 'game_z': '2698.550048828', 'angle_rad': '2.736152655', 'sx': '0.856666642', 'sy': '1.163149476', 'sz': '1.072413796', 'threshold_x': '1831.904264221', 'threshold_z': '2693.504431763', 'outward_x': '-0.394423126', 'outward_z': '-0.918928940', 'shell_width': '14.254932917', 'shell_depth': '10.981517270', 'ground_storey_height': '4.176869769', 'upper_storey_height': '3.617394871', 'storeys': '3', 'door_width': '1.936066610', 'door_height': '3.189355863', 'door_local_x': '0.000000000', 'door_local_z': '5.490758635', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=164
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
