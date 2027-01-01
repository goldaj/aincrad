"""E05556 — Maison-atelier de montage de petits porte-clefs à patère triple ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E05556', 'entrance_id': '105556', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+09', 'plan_x': '-1118.860000000', 'plan_z': '2621.280000000', 'game_x': '1715.140014648', 'game_y': '0.839999974', 'game_z': '2403.280029297', 'angle_rad': '-0.688532406', 'sx': '0.743333321', 'sy': '1.036943674', 'sz': '0.962068960', 'threshold_x': '1718.269886169', 'threshold_z': '2407.083625183', 'outward_x': '0.635404621', 'outward_z': '0.772179362', 'shell_width': '12.369066461', 'shell_depth': '9.851586147', 'ground_storey_height': '3.970457328', 'upper_storey_height': '3.224894826', 'storeys': '2', 'door_width': '1.679933305', 'door_height': '2.843299554', 'door_local_x': '0.000000000', 'door_local_z': '4.925793074', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=60
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
