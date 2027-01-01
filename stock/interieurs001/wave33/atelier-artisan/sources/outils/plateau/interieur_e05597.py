"""E05597 — Maison-atelier de montage des petits supports de plats en croix ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E05597', 'entrance_id': '105597', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+09', 'plan_x': '-2101.610000000', 'plan_z': '2628.430000000', 'game_x': '732.390014648', 'game_y': '0.829999983', 'game_z': '2410.429931641', 'angle_rad': '2.868448632', 'sx': '1.029444430', 'sy': '0.970855951', 'sz': '1.187931003', 'threshold_x': '730.749277039', 'threshold_z': '2404.573207397', 'outward_x': '-0.269760230', 'outward_z': '-0.962927525', 'shell_width': '17.129955312', 'shell_depth': '12.164413470', 'ground_storey_height': '3.717407438', 'upper_storey_height': '3.019362009', 'storeys': '2', 'door_width': '2.326544411', 'door_height': '2.662087018', 'door_local_x': '0.000000000', 'door_local_z': '6.082206735', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=112
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
