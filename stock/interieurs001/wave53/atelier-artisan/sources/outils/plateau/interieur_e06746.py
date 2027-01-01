"""E06746 — Maison-atelier de cadres à broderie à nervures croisées ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E06746', 'entrance_id': '106746', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+10', 'plan_x': '-570.070000000', 'plan_z': '2818.510000000', 'game_x': '2263.929931641', 'game_y': '0.599999964', 'game_z': '2600.510009766', 'angle_rad': '-2.768441257', 'sx': '0.864999984', 'sy': '1.022426844', 'sz': '1.231034502', 'threshold_x': '2266.227663727', 'threshold_z': '2594.640858765', 'outward_x': '0.364551765', 'outward_z': '-0.931183124', 'shell_width': '14.393599728', 'shell_depth': '12.605793305', 'ground_storey_height': '3.914872384', 'upper_storey_height': '3.179747484', 'storeys': '2', 'door_width': '1.954899963', 'door_height': '2.803494405', 'door_local_x': '0.000000000', 'door_local_z': '6.302896653', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=163
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
