"""E09311 — Cordages du levant ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E09311', 'entrance_id': '109311', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2368.930000000', 'plan_z': '3252.730000000', 'game_x': '465.070007324', 'game_y': '0.059999999', 'game_z': '3034.729980469', 'angle_rad': '-2.745402904', 'sx': '0.951111108', 'sy': '1.125160336', 'sz': '1.085344844', 'threshold_x': '467.214473877', 'threshold_z': '3029.603468018', 'outward_x': '0.385906051', 'outward_z': '-0.922538086', 'shell_width': '15.826488830', 'shell_depth': '11.113931205', 'ground_storey_height': '4.040450768', 'upper_storey_height': '3.499248646', 'storeys': '3', 'door_width': '2.149511103', 'door_height': '3.085189643', 'door_local_x': '0.000000000', 'door_local_z': '5.556965603', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=371
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
