"""E06661 — Maison-atelier de couture des petites housses matelassées ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E06661', 'entrance_id': '106661', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+10', 'plan_x': '776.930000000', 'plan_z': '2804.000000000', 'game_x': '3610.929931641', 'game_y': '0.615999997', 'game_z': '2586.000000000', 'angle_rad': '-0.506843626', 'sx': '0.907222219', 'sy': '1.102712035', 'sz': '0.893103449', 'threshold_x': '3613.149607086', 'threshold_z': '2589.997815857', 'outward_x': '0.485420112', 'outward_z': '0.874281027', 'shell_width': '15.096177726', 'shell_depth': '9.145379316', 'ground_storey_height': '3.959838918', 'upper_storey_height': '3.429434429', 'storeys': '3', 'door_width': '2.050322215', 'door_height': '3.023636400', 'door_local_x': '0.000000000', 'door_local_z': '4.572689658', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=164
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
