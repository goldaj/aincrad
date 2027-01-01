"""E09959 — Maison-atelier de maquettes de pontons à deux piliers et rampe à deux pentes ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E09959', 'entrance_id': '109959', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+12', 'plan_x': '310.810000000', 'plan_z': '3348.480000000', 'game_x': '3144.810058594', 'game_y': '-0.059999999', 'game_z': '3130.479980469', 'angle_rad': '0.054803343', 'sx': '1.249999947', 'sy': '0.987551749', 'sz': '0.870689631', 'threshold_x': '3144.565871372', 'threshold_z': '3134.931218567', 'outward_x': '-0.054775914', 'outward_z': '0.998498673', 'shell_width': '20.799999123', 'shell_depth': '8.915861822', 'ground_storey_height': '3.546298330', 'upper_storey_height': '3.071285939', 'storeys': '3', 'door_width': '2.824999881', 'door_height': '2.707866895', 'door_local_x': '0.000000000', 'door_local_z': '4.457930911', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=384
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
