"""E06811 — Maison-atelier de fuseaux à deux tresses et embout arrondi ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E06811', 'entrance_id': '106811', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+10', 'plan_x': '1256.650000000', 'plan_z': '2828.650000000', 'game_x': '4090.649902344', 'game_y': '0.579999983', 'game_z': '2610.649902344', 'angle_rad': '-0.153065375', 'sx': '1.236111125', 'sy': '0.943800211', 'sz': '1.260344796', 'threshold_x': '4091.633775558', 'threshold_z': '2617.027421875', 'outward_x': '0.152468380', 'outward_z': '0.988308349', 'shell_width': '20.568889114', 'shell_depth': '12.905930710', 'ground_storey_height': '3.389186558', 'upper_storey_height': '2.935218656', 'storeys': '3', 'door_width': '2.793611142', 'door_height': '2.587900178', 'door_local_x': '0.000000000', 'door_local_z': '6.452965355', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=142
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
