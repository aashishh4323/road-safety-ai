# Event and Alert System

- Event persistence with SQLAlchemy (SQLite in development).
- Alert lifecycle: generated -> acknowledged -> resolved/dismissed.
- Alert deduplication with cooldown in `AlertManager`.
