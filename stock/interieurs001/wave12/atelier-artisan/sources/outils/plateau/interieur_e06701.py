"""E06701 — Atelier des pochettes à fil et ruban ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E06701', 'entrance_id': '106701', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+10', 'plan_x': '-589.900000000', 'plan_z': '2810.640000000', 'game_x': '2244.100097656', 'game_y': '0.610000014', 'game_z': '2592.639892578', 'angle_rad': '-2.689552406', 'sx': '1.215000028', 'sy': '1.076677442', 'sz': '1.021551707', 'threshold_x': '2246.384721680', 'threshold_z': '2587.934895325', 'outward_x': '0.436801763', 'outward_z': '-0.899557791', 'shell_width': '20.217600470', 'shell_depth': '10.460689477', 'ground_storey_height': '4.023543599', 'upper_storey_height': '3.348466843', 'storeys': '3', 'door_width': '2.745900064', 'door_height': '2.952249545', 'door_local_x': '0.000000000', 'door_local_z': '5.230344738', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=129
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
