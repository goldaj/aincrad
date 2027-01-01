"""E09464 — Maison-atelier de montage des petits porte-serviettes à traverses courbes ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E09464', 'entrance_id': '109464', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-993.460000000', 'plan_z': '3273.310000000', 'game_x': '1840.540039062', 'game_y': '0.029999999', 'game_z': '3055.310058594', 'angle_rad': '-2.697580910', 'sx': '1.359444482', 'sy': '1.074823022', 'sz': '0.950862055', 'threshold_x': '1842.631342468', 'threshold_z': '3050.913707581', 'outward_x': '0.429565660', 'outward_z': '-0.903035627', 'shell_width': '22.621156183', 'shell_depth': '9.736827443', 'ground_storey_height': '3.859689472', 'upper_storey_height': '3.342699598', 'storeys': '3', 'door_width': '3.072344530', 'door_height': '2.947164726', 'door_local_x': '0.000000000', 'door_local_z': '4.868413722', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=352
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
