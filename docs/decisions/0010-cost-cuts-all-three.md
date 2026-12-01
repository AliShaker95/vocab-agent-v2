# 0010: Step 6 uses all three cost cuts, each checked by the judge eval
Status: active
Date: no data
Context: Sample 4 aims for a reduced cost per word cycle.
Decision: Apply all three cuts: a cheaper model for some calls, prompt caching, and history trimming. Check each one with the Sample 2 judge eval.
Alternatives: no data
Consequences: History trimming must keep tool_use/tool_result pairs together. Quality is guarded by the eval.
