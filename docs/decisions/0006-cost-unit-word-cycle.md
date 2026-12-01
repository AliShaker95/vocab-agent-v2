# 0006: Cost unit is one word cycle
Status: active
Date: no data
Context: Cost has to be measured before and after changes (Sample 4 steps 1 and 6).
Decision: The cost unit is one word cycle (get a word, write a sentence, get it checked). A cycle starts at each `get_vocab` call.
Alternatives: no data
Consequences: Numbers stay comparable across changes. The counter is currently global, not per learner (to fix in step 6).
