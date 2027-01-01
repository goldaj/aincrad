"""E05836 — Maison-atelier d’assemblage des petites coupes tripodes ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E05836', 'entrance_id': '105836', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+09', 'plan_x': '1728.410000000', 'plan_z': '2668.560000000', 'game_x': '4562.410156250', 'game_y': '0.779999971', 'game_z': '2450.560058594', 'angle_rad': '0.272794972', 'sx': '1.002777785', 'sy': '0.983805060', 'sz': '1.119827534', 'threshold_x': '4560.865408630', 'threshold_z': '2456.081559448', 'outward_x': '-0.269424104', 'outward_z': '0.963021626', 'shell_width': '16.686222335', 'shell_depth': '11.467033949', 'ground_storey_height': '3.965718198', 'upper_storey_height': '3.059633738', 'storeys': '2', 'door_width': '2.266277793', 'door_height': '2.697593476', 'door_local_x': '0.000000000', 'door_local_z': '5.733516974', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=71
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
