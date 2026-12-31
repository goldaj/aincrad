"""E07818 — Étuis de lunette en cuir ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E07818', 'entrance_id': '107818', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1862.480000000', 'plan_z': '3008.030000000', 'game_x': '4696.479980469', 'game_y': '0.359999985', 'game_z': '2790.030029297', 'angle_rad': '-2.708401930', 'sx': '0.703888880', 'sy': '0.966474354', 'sz': '0.926724160', 'threshold_x': '4698.471711731', 'threshold_z': '2785.723476562', 'outward_x': '0.419768934', 'outward_z': '-0.907631005', 'shell_width': '11.712710961', 'shell_depth': '9.489655394', 'ground_storey_height': '3.611714662', 'upper_storey_height': '3.005735242', 'storeys': '3', 'door_width': '1.590788868', 'door_height': '2.650072679', 'door_local_x': '0.000000000', 'door_local_z': '4.744827697', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=246
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
