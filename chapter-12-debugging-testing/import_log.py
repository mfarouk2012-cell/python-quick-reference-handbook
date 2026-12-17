import logging

logging.basicConfig(
    level=logging.WARNING,
    format="%(levelname)s %(message)s",
)
log = logging.getLogger("orders")
log.info("Import started")
log.warning("Skipped row %d", 7)
