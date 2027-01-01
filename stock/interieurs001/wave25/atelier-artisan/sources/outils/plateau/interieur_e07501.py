"""E07501 — Maison-atelier de préparation des petites pelotes liées ; invention non canonique, recette métier v25."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v25 import construire_candidat,run
ROW={'origin': 'E07501', 'entrance_id': '107501', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+10', 'plan_x': '1265.870000000', 'plan_z': '2948.510000000', 'game_x': '4099.870117188', 'game_y': '0.429999977', 'game_z': '2730.510009766', 'angle_rad': '2.971073984', 'sx': '0.816111130', 'sy': '0.981516659', 'sz': '1.231034496', 'threshold_x': '4098.800556488', 'threshold_z': '2724.298524780', 'outward_x': '-0.169693519', 'outward_z': '-0.985496885', 'shell_width': '13.580089205', 'shell_depth': '12.605793242', 'ground_storey_height': '3.956493653', 'upper_storey_height': '3.052516810', 'storeys': '2', 'door_width': '1.844411154', 'door_height': '2.691318680', 'door_local_x': '0.000000000', 'door_local_z': '6.302896621', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=142
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
