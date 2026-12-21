# PCO Execution Gate

**Status: Experimental Python execution-restriction prototype**

PCO combines three mechanisms:

1. **AST policy analysis:** rejects selected imports, calls and attribute-access patterns before execution.
2. **Python runtime restrictions:** filters available built-ins and removes selected modules from the child process's module registry.
3. **Process and resource supervision:** applies available resource limits and uses a parent process to enforce an execution deadline.

## Demonstrated tests

- Four supplied attack examples were rejected by AST analysis.
- Three valid Python examples executed successfully.
- Three additional attack examples produced failures associated with module scrubbing, timeout supervision and memory allocation.

These results do not establish general attack containment.

## Security limitations

- No demonstrated filesystem isolation.
- No demonstrated network isolation.
- No demonstrated independent OS security boundary.
- AST analysis is not a complete Python security mechanism.
- Module scrubbing does not prove inaccessible runtime capabilities.
- Resource-limit effectiveness must be established on each target environment.

**Security status:** Experimental. Not established as a secure sandbox or suitable for executing untrusted Python code.
