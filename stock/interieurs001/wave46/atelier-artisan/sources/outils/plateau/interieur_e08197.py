"""E08197 — Maison-atelier de fabrication des treillages à deux arches ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E08197', 'entrance_id': '108197', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+11', 'plan_x': '631.460000000', 'plan_z': '3079.450000000', 'game_x': '3465.459960938', 'game_y': '0.269999981', 'game_z': '2861.449951172', 'angle_rad': '2.922379300', 'sx': '0.813888863', 'sy': '1.081567407', 'sz': '1.163793051', 'threshold_x': '3464.164188080', 'threshold_z': '2855.633927612', 'outward_x': '-0.217461869', 'outward_z': '-0.976068817', 'shell_width': '13.543110688', 'shell_depth': '11.917240846', 'ground_storey_height': '4.141321600', 'upper_storey_height': '3.363674635', 'storeys': '2', 'door_width': '1.839388831', 'door_height': '2.965657829', 'door_local_x': '0.000000000', 'door_local_z': '5.958620423', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=236
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
