"""E07188 — Maison-atelier de montage de supports pour plantes suspendues ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E07188', 'entrance_id': '107188', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+10', 'plan_x': '-2232.600000000', 'plan_z': '2896.490000000', 'game_x': '601.400024414', 'game_y': '0.500000000', 'game_z': '2678.489990234', 'angle_rad': '3.108954997', 'sx': '0.738333340', 'sy': '1.025925994', 'sz': '0.898275852', 'threshold_x': '601.249944849', 'threshold_z': '2673.893267212', 'outward_x': '-0.032631863', 'outward_z': '-0.999467439', 'shell_width': '12.285866781', 'shell_depth': '9.198344725', 'ground_storey_height': '3.928270631', 'upper_storey_height': '3.190629841', 'storeys': '2', 'door_width': '1.668633349', 'door_height': '2.813089075', 'door_local_x': '0.000000000', 'door_local_z': '4.599172363', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=175
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
