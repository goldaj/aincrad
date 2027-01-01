"""E09867 — Maison-atelier de montage des plateaux de repas avec coupe et fruit ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E09867', 'entrance_id': '109867', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+12', 'plan_x': '1857.900000000', 'plan_z': '3333.520000000', 'game_x': '4691.899902344', 'game_y': '-0.042080000', 'game_z': '3115.520019531', 'angle_rad': '-2.726378820', 'sx': '1.367222281', 'sy': '1.105313063', 'sz': '1.084482766', 'threshold_x': '4694.139721680', 'threshold_z': '3110.439267578', 'outward_x': '0.403385603', 'outward_z': '-0.915030084', 'shell_width': '22.750578750', 'shell_depth': '11.105103523', 'ground_storey_height': '3.969179208', 'upper_storey_height': '3.437523625', 'storeys': '3', 'door_width': '3.089922354', 'door_height': '3.030768418', 'door_local_x': '0.000000000', 'door_local_z': '5.552551762', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=389
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
