"""E08580 — Maison-atelier de petits étuis à bride rectangulaire ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E08580', 'entrance_id': '108580', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+11', 'plan_x': '-1542.580000000', 'plan_z': '3143.640000000', 'game_x': '1291.420043945', 'game_y': '0.197439983', 'game_z': '2925.639892578', 'angle_rad': '-2.969328660', 'sx': '1.141666656', 'sy': '1.053237796', 'sz': '0.846551737', 'threshold_x': '1292.163008194', 'threshold_z': '2921.369699402', 'outward_x': '0.171413271', 'outward_z': '-0.985199214', 'shell_width': '18.997333154', 'shell_depth': '8.668689783', 'ground_storey_height': '3.935949643', 'upper_storey_height': '3.275569545', 'storeys': '3', 'door_width': '2.580166642', 'door_height': '2.887978036', 'door_local_x': '0.000000000', 'door_local_z': '4.334344891', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=275
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
