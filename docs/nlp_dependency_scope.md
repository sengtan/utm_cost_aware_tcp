# NLP Dependency Scope (`ISS-05` / `DEC-09`)

Natural-language processing is **out of scope** for this dissertation. The former hearing-aid Word/Excel precondition pipeline was not a core research method and is not reproducible after the proprietary-data and employer scope changed.

## Replacement Data-Preparation Pipeline

1. **Westermo**
   - Read the structured `system`, `path`, and `parameters` fields.
   - Convert canonical `wordNNNN` path tokens, the system, and parameter value into setup-component identifiers.
   - Apply this mapping with deterministic regular expressions and set operations; no NLP model or text classifier is involved.

2. **ABB Robotics**
   - Use the numeric test identifier.
   - Assign it to one of 16 deterministic proxy clusters with `Name mod 16`.
   - Report this explicitly as synthetic augmentation rather than inferred physical subsystem metadata.

3. **Synthetic testbeds**
   - Generate component memberships, setup costs, execution durations, and fault potentials directly from seeded parameters.
   - No document extraction or natural-language preprocessing is required.

## Thesis Wording

Chapter 3 should state that setup components are derived from structured benchmark metadata and deterministic mappings. Chapter 4 should describe the Westermo, ABB, and synthetic preparation procedures as separate reproducible pipelines. The implementation does not contain an NLP stage and requires no NLP library.

## Scope Boundaries

NLP is not an algorithm baseline, NSGA-II input, or experimental factor. NLP-based extraction may only be considered in future work if a reproducible hardware-test-document benchmark becomes available. It must not be described as a prerequisite for the current cost-aware TCP method.
