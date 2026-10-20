#!/usr/bin/env python

"""Tests for the `aprsd_digipi_plugin` package."""

import aprsd_digipi_plugin
from aprsd_digipi_plugin.conf import main


def test_list_opts_exposes_plugin_group():
    """The plugin conf registers the aprsd_digipi_plugin option group."""
    opts = dict(main.list_opts())
    assert "aprsd_digipi_plugin" in opts
    names = [o.name for o in opts["aprsd_digipi_plugin"]]
    assert "enabled" in names


def test_package_version_available():
    """The distribution is installed and reports a version."""
    assert aprsd_digipi_plugin.__version__
