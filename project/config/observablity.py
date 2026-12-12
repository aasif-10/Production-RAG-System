import logging
import rius

from config.settings import get_settings

log = logging.getLogger(__name__)


def initialize():
    settings = get_settings()

    if not settings.rius_api_key:
        log.warning("Rius API key is missing from .env, observablity will be disabled")
        return

    try:
        rius.init(service_name="production-rag", capture_content=False)
        log.info("Rius observablity enabled")

    except Exception as e:
        log.exception(f"Error initializing Rius: {e}")
        return


def trace(name):
    return rius.observe(name=name)
