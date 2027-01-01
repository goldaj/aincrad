"""E06438 — Maison-atelier des décorateurs de petites coupes florales ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E06438', 'entrance_id': '106438', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1054.930000000', 'plan_z': '2767.280000000', 'game_x': '3888.929931641', 'game_y': '0.659999967', 'game_z': '2549.280029297', 'angle_rad': '2.958158550', 'sx': '1.303333348', 'sy': '0.967321932', 'sz': '1.108620724', 'threshold_x': '3887.894563599', 'threshold_z': '2543.699119263', 'outward_x': '-0.182407132', 'outward_z': '-0.983223087', 'shell_width': '21.687466916', 'shell_depth': '11.352276211', 'ground_storey_height': '3.473653059', 'upper_storey_height': '3.008371210', 'storeys': '3', 'door_width': '2.945533367', 'door_height': '2.652396738', 'door_local_x': '0.000000000', 'door_local_z': '5.676138105', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=124
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
