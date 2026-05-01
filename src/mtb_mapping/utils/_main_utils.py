"""Useful utility functions for mtb_mapping."""

from ._logging import get_logger

# set up module-level logger
logger = get_logger("mtb_mapping.utils", level="DEBUG", add_stream_handler=False)
