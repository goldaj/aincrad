"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e02741'
SCENE='E02741'
ROW={'origin': 'E02741', 'entrance_id': '102741', 'model': 'Rue7', 'sx': '1.127777733', 'sy': '0.977474988', 'sz': '1.134482763', 'shell_width': '18.766221479', 'shell_depth': '11.617103490', 'ground_storey_height': '4.021332099', 'upper_storey_height': '3.039947211', 'storeys': '2', 'door_width': '2.095411028', 'door_height': '2.608880742', 'door_local_x': '0.000000000', 'threshold_x': '4400.831888428', 'threshold_z': '1896.756035767', 'outward_x': '-0.399069168', 'outward_z': '0.916920825'}
PROFILE=['Épicerie des baies séchées', 'Baies séchées', 'marchand de petites baies et épices sèches', 'epices_doseurs', 'fioles', 'comptoir', 'fruits', '69503b', 'ad8e64', '935f5d', 'e5d7b0', '5a6d51', 'axes']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)
