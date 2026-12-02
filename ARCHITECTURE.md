# Architecture

The public entry point is src.customer_search.search_names(names, query). The library is a pure in-memory transformation. Callers own input acquisition and persistence. The module must not perform network, database or filesystem I/O. Tests exercise its public interface. Repository tooling belongs in scripts/ and must not be imported by the library.
