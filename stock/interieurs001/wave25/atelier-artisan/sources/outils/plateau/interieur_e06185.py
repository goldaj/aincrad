"""E06185 — Maison-atelier de glaçage des petites coupes à lèvre évasée ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E06185', 'entrance_id': '106185', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+09', 'plan_x': '-1618.890000000', 'plan_z': '2726.000000000', 'game_x': '1215.109985352', 'game_y': '0.709999979', 'game_z': '2508.000000000', 'angle_rad': '-2.499311475', 'sx': '0.909999988', 'sy': '1.010611892', 'sz': '1.225862056', 'threshold_x': '1218.869705200', 'threshold_z': '2502.974278564', 'outward_x': '0.599023609', 'outward_z': '-0.800731363', 'shell_width': '15.142399802', 'shell_depth': '12.552827456', 'ground_storey_height': '4.073776536', 'upper_storey_height': '3.143002983', 'storeys': '2', 'door_width': '2.056599973', 'door_height': '2.771097807', 'door_local_x': '0.000000000', 'door_local_z': '6.276413728', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=140
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
