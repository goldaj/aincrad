"""E09956 — Maison-atelier de fabrication des petites maquettes d’étagère à deux niveaux ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E09956', 'entrance_id': '109956', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+12', 'plan_x': '2187.670000000', 'plan_z': '3347.970000000', 'game_x': '5021.669921875', 'game_y': '-0.059999999', 'game_z': '3129.969970703', 'angle_rad': '-0.469319038', 'sx': '0.797222221', 'sy': '1.009471655', 'sz': '0.881034481', 'threshold_x': '5023.710105896', 'threshold_z': '3133.993133240', 'outward_x': '0.452279057', 'outward_z': '0.891876480', 'shell_width': '13.265777757', 'shell_depth': '9.021793089', 'ground_storey_height': '4.069180241', 'upper_storey_height': '3.139456847', 'storeys': '2', 'door_width': '1.801722219', 'door_height': '2.767971278', 'door_local_x': '0.000000000', 'door_local_z': '4.510896545', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=381
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
