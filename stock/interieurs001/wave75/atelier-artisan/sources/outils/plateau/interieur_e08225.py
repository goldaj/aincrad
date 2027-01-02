"""E08225 — Maison-atelier de plateaux avec coupe et tranche à rainure oblique ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E08225', 'entrance_id': '108225', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+11', 'plan_x': '918.860000000', 'plan_z': '3083.560000000', 'game_x': '3752.860107422', 'game_y': '0.267759979', 'game_z': '2865.560058594', 'angle_rad': '3.021339467', 'sx': '0.841666664', 'sy': '1.114607573', 'sz': '0.842241351', 'threshold_x': '3752.342791405', 'threshold_z': '2861.278924866', 'outward_x': '-0.119963569', 'outward_z': '-0.992778295', 'shell_width': '14.005333295', 'shell_depth': '8.624551434', 'ground_storey_height': '4.002555793', 'upper_storey_height': '3.466429551', 'storeys': '3', 'door_width': '1.902166661', 'door_height': '3.056253964', 'door_local_x': '0.000000000', 'door_local_z': '4.312275717', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=297
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
