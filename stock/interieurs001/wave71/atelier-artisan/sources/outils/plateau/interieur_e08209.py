"""E08209 — Maison-atelier de petits étuis à fermoir et bride double longueur ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E08209', 'entrance_id': '108209', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+11', 'plan_x': '2175.690000000', 'plan_z': '3081.340000000', 'game_x': '5009.689941406', 'game_y': '0.269999981', 'game_z': '2863.340087891', 'angle_rad': '-0.434412460', 'sx': '0.849444439', 'sy': '0.929645419', 'sz': '0.937931016', 'threshold_x': '5011.711082153', 'threshold_z': '2867.696253662', 'outward_x': '0.420877506', 'outward_z': '0.907117481', 'shell_width': '14.134755461', 'shell_depth': '9.604413600', 'ground_storey_height': '3.338356700', 'upper_storey_height': '2.891197253', 'storeys': '3', 'door_width': '1.919744432', 'door_height': '2.549087739', 'door_local_x': '0.000000000', 'door_local_z': '4.802206800', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
