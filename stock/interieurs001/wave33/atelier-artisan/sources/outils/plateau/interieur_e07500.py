"""E07500 — Maison-atelier de préparation des plis à rabat en bande ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E07500', 'entrance_id': '107500', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+10', 'plan_x': '-315.800000000', 'plan_z': '2948.340000000', 'game_x': '2518.199951172', 'game_y': '0.429999977', 'game_z': '2730.340087891', 'angle_rad': '-2.835985506', 'sx': '0.939444465', 'sy': '0.969937265', 'sz': '0.831034475', 'threshold_x': '2519.480131531', 'threshold_z': '2726.282344360', 'outward_x': '0.300872245', 'outward_z': '-0.953664455', 'shell_width': '15.632355892', 'shell_depth': '8.509793020', 'ground_storey_height': '3.624655559', 'upper_storey_height': '3.016504894', 'storeys': '3', 'door_width': '2.123144490', 'door_height': '2.659567980', 'door_local_x': '0.000000000', 'door_local_z': '4.254896510', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=174
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
