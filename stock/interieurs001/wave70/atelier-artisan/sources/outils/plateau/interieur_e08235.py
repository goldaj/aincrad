"""E08235 — Maison-atelier de petits étuis à fermoir et deux coutures ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E08235', 'entrance_id': '108235', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+11', 'plan_x': '-690.740000000', 'plan_z': '3085.100000000', 'game_x': '2143.260009766', 'game_y': '0.261599988', 'game_z': '2867.100097656', 'angle_rad': '0.351858362', 'sx': '1.253888926', 'sy': '1.079958081', 'sz': '1.250000008', 'threshold_x': '2141.054295044', 'threshold_z': '2873.107994385', 'outward_x': '-0.344642909', 'outward_z': '0.938733863', 'shell_width': '20.864711726', 'shell_depth': '12.800000083', 'ground_storey_height': '3.878129470', 'upper_storey_height': '3.358669633', 'storeys': '3', 'door_width': '2.833788972', 'door_height': '2.961245059', 'door_local_x': '0.000000000', 'door_local_z': '6.400000042', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=318
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
