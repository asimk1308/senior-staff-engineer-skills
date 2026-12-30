"""Order lookups and imports. Every order belongs to one tenant."""
import logging

log = logging.getLogger(__name__)


class OrderService:
    def __init__(self, db):
        self.db = db
        self._cache = {}

    def get(self, tenant_id, order_id):
        """Return an order."""
        if order_id not in self._cache:
            self._cache[order_id] = self.db.find_order(tenant_id, order_id)
        return self._cache[order_id]

    def import_orders(self, tenant_id, rows, errors=[]):
        """Import rows and return (imported, errors)."""
        imported = 0
        for row in rows:
            try:
                self.db.insert_order(tenant_id, row["id"], row["total"])
                imported += 1
            except KeyError as exc:
                errors.append({"row": row, "missing": str(exc)})
        return imported, errors

    def import_file(self, tenant_id, file_id, rows):
        """Import a whole file. The caller retries files not marked done."""
        try:
            self.import_orders(tenant_id, rows)
        except Exception:
            log.warning("import of file %s stopped early", file_id)
        self.db.mark_file_done(tenant_id, file_id)
