"""E09347 — Maison-atelier de montage des petites maquettes d’échelle de bois ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E09347', 'entrance_id': '109347', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-1850.260000000', 'plan_z': '3258.360000000', 'game_x': '983.739990234', 'game_y': '0.049999997', 'game_z': '3040.360107422', 'angle_rad': '2.652551370', 'sx': '0.849999988', 'sy': '1.062822461', 'sz': '0.953448292', 'threshold_x': '981.446687469', 'threshold_z': '3036.050661926', 'outward_x': '-0.469779765', 'outward_z': '-0.882783650', 'shell_width': '14.143999797', 'shell_depth': '9.763310515', 'ground_storey_height': '4.069547204', 'upper_storey_height': '3.305377854', 'storeys': '2', 'door_width': '1.920999972', 'door_height': '2.914259188', 'door_local_x': '0.000000000', 'door_local_z': '4.881655257', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=321
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
