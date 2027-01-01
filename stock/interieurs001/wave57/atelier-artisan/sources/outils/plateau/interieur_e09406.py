"""E09406 — Maison-atelier de boîtes à laine et crochet miniature ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E09406', 'entrance_id': '109406', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+11', 'plan_x': '647.980000000', 'plan_z': '3265.230000000', 'game_x': '3481.979980469', 'game_y': '0.041079998', 'game_z': '3047.229980469', 'angle_rad': '0.271922301', 'sx': '0.799999985', 'sy': '1.011739373', 'sz': '1.249999980', 'threshold_x': '3480.261045380', 'threshold_z': '3053.394821167', 'outward_x': '-0.268583601', 'outward_z': '0.963256378', 'shell_width': '13.311999742', 'shell_depth': '12.799999793', 'ground_storey_height': '3.633156089', 'upper_storey_height': '3.146509451', 'storeys': '3', 'door_width': '1.807999965', 'door_height': '2.774189361', 'door_local_x': '0.000000000', 'door_local_z': '6.399999897', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=380
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
