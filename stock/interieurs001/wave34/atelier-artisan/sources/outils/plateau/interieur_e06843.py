"""E06843 — Maison-atelier de montage des petits carnets à trois bandes ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E06843', 'entrance_id': '106843', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1989.680000000', 'plan_z': '2834.540000000', 'game_x': '4823.680175781', 'game_y': '0.573839962', 'game_z': '2616.540039062', 'angle_rad': '-2.842792286', 'sx': '0.752222230', 'sy': '1.116582274', 'sz': '1.060344871', 'threshold_x': '4825.278321686', 'threshold_z': '2611.351629028', 'outward_x': '0.294373942', 'outward_z': '-0.955690317', 'shell_width': '12.516977905', 'shell_depth': '10.857931482', 'ground_storey_height': '4.009646948', 'upper_storey_height': '3.472570873', 'storeys': '3', 'door_width': '1.700022239', 'door_height': '3.061668597', 'door_local_x': '0.000000000', 'door_local_z': '5.428965741', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=185
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
