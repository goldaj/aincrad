"""E06573 — Atelier des serviettes de table à liseré ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E06573', 'entrance_id': '106573', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1909.470000000', 'plan_z': '2789.020000000', 'game_x': '4743.470214844', 'game_y': '0.629999995', 'game_z': '2571.020019531', 'angle_rad': '-2.830400463', 'sx': '0.739444456', 'sy': '1.060998082', 'sz': '1.227586230', 'threshold_x': '4745.394716797', 'threshold_z': '2565.036663208', 'outward_x': '0.306193782', 'outward_z': '-0.951969205', 'shell_width': '12.304355752', 'shell_depth': '12.570482991', 'ground_storey_height': '4.062561657', 'upper_storey_height': '3.299704036', 'storeys': '2', 'door_width': '1.671144471', 'door_height': '2.909256741', 'door_local_x': '0.000000000', 'door_local_z': '6.285241496', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=195
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
