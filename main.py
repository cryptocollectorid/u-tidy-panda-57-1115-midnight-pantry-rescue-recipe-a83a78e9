import os
from pathlib import Path

ENTRY = """MIDNIGHT PANTRY RESCUE: Garlic-Chili Tuna Spaghetti
Serves 1 | 12 minutes | one pot + one pan

INGREDIENTS
90g spaghetti; 1x145g tin tuna in oil (keep its oil)
3 tbsp tuna/olive oil; 2 garlic cloves, thinly sliced
1/2 tsp chili flakes; 1/2 tsp fine salt; black pepper
30g stale breadcrumbs/crushed crackers; 1 tsp lemon juice or vinegar

METHOD
1. Boil spaghetti in salted water to 1 min shy of packet time. Save 250ml pasta water.
2. Low heat: fry garlic + chili in oil 60-90 sec to pale gold, never brown.
3. Add tuna in big flakes; warm 1 min. Add pasta + 120ml pasta water.
4. Toss hard, medium heat, 60 sec until glossy; splash in more water if dry.
5. Off heat: lemon, pepper, check salt. Top with breadcrumbs toasted dry.

PRO TIP
Pasta water IS the sauce: toss (don't stir) and starch turns oil silky, not greasy. Toast crumbs last so they stay crisp.
"""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
