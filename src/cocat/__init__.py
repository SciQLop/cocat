import warnings

from .api import create_catalogue as create_catalogue
from .api import create_event as create_event
from .api import get_catalogue as get_catalogue
from .api import get_event as get_event
from .api import log_in as log_in
from .api import log_out as log_out
from .api import refresh as refresh
from .api import save as save
from .api import set_config as set_config
from .catalogue import Catalogue as Catalogue
from .db import DB as DB
from .event import Event as Event
from .models import CatalogueModel as CatalogueModel
from .models import EventModel as EventModel
from .votable import export_votable_file as export_votable_file
from .votable import export_votable_str as export_votable_str
from .votable import import_votable_file as import_votable_file
from .votable import import_votable_str as import_votable_str

# FutureWarning, not DeprecationWarning: Python hides the latter from most users.
warnings.warn(
    "cocat is no longer developed and cannot connect to a cocat-rs server, which the "
    "SciQLop server now is. Use cocat-rs instead (pip install cocat-rs): "
    "https://cocat-rs.readthedocs.io/en/latest/guides/from-python-cocat/",
    FutureWarning,
    stacklevel=2,
)
