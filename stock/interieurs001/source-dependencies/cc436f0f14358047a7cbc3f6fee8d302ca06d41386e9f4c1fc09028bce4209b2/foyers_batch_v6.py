"""V6 role catalogue adapter, retaining exact V5 placement and color contract."""
from foyers_batch_v5 import construire as build,export_one
from foyers_roles_v6 import role,add_hero,fingerprint
def construire(profile,role_index,seed,max_attempts=5):
 return build(profile,role_index,seed,max_attempts,role_resolver=role,hero_placer=add_hero,fingerprinter=fingerprint)
