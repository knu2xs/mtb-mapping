__title__ = "mtb-mapping"
__version__ = "0.0.0"
__author__ = "Joel McCune (https://joelmccune.com)"

__license__ = "Apache 2.0"

__copyright__ = "Copyright 2026 by Joel McCune (https://joelmccune.com)"

# add specific imports below if you want to organize your code into modules, which is mostly what I do
from . import config as config
from . import utils
from ._main import example_function, ExampleObject

__all__ = ["config", "example_function", "ExampleObject", "utils"]

# configure package-level logging
logger = utils.get_logger("mtb_mapping", level="DEBUG", add_stream_handler=False)
