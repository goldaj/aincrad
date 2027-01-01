"""E06600 — Maison-atelier de bourses à poignée à trois segments ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E06600', 'entrance_id': '106600', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+10', 'plan_x': '-936.420000000', 'plan_z': '2794.510000000', 'game_x': '1897.579956055', 'game_y': '0.623960018', 'game_z': '2576.510009766', 'angle_rad': '-2.746450132', 'sx': '1.195555593', 'sy': '1.073698521', 'sz': '0.864655177', 'threshold_x': '1899.284097595', 'threshold_z': '2572.424114990', 'outward_x': '0.384939732', 'outward_z': '-0.922941711', 'shell_width': '19.894045074', 'shell_depth': '8.854069009', 'ground_storey_height': '3.855651388', 'upper_storey_height': '3.339202399', 'storeys': '3', 'door_width': '2.701955641', 'door_height': '2.944081344', 'door_local_x': '0.000000000', 'door_local_z': '4.427034505', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=103
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
