"""E09903 — Maison-atelier de montage des petits supports de serviettes à anneau ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E09903', 'entrance_id': '109903', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+21_+12', 'plan_x': '2613.280000000', 'plan_z': '3340.010000000', 'game_x': '5447.279785156', 'game_y': '-0.049999997', 'game_z': '3122.010009766', 'angle_rad': '0.620464566', 'sx': '0.938888911', 'sy': '1.019627094', 'sz': '1.152586193', 'threshold_x': '5443.848725586', 'threshold_z': '3126.811309509', 'outward_x': '-0.581413198', 'outward_z': '0.813608440', 'shell_width': '15.623111473', 'shell_depth': '11.802482621', 'ground_storey_height': '3.904152144', 'upper_storey_height': '3.171040263', 'storeys': '2', 'door_width': '2.121888938', 'door_height': '2.795817492', 'door_local_x': '0.000000000', 'door_local_z': '5.901241310', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=306
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
