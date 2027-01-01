"""E06048 — Maison-atelier de montage des petits porte-bougies à trois cintres ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E06048', 'entrance_id': '106048', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+09', 'plan_x': '-1483.100000000', 'plan_z': '2702.930000000', 'game_x': '1350.900024414', 'game_y': '0.740000010', 'game_z': '2484.929931641', 'angle_rad': '-2.801777041', 'sx': '0.906666652', 'sy': '1.029642820', 'sz': '1.100862118', 'threshold_x': '1352.778715820', 'threshold_z': '2479.615829468', 'outward_x': '0.333313255', 'outward_z': '-0.942816140', 'shell_width': '15.086933092', 'shell_depth': '11.272828093', 'ground_storey_height': '3.847775220', 'upper_storey_height': '3.202189171', 'storeys': '3', 'door_width': '2.049066634', 'door_height': '2.823280613', 'door_local_x': '0.000000000', 'door_local_z': '5.636414046', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=89
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
