"""E07768 — Maison-atelier de montage de petites jardinières à deux étages ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E07768', 'entrance_id': '107768', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+10', 'plan_x': '-2031.040000000', 'plan_z': '3000.900000000', 'game_x': '802.960021973', 'game_y': '0.370000005', 'game_z': '2782.899902344', 'angle_rad': '0.024260078', 'sx': '0.725555538', 'sy': '0.981682599', 'sz': '0.968103434', 'threshold_x': '802.839784098', 'threshold_z': '2787.855133362', 'outward_x': '-0.024257698', 'outward_z': '0.999705739', 'shell_width': '12.073244155', 'shell_depth': '9.913379159', 'ground_storey_height': '3.668547871', 'upper_storey_height': '3.053032882', 'storeys': '3', 'door_width': '1.639755516', 'door_height': '2.691773685', 'door_local_x': '0.000000000', 'door_local_z': '4.956689580', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=195
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
