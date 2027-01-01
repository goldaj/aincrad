"""E06794 — Maison-atelier de montage des pompons de rideau sur corde ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E06794', 'entrance_id': '106794', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+10', 'plan_x': '-1286.930000000', 'plan_z': '2825.960000000', 'game_x': '1547.069946289', 'game_y': '0.588159978', 'game_z': '2607.959960938', 'angle_rad': '2.729520408', 'sx': '0.707222216', 'sy': '0.932948947', 'sz': '0.980172441', 'threshold_x': '1545.059998932', 'threshold_z': '2603.361560974', 'outward_x': '-0.400508970', 'outward_z': '-0.916292838', 'shell_width': '11.768177682', 'shell_depth': '10.036965797', 'ground_storey_height': '3.760717205', 'upper_storey_height': '2.901471225', 'storeys': '2', 'door_width': '1.598322209', 'door_height': '2.558146013', 'door_local_x': '0.000000000', 'door_local_z': '5.018482898', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=125
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
