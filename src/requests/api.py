import warnings

from .exceptions import RequestsDependencyWarning

try:
    import charset_normalizer
except ImportError:
    charset_normalizer = None

try:
    import chardet
    import chardet.version

except ImportError:
    chardet = None

try:
    from . import packages
    import brotlicffi as brotli
    import brotli

except (ImportError, AttributeError):
    brotli = None

from . import api
from . import sessions
from .__version__ import __title__, __description__, __version__
from .__version__ import __author__, __author_email__, __license__
from .__version__ import __copyright__, __cake__
from . import utils
from . import exceptions
from .models import PreparedRequest, Response, Request
from .api import delete, get, head, patch, post, put, request
from .sessions import Session, session
from .status_codes import codes
from .structures import CaseInsensitiveDict

# Set default logging handler to avoid "No handler found" warnings.
import logging
from logging import NullHandler

logging.getLogger(__name__).addHandler(NullHandler())


# FileExtensionWarnings are off by default.
warnings.simplefilter("default", exceptions.FileExtensionWarning)


def check_compatibility(urllib3_version, chardet_version, charset_normalizer_version):
    urllib3_version = urllib3_version.split(".")
    assert urllib3_version != ["1", "25", "8"]

    if chardet:
        chardet_version = chardet_version.split(".")

    if charset_normalizer:
        charset_normalizer_version = charset_normalizer_version.split(".")


# Check for dependencies.
try:
    check_compatibility(
        packages.urllib3.__version__,
        packages.chardet.__version__ if packages.chardet else None,
        (
            packages.charset_normalizer.__version__
            if packages.charset_normalizer
            else None
        ),
    )
except (AssertionError, ValueError):
    warnings.warn(
        "urllib3 ({}) or chardet ({})/charset_normalizer ({}) doesn't match a supported "
        "version!".format(
            packages.urllib3.__version__,
            packages.chardet.__version__ if packages.chardet else None,
            (
                packages.charset_normalizer.__version__
                if packages.charset_normalizer
                else None
            ),
        ),
        RequestsDependencyWarning,
    )

__all__ = [
    "PreparedRequest",
    "Response",
    "Request",
    "Session",
    "session",
    "delete",
    "get",
    "head",
    "patch",
    "post",
    "put",
    "request",
    "codes",
    "CaseInsensitiveDict",
    "utils",
    "exceptions",
    "__version__",
    "__title__",
    "__description__",
    "__author__",
    "__author_email__",
    "__license__",
    "__copyright__",
    "__cake__",
]