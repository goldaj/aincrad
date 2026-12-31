"""E06498 — Atelier des bandes de col à motifs ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E06498', 'entrance_id': '106498', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+09', 'plan_x': '-2409.590000000', 'plan_z': '2777.770000000', 'game_x': '424.410003662', 'game_y': '0.640919983', 'game_z': '2559.770019531', 'angle_rad': '0.658338210', 'sx': '0.930000029', 'sy': '1.018743992', 'sz': '1.082758609', 'threshold_x': '421.018335571', 'threshold_z': '2564.155160828', 'outward_x': '-0.611803205', 'outward_z': '0.791010012', 'shell_width': '15.475200483', 'shell_depth': '11.087448151', 'ground_storey_height': '3.900770745', 'upper_storey_height': '3.168293815', 'storeys': '2', 'door_width': '2.101800066', 'door_height': '2.793396026', 'door_local_x': '0.000000000', 'door_local_z': '5.543724076', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=206
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
