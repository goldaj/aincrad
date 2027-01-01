"""E08255 — Maison-atelier de préparation des trois godets de boutures ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E08255', 'entrance_id': '108255', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+11', 'plan_x': '-882.640000000', 'plan_z': '3089.110000000', 'game_x': '1951.359985352', 'game_y': '0.259999990', 'game_z': '2871.110107422', 'angle_rad': '0.455705466', 'sx': '0.722777794', 'sy': '0.999921381', 'sz': '1.049137947', 'threshold_x': '1948.995972290', 'threshold_z': '2875.933527527', 'outward_x': '-0.440095897', 'outward_z': '0.897950779', 'shell_width': '12.027022500', 'shell_depth': '10.743172579', 'ground_storey_height': '4.030683089', 'upper_storey_height': '3.109755496', 'storeys': '2', 'door_width': '1.633477816', 'door_height': '2.741784428', 'door_local_x': '0.000000000', 'door_local_z': '5.371586289', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=197
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
